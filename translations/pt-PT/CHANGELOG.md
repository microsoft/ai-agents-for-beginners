# Registo de alterações

Todas as alterações relevantes ao **AI Agents for Beginners** curso estão documentadas neste ficheiro.

## [Released] — 2026-12-07

### Adicionado

- **Instruções de início de sessão no Azure com uma conta pessoal** em [Course Setup](./00-course-setup/README.md), incluindo a seleção do inquilino, a associação opcional a um inquilino específico, o acesso ao projeto Foundry, a verificação da configuração e a resolução de problemas de autenticação.
- **Exemplos executáveis de agentes de prompts do Foundry e de harness do Copilot** na Lição 02, juntamente com orientações para comparar agentes de prompts, alojados e outros tipos de agentes da Microsoft.
- **Dependências remotas A2A opcionais** na [Lição 11](./11-agentic-protocols/README.md), separadas da instalação predefinida do curso, uma vez que o respetivo notebook de fluxo de trabalho demonstra a colaboração em processo.
- **Corrigido o exemplo de viagens concorrentes da Lição 08** para que o planeador funcione de forma independente, cada resposta transmitida seja identificada com o ID do executor e o guia corresponda ao grafo de fan-out do notebook e explique quando utilizar uma dependência sequencial.

### Alterado

- **Atualizadas a visão geral do curso e as orientações de aprendizagem** no README principal e no [Study Guide](./STUDY_GUIDE.md), clarificando os percursos do Foundry, do Azure OpenAI direto e dos fornecedores locais, e ligando aos pré-requisitos das lições.
- **Autenticação uniformizada para notebooks do Python Agent Framework suportados pelo Foundry** com credenciais da CLI do Azure, com seleção opcional do inquilino e verificações prévias práticas. Não estão incluídas definições nem credenciais do Azure em utilização.
- **Atualizadas as versões predefinidas das dependências do SDK** e documentados separadamente em `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Migrado o servidor MCP da Lição 11 para o SDK MCP 2.x `MCPServer` API**, e atualizado o respetivo cliente direto para `streamable_http_client`, e isolado o conjunto de dependências MCP 1.x da demonstração Chainlit. O exemplo de protocolo demonstra o progresso e a solicitação de informações sem notificações obsoletas de amostragem ou registo iniciadas pelo servidor.
- **Corrigidas as orientações de autorização dos testes de fumo** para utilizar Foundry Agent Consumer para a identidade da carga de trabalho, em vez da função Foundry User do programador.

### Validação e limitações

- Os conjuntos atuais de dependências raiz e isoladas do Chainlit foram resolvidos com êxito usando `pip install --dry-run`; os índices de pacotes publicados confirmaram que as versões fixadas do Agent Framework, do Azure e do MCP são as mais recentes.
- Os seis testes do arquivo de eventos MCP foram aprovados. Uma execução de integração em loopback com o MCP SDK 2.3.0 enumerou as ferramentas, aceitou a solicitação de informações, executou as três ferramentas do servidor e recebeu callbacks de progresso; o grafo de viagens concorrentes também passou no Agent Framework Core 1.26.0 com agentes de teste locais.
- Uma validação em tempo real anterior abrangeu dez notebooks principais do Python Agent Framework e os exemplos de agentes de prompts e harness da Lição 02, tendo sido aprovados cinco testes específicos de autenticação. É anterior à atualização atual das dependências e não comprova que todos os notebooks passam com as versões atualmente fixadas.
- O par de pacotes A2A opcional passou nas verificações de dependências e na construção local do cliente. A interoperabilidade A2A remota não foi testada.
- O início de sessão com conta pessoal, a execução alojada do Foundry, as execuções de notebooks suportadas pelo Azure, o fluxo de trabalho de ligação ao Bing da Lição 08 e a implementação de agentes alojados não foram testados em tempo real; o fluxo de trabalho da Lição 08 foi exercitado com agentes de teste locais.
- Não foram adicionadas definições de projetos nem credenciais em utilização, e os ficheiros de tradução não foram alterados.

## [Released] — 2026-12-02

### Adicionado

- **Visão geral dos tipos de agentes da Microsoft** na [Lição 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): tabelas comparativas de agentes declarativos do Microsoft 365 Copilot,/agentes de motor personalizado e agentes de prompts, de prompts por voz e alojados do Microsoft Foundry; (pré-visualização) orientações de runtime do harness do Microsoft Copilot; um guia de seleção e três perguntas de verificação de conhecimentos.
- **Ligações cruzadas** a partir da [Lição 01](./01-intro-to-ai-agents/README.md), [da Lição 14](./14-microsoft-agent-framework/README.md)e da [Lição 16](./16-deploying-scalable-agents/README.md), além de ligações para engenharia de contexto e memória nas Lições 12 e 13.

### Alterado

- **As orientações sobre serviços da Lição 02** utilizam agora o Microsoft Foundry Agent Service (anteriormente Azure AI Agent Service), removem a declaração genérica de que tudo está em pré-visualização pública, distinguem a pilha V2 do curso dos exemplos legados do SDK de thread/run e ligam à documentação atual.
- **As orientações de alojamento da Lição 16** distinguem agora a orquestração própria num agente alojado da orquestração gerida pelo Foundry num agente de prompts. A pré-visualização do harness do Microsoft Copilot não é recomendada para cargas de trabalho de produção.
- **As correções com base nas fontes atuais** incluem o Work IQ Dev Tools como percurso recomendado de desenvolvimento profissional para cenários suportados de agentes declarativos do Microsoft 365 e a opção do Copilot Studio para criar um agente com harness a partir de um agente com harness padrão.

### Notas e limitações conhecidas

- Os fluxos de trabalho declarativos do Foundry em (pré-visualização) foram descontinuados em **1 de dezembro de 2026**; a visão geral aponta para a orquestração baseada em código do Microsoft Agent Framework e para as orientações de migração.
- Fontes verificadas em **2 de dezembro de 2026**. Os exemplos de código, notebooks, dependências e CI não foram alterados. As traduções e imagens traduzidas ficam a cargo do Co-op Translator após a integração.

## [Released] — 2026-07-14

Esta versão deixa de utilizar dois modelos recentemente descontinuados, migra os notebooks de lições restantes para a API estável do Microsoft Agent Framework e valida os notebooks Python com uma implementação ativa do Microsoft Foundry.

### Alterado

- **Deixou de utilizar modelos descontinuados (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Tanto `gpt-4.1` como `gpt-4.1-mini` estão agora descontinuados (data de descontinuação publicada **14 de outubro de 2026**). Substituídas todas as referências do curso (à documentação, `.env.example`aos notebooks Python/e aos exemplos .NET) pela versão não descontinuada `gpt-5-mini`. O exemplo de encaminhamento de modelos da Lição 16 mantém um pequeno/contraste entre modelos `gpt-5-nano` (pequeno) e `gpt-5-mini` (grande). Os ficheiros de terceiros incluídos no repositório ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), o texto histórico do GitHub Models e as `azure-openai-to-responses` notas sobre as capacidades da skill foram intencionalmente mantidos sem alterações.
- **Notebook de transferência da Lição 14 migrado para a API estável.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) utiliza agora `agent_framework.orchestrations.HandoffBuilder` com transmissão baseada em `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`e `FoundryChatClient` (substituindo os símbolos removidos anteriores à versão 1.0 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` símbolos).
- **Notebook com intervenção humana da Lição 14 migrado para a API estável.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) faz agora uma pausa através de `ctx.request_info(...)` + `@response_handler` (substituindo o removido `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), compila com `WorkflowBuilder(start_executor=..., output_executors=[...])`, conduz o resultado estruturado através de `default_options={"response_format": ...}`e utiliza uma resposta programada para que o notebook seja executado sem supervisão (sem bloqueios `input()`).
- **Configuração do ambiente** ([.env.example](../../.env.example)): os nomes de implementação dos modelos foram alterados para `gpt-5-mini`; adicionado `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (o encaminhamento da Lição 16) e o que estava anteriormente em falta `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (browser-use da Lição 15).
- **Dependências** ([requirements.txt](../../requirements.txt)): fixado `agent-framework`, `agent-framework-foundry`, e `agent-framework-openai` em `~=1.10.0` para obter um conjunto coerente e validado (a versão 1.11.0 introduz alterações experimentais incompatíveis nas interfaces utilizadas por estas lições).

### Notas e limitações conhecidas

- **Validado com o Microsoft Foundry em execução.** Os notebooks Python foram executados sem interface gráfica com `nbconvert` num projeto do Microsoft Foundry utilizando `gpt-5-mini` (e `gpt-5-nano` para o encaminhamento da Lição 16). Implemente modelos equivalentes não descontinuados no seu próprio projeto; os notebooks leem o nome da implementação a partir de `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Algumas lições continuam a exigir recursos adicionais.** A Lição 05 requer o Azure AI Search; o fluxo de trabalho de fundamentação no Bing da Lição 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) requer uma ligação ao Bing e ferramentas alojadas do Microsoft Foundry Agent Service; a Lição 13 (Cognee) e a Lição 17 (Foundry Local) requerem os respetivos runtimes.

## [Released] — 2026-07-13

Esta versão acrescenta duas novas lições que completam o percurso de implementação — escalando os agentes até ao Microsoft Foundry e reduzindo-os a uma única estação de trabalho —, além de um pipeline de testes de fumo, navegação do curso atualizada, novas competências para os formandos e identidade visual atualizada.

### Adicionado

- **Lição 16 — Implementar agentes escaláveis com o Microsoft Foundry.** Nova lição [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) e notebook executável [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) que cria um agente de apoio ao cliente pronto para produção (com ferramentas, RAG, memória, encaminhamento de modelos, cache de respostas, aprovação humana, uma etapa de avaliação e rastreio OpenTelemetry), com diagramas Mermaid do ambiente de desenvolvimento/e da implementação/de runtime, uma verificação de conhecimentos, um trabalho e um desafio.
- **Lição 17 — Criar agentes de IA locais com Foundry Local e Qwen.** Nova lição [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) e notebook [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) que cria um assistente de engenharia totalmente local (com chamadas de funções do Qwen através do Foundry Local, ferramentas de ficheiros isoladas, RAG local com Chroma e MCP local opcional), com diagramas exclusivamente locais / de RAG local / e de chamadas a ferramentas, uma verificação de conhecimentos, um trabalho e um desafio.
- **Pipeline de testes de fumo.** Novo [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) workflow [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) e catálogos por lição em [tests/](./tests/README.md) para os agentes implementáveis nas Lições 01, 04, 05 e 16, com um README de índice que associa cada catálogo à respetiva lição e ao nome do agente alojado. A Lição 16 ganha uma secção «Validar um agente implementado com testes de fumo»; as Lições 01/04/e 05 ganham uma referência opcional aos testes de fumo.
- **Competências para os formandos.** Novas Agent Skills em `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (que reúnem as orientações das Lições 16 e 17), e [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (sobre como validar os exemplos de notebook com um Microsoft Foundry em execução / e a configuração do Azure OpenAI).
- **Executor de validação de notebooks.** Novo [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) que executa todos os notebooks Python sem interface gráfica com `nbconvert` e apresenta uma matriz de resultados PASS/e FAIL (além de `results.json`). Deteta automaticamente a raiz do repositório e o Python, exclui notebooks que não pertencem ao curso (`.venv`, `site-packages`, `translations`, recursos de modelos de skills) e `.NET` notebooks por predefinição, e suporta `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`, e `-Python`.
- **Navegação do curso.** Adicionadas ligações para a lição anterior e seguinte nas Lições 11–15/que estavam anteriormente em falta (anteriormente em falta) para que o curso completo encadeie as lições de 00 a 18 em ambas as direções.
- **Novas miniaturas.** Miniaturas para as Lições 16 e 17, além de uma imagem social do repositório atualizada [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (que anuncia agora as duas novas lições e o `aka.ms/ai-agents-beginners` URL).
- **Dependências** ([requirements.txt](../../requirements.txt)): adicionado `foundry-local-sdk` e `chromadb` para a Lição 17.

### Alterado

- **README [.md](./README.md)** principal: as Lições 16 e 17 têm agora ligações para o respetivo conteúdo (anteriormente «Em breve»); imagem do repositório atualizada para `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: adicionadas as Lições 16 e 17 ao guia lição a lição e aos percursos de aprendizagem, bem como uma secção «Validar agentes implementados com testes de fumo».
- **[AGENTS.md](./AGENTS.md)**: contagem de lições/descrição (00–18), adicionada uma secção sobre validação com testes de fumo e exemplos de nomenclatura para os exemplos das Lições 16/e 17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "«Lição anterior» aponta agora para a Lição 17 (era a Lição 15), completando a sequência.
- **Referências de modelos normalizadas para modelos não preteridos.** Substituídas todas as `gpt-4o` / `gpt-4o-mini` referências em todo o curso (documentos, `.env.example`notebooks Python e/exemplos .NET) por `gpt-4.1-mini` — `gpt-4o` (todas as versões) será descontinuado em 2026. O exemplo de encaminhamento de modelos da Lição 16 mantém um/contraste entre `gpt-4.1-mini` (pequeno) e `gpt-4.1` (grande). Os notebooks Python selecionam agora o modelo a partir de variáveis de ambiente (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) em vez de codificarem diretamente o nome de um modelo.

### Notas e limitações conhecidas

- **Testar a autorização.** Configure os segredos OIDC do Azure (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) e atribua a identidade da carga de trabalho **Consumidor do Foundry Agent** em cada agente de destino, ou ao nível do projeto ao testar vários agentes. A identidade do fluxo de trabalho não precisa da função **Utilizador do Foundry** . Consulte [testes/README.md](./tests/README.md).
- **A Lição 17 é apenas local.** Não tem um ponto final Foundry Responses, pelo que a ação de teste não se aplica; valide-a executando o notebook na sua estação de trabalho.

## [Released] — 2026-07-06

Esta versão migra o curso para a **API Azure OpenAI Responses**, normaliza os nomes dos produtos para **Microsoft Foundry** e a **Microsoft Agent Framework (MAF)**, descontinua GitHub Models, atualiza as versões do SDK e adiciona novo conteúdo sobre modelos locais e alojamento de outras frameworks no Foundry.

### Adicionado

- **Competência de migração** — Instalado o [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (de [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) em `.agents/skills/`, incluindo as respetivas referências e o script do analisador.
- **Foundry Local (executa modelos no dispositivo)** — Nova secção «Fornecedor alternativo: Foundry Local» em [00-course-setup/README.md](./00-course-setup/README.md) que aborda a instalação (`winget` / `brew`), `foundry model run`, o `foundry-local-sdk`e a ligação `FoundryLocalManager` ao Microsoft Agent Framework através de `OpenAIChatClient`.
- **Alojamento de agentes LangChain / e LangGraph no Microsoft Foundry** — Nova secção em [14-microsoft-agent-framework/README.md, além de um exemplo executável](./14-microsoft-agent-framework/README.md) 14-langchain-hosted-agent.py [que utiliza](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) e `langchain-azure-ai[hosting]` o `ResponsesHostServer` (o `/responses` protocolo), com base em [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Nova secção «Exemplo do mundo real: Microsoft Project Opal» em [15-browser-use/README.md](./15-browser-use/README.md) apresentando o Opal como um agente empresarial de utilização do computador e relacionando-o com os conceitos do curso (human-in-the-loop, confiança/segurança, planeamento, Skills).
- **Segundo exemplo Python da Lição 02** — Adicionado [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (consulte «Alterado» — migrado do antigo notebook Semantic Kernel) e ligado no README da lição.
- **Modelos e fornecedores** secção adicionada a [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Alterado

- **Chat Completions → Responses API (Python).** Os exemplos que chamavam diretamente o modelo foram migrados de Chat Completions para a Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), usando o `OpenAI` cliente com o ponto final estável do Azure OpenAI `/openai/v1/` ponto final (não `api_version`). Os exemplos afetados incluem:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — percurso completo de chamada de funções (esquema da ferramenta simplificado para o formato Responses, resultados da ferramenta devolvidos como `function_call_output`, `max_output_tokens`, etc.).
- **GitHub Models → Azure OpenAI.** GitHub Models está obsoleto (será descontinuado em **julho de 2026**) e não suporta a Responses API. Todos os caminhos de código do GitHub Models foram convertidos para Azure OpenAI / Microsoft Foundry nos exemplos Python e .NET:
  - Python: notebooks de fluxo de trabalho da Lição 08 (`01`–`03`), Lição 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + complementar `.md` documentação e os notebooks de fluxo de trabalho dotNET da Lição 08/`.md` (`01`–`03`) utilizam agora `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` com `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** O antigo `02-semantic-kernel.ipynb` foi reescrito para utilizar o Microsoft Agent Framework com Azure OpenAI (Responses API) e renomeado para `02-python-agent-framework-azure-openai.ipynb`.
- **Normalização para `FoundryChatClient` + `as_agent`.** READMEs e código dos notebooks que faziam referência a `AzureAIProjectAgentProvider` foram normalizados segundo o padrão canónico utilizado na Lição 01 e nos exemplos da própria framework: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` com `provider.as_agent(...)`. Atualizado nos READMEs e notebooks das Lições 02–14 (por exemplo, memória da Lição 13, todos os notebooks da Lição 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Nomes dos produtos.** Renomeados em todo o conteúdo em inglês:
  - «Azure AI Foundry» / «Azure AI Studio» → **Microsoft Foundry**
  - «Azure AI Agent Service» → **Microsoft Foundry Agent Service**
  - (Inalterados: «Azure OpenAI», «Azure AI Search», «Azure AI Inference» e os nomes das variáveis de ambiente.)
- **Dependências** ([requirements.txt](../../requirements.txt)):
  - Fixada `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Fixada `openai>=1.108.1` (mínimo para a Responses API).
  - Removida `azure-ai-inference` (era utilizada apenas pelos exemplos GitHub Models migrados).
- **Configuração do ambiente** ([.env.example](../../.env.example)): removidas as variáveis GitHub Models (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); adicionadas `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`e opcionais `AZURE_OPENAI_API_KEY`; nomenclatura atualizada para Microsoft Foundry.
- **Documentação** — Atualizados [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md), e [STUDY_GUIDE.md](./STUDY_GUIDE.md) para o referido (variáveis de ambiente de configuração, excerto de verificação, orientações sobre fornecedores e nomenclatura).

### Removido

- As etapas de integração do GitHub Models e as variáveis de ambiente dos documentos de configuração (substituídas pelo Azure OpenAI / Microsoft Foundry).

### Segurança / Privacidade (limpeza da partilha pública)

- Foram apagadas as saídas de execução dos notebooks Jupyter que expunham um **ID de subscrição do Azure**, grupo de recursos / nomes de recursos e ID de ligação do Bing, bem como **caminhos de ficheiros locais e nomes de utilizador dos programadores**, em:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Confirmou-se que não restam chaves de API, tokens, IDs de subscrição nem caminhos pessoais no conteúdo em inglês controlado pelo repositório (as `GITHUB_TOKEN` referências remanescentes são o token do GitHub Actions nos fluxos de trabalho e o PAT do servidor GitHub MCP na configuração da Lição 11 — ambos legítimos e sem relação com GitHub Models).

### Notas e limitações conhecidas

- **Não executados/compilados.** Estes são exemplos educativos atualizados quanto à correção da API/e à nomenclatura; não foram executados em recursos Azure ativos, e os exemplos .NET não foram compilados neste ambiente. Valide com a sua própria implementação Microsoft Foundry / Azure OpenAI.
- **A implementação do modelo tem de suportar a Responses API.** Utilize uma implementação como `gpt-4.1-mini`, `gpt-4.1`, ou um `gpt-5.x` modelo. Os modelos mais antigos suportam as funcionalidades essenciais de Responses, mas não todas as funcionalidades.
- **Versão da framework de agentes.** Os exemplos destinam-se à versão mais recente do MAF (`>=1.10.0`). A chamada canónica para criar agentes é `client.as_agent(...)`; as APIs foram validadas com a documentação publicada da framework e uma compilação instalada. Se fixar uma versão diferente, confirme a disponibilidade dos métodos (`as_agent` em vez de `create_agent`).
- **Notebook 04 do fluxo de trabalho da Lição 08** mantém intencionalmente `AzureAIAgentClient` (de `agent-framework-azure-ai`) porque utiliza ferramentas alojadas do Microsoft Foundry Agent Service (fundamentação do Bing, interpretador de código); já é baseado em Responses.
- **.Implementação predefinida do .NET.** Dois exemplos de fluxo de trabalho dotNET da Lição 08 tinham anteriormente um modelo específico codificado diretamente; agora utilizam por predefinição `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Se um exemplo depender de entrada multimodal de/visão, defina `AZURE_OPENAI_DEPLOYMENT` para um modelo adequado.
- **Foundry Local** expõe um ponto final compatível com OpenAI **Chat Completions** ponto final e destina-se ao desenvolvimento local; utilize Azure OpenAI / Microsoft Foundry para o conjunto completo de funcionalidades da Responses API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->