# Implantando Agentes Escaláveis com Microsoft Foundry

![Deploying Scalable Agents](../../../translated_images/pt-BR/lesson-16-thumbnail.d78cace536bc5d50.webp)

Até este ponto do curso, você construiu agentes que rodam no seu laptop, dentro de um notebook, guiados por `az login` e um punhado de variáveis de ambiente. Essa é exatamente a forma certa de aprender. Não é a forma certa de executar um agente do qual milhares de clientes dependem às 3 da manhã.

Esta lição é sobre a lacuna entre "funciona na minha máquina" e "funciona, de forma confiável e acessível, em produção." Nós fechamos essa lacuna usando o **Microsoft Foundry** e o **Microsoft Foundry Agent Service**, construindo um agente real de suporte ao cliente que possui ferramentas, recuperação, memória, avaliação e monitoramento.

## Introdução

Esta lição abordará:

- A diferença entre um **agente protótipo** e um **agente implantado**, e por que a transição é principalmente sobre tudo *ao redor* do modelo.
- **Padrões de implantação** para agentes: hospedado no cliente, hospedado como serviço (Agentes Hospedados), e orquestrado por fluxo de trabalho.
- O **ciclo de vida do agente** no Microsoft Foundry — criar, versionar, implantar, avaliar, observar, aposentar.
- **Estratégias de dimensionamento**: roteamento de modelo, cache, concorrência e design sem estado.
- **Observabilidade** com OpenTelemetry e rastreamento Foundry.
- **Otimização de custos** através da seleção de modelos, roteamento e portões de avaliação.
- **Considerações empresariais**: governança, aprovação humana e execução segura de servidores MCP em produção.

## Objetivos de Aprendizagem

Após completar esta lição, você saberá como:

- Escolher o padrão de implantação correto para uma determinada carga de trabalho do agente.
- Implantar um agente no Microsoft Foundry Agent Service para que ele seja versionado, governado e observável.
- Instrumentar um agente para rastreamento e conectar um pipeline de avaliação que roda antes de cada lançamento.
- Aplicar roteamento de modelo e cache para manter a latência e o custo sob controle em escala.
- Adicionar um portão de aprovação humana para ações de alto risco e integrar um servidor MCP de forma segura para produção.

## Pré-requisitos

Esta lição assume que você completou as lições anteriores e está confortável com:

- Construir agentes com o [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lição 14).
- [Uso de Ferramentas](../04-tool-use/README.md) (Lição 4) e [Agentic RAG](../05-agentic-rag/README.md) (Lição 5).
- [Memória de Agente](../13-agent-memory/README.md) (Lição 13) e [Protocolos Agentes / MCP](../11-agentic-protocols/README.md) (Lição 11).
- [Observabilidade e Avaliação](../10-ai-agents-production/README.md) (Lição 10) — esta lição se baseia diretamente nela.

Você também precisará de:

- Uma **assinatura Azure** e um **projeto Microsoft Foundry** com pelo menos um modelo de bate-papo implantado.
- A **Azure CLI** autenticada (`az login`).
- Python 3.12+ e os pacotes do repositório [`requirements.txt`](../../../requirements.txt).

## De Protótipo para Produção: O Que Realmente Muda

Um agente protótipo e um agente em produção compartilham o mesmo loop principal — raciocinar, chamar ferramentas, responder. O que muda é tudo que envolve esse loop. O modelo talvez seja 20% de um agente em produção; os outros 80% são o esqueleto operacional.

| Preocupação | Protótipo | Produção |
| --- | --- | --- |
| **Hospedagem** | Roda no seu notebook | Roda como um serviço hospedado, versionado e distribuído |
| **Identidade** | Seu token `az login` | Identidade gerenciada com RBAC escopado |
| **Estado** | Em memória, perdido ao reiniciar | Externalizado (armazenamento de thread, serviço de memória) |
| **Falha** | Você vê o rastreamento de erro | Tentativas, mecanismos de fallback, carta morta, alertas |
| **Custo** | "São poucos centavos" | Rastreado por requisição, roteado, cacheado, orçado |
| **Qualidade** | Você avalia visualmente a saída | Avaliado automaticamente antes de cada lançamento |
| **Confiança** | Você aprova cada ação | Política + humano-no-loop para ações arriscadas |

Tenha essa tabela em mente. Cada seção abaixo corresponde a uma dessas linhas.

## Padrões de Implantação de Agentes

Existem três padrões que você usará, muitas vezes em combinação.

Antes de escolher um runtime para produção, compare [tipos de agente Microsoft numa visão geral na Lição 02](../02-explore-agentic-frameworks/README.md#tipos-de-agentes-microsoft-em-resumo). Escolha um agente prompt Foundry quando modelo, instruções e ferramentas forem suficientes, ou um agente hospedado quando precisar do seu próprio framework, estado, middleware ou orquestração multiagente. Um agente prompt com o harness Microsoft Copilot (prévia) adiciona trabalho gerenciado multi-etapas com arquivos, ferramentas e habilidades, mas a Microsoft não recomenda esse preview para cargas de trabalho em produção. O harness é uma escolha de runtime para um agente prompt, não um tipo separado de agente.

### 1. Agentes Hospedados no Cliente

O objeto agente vive dentro do processo *seu* aplicativo. Seu código chama o provedor do modelo diretamente; o loop de raciocínio roda no seu serviço. Isso é o que todas as lições anteriores fizeram.

- **Use quando** precisar de controle total sobre o loop, middleware personalizado ou estiver incorporando o agente dentro de um backend existente.
- **Compromisso**: você é responsável por escalar, estado e resiliência.

### 2. Agentes Hospedados (Foundry Agent Service)

Empacote seu próprio código de agente e framework em um container. Seu código controla o loop de raciocínio e orquestração; Foundry executa o container e fornece o endpoint, identidade, escalabilidade e observabilidade. Isso é diferente de um agente prompt, no qual o Foundry também controla a orquestração.

- **Use quando** precisar do seu próprio framework, estado, middleware ou orquestração multiagente com hospedagem gerenciada pelo Foundry.
- **Compromisso**: você ainda mantém a lógica do agente e dependências, mesmo que o Foundry gerencie a hospedagem.

### 3. Fluxos de Trabalho de Agente

Múltiplos agentes (e ferramentas) são compostos em um grafo com fluxo de controle explícito — etapas sequenciais, ramificações, nós de aprovação humana e checkpoints duráveis que podem pausar e retomar. Esta é a capacidade de **Workflows** do Microsoft Agent Framework aplicada em escala de implantação.

- **Use quando** uma única tarefa abrange vários agentes especializados ou requer uma etapa de aprovação no meio.
- **Compromisso**: mais partes móveis; precisa de observabilidade ao nível da orquestração.

```mermaid
flowchart TB
    subgraph P1[Client-Hosted]
        A1[Your App Process] --> M1[Model Provider]
    end
    subgraph P2[Hosted Agent]
        A2[Thin Client] --> F2[Foundry Agent Service]
        F2 --> M2[Your Container: Agent Loop + Model and Tool Calls]
    end
    subgraph P3[Agent Workflow]
        A3[Orchestrator] --> S1[Triage Agent]
        S1 --> S2[Resolver Agent]
        S2 --> H[Human Approval Node]
        H --> S3[Action Agent]
    end
```

## O Ciclo de Vida do Agente no Microsoft Foundry

Implantar um agente não é um `push` único. É um loop, e se parece muito com um ciclo de lançamento de software porque é exatamente isso.

```mermaid
flowchart LR
    Create[Create / Author] --> Version[Version]
    Version --> Evaluate[Evaluate offline]
    Evaluate -->|passes gate| Deploy[Deploy hosted]
    Evaluate -->|fails gate| Create
    Deploy --> Observe[Observe online]
    Observe --> Improve[Collect failures]
    Improve --> Create
    Deploy --> Retire[Retire old version]
```

A ideia chave, trazida da [Lição 10](../10-ai-agents-production/README.md): **avaliação offline é um portão, não uma reflexão tardia.** Uma nova versão do agente não é lançada a menos que ultrapasse seus limiares de avaliação. A observabilidade online então alimenta falhas do mundo real de volta ao seu conjunto de testes offline. Esse é todo o loop.

## Estratégias de Escalonamento

Escalar um agente é diferente de escalar uma API web sem estado, porque cada requisição pode disparar múltiplas chamadas caras a modelos e ferramentas. Quatro técnicas carregam a maior parte da carga.

**Manipulação de requisições sem estado.** Não mantenha estado por usuário na memória do seu processo. Persista os tópicos de conversa no armazenamento de threads Foundry ou em um serviço de memória, assim qualquer instância pode atender qualquer requisição. Isso é o que permite escalar horizontalmente — adicione instâncias, sem sessões pegajosas.

**Roteamento de modelo.** Nem toda requisição precisa do seu modelo mais capaz (e mais caro). Direcione requisições simples — classificação de intenção, respostas factuais curtas — para um modelo pequeno e rápido, e reserve o modelo grande para raciocínio genuíno. O **Model Router** da Foundry pode fazer isso por você, ou você pode implementar um classificador leve. Você construirá a versão DIY no laboratório.

**Cache de respostas.** Muitas dúvidas de suporte são quase duplicadas ("como redefino minha senha?"). Armazene em cache respostas a perguntas comuns e sirva-as sem nem mesmo consultar o modelo. Mesmo uma taxa modesta de acerto em cache reduz significativamente custo e latência.

**Concorrência e backpressure.** Provedores de modelo têm limites de taxa. Controle sua concorrência, use tentativas com recuo exponencial e falhe graciosamente (uma resposta enfileirada "estamos trabalhando nisso" é melhor que um erro 500).

```mermaid
flowchart LR
    Q[User query] --> C{Cache hit?}
    C -->|yes| R[Return cached answer]
    C -->|no| Router{Complexity?}
    Router -->|simple| SLM[Small model]
    Router -->|complex| LLM[Large model]
    SLM --> Out[Response]
    LLM --> Out
    Out --> Store[Cache + trace]
```

## Observabilidade em Produção

Você não pode operar o que não pode ver. Conforme coberto na Lição 10, o Microsoft Agent Framework emite rastreamentos **OpenTelemetry** nativamente — toda chamada a modelo, invocação de ferramenta e passo de orquestração vira um span. Em produção, você exporta esses spans para Microsoft Foundry (ou qualquer backend compatível com OTel) para que possa:

- Rastrear uma única reclamação de cliente de ponta a ponta em cada chamada de modelo e ferramenta.
- Monitorar latência p50/p95 e custo por requisição ao longo do tempo.
- Alertar sobre picos de taxa de erro e anomalias de custo antes dos seus usuários (ou do time financeiro) notarem.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Atributos como `customer.tier` e `routed.model` são o que transformam uma parede de rastreamentos em perguntas respondíveis ("clientes empresariais estão sendo roteados para o modelo pequeno com muita frequência?").

## Otimização de Custos

O custo em agentes de produção é dominado por tokens. Três alavancas, em ordem de impacto:

1. **Dimensionar corretamente o modelo.** Um modelo pequeno que passa seu portão de avaliação é quase sempre mais barato que um grande que também passa. Use a avaliação para *provar* que o modelo pequeno é bom o suficiente em vez de optar pelo maior por precaução.
2. **Roteamento por complexidade.** Como acima — pague o preço do modelo grande apenas para requisições que requerem raciocínio de modelo grande.
3. **Cachear agressivamente.** A chamada de modelo mais barata é a que você nunca faz.

Portões de avaliação e controle de custos são a mesma disciplina vista de ângulos distintos: avaliação diz o *piso de qualidade*, roteamento e cache mantêm você tão perto desse *custo* quanto possível.

## Considerações para Implantação Empresarial

**Governança.** Agentes Hospedados herdam RBAC, segurança de conteúdo e registro de auditoria do Foundry. Dê a cada agente uma identidade gerenciada com o menor privilégio necessário — acesso somente leitura à base de conhecimento, acesso escopado à API de tickets, nada mais.

**Humano no loop.** Algumas ações são consequências demais para automatizar completamente — emitir reembolso, excluir conta, escalar para equipe jurídica. O Microsoft Agent Framework suporta ferramentas que **requerem aprovação**: o agente propõe a ação, a execução é pausada, um humano aprova ou rejeita, e o fluxo de trabalho continua. Você viu esse primitivo na [Lição 6](../06-building-trustworthy-agents/README.md); aqui você o implanta.

**MCP em produção.** [MCP](../11-agentic-protocols/README.md) permite que seu agente consuma ferramentas externas via uma interface padrão. Em produção, trate cada servidor MCP como um limite não confiável: fixe a versão do servidor, rode-o com uma identidade escopada, valide suas saídas e nunca exponha segredos a ele. Um servidor MCP é uma dependência, e dependências são corrigidas, auditadas e têm limites de taxa.

```mermaid
flowchart TB
    subgraph Dev[Development Architecture]
        D1[Notebook] --> D2[Agent Framework]
        D2 --> D3[Model Provider]
        D2 --> D4[Local tools]
    end
    subgraph Deploy[Deployment Architecture]
        E1[CI pipeline] --> E2[Evaluation gate]
        E2 -->|pass| E3[Foundry Agent Service]
        E3 --> E4[Versioned hosted agent]
    end
    subgraph Run[Runtime Architecture]
        F1[Client app] --> F2[Hosted agent]
        F2 --> F3[Model Router]
        F2 --> F4[Azure AI Search RAG]
        F2 --> F5[Memory service]
        F2 --> F6[MCP tools]
        F2 --> F7[OTel -> Foundry tracing]
        F2 --> F8[Human approval]
    end
```

Esses três diagramas — desenvolvimento, implantação, tempo de execução — são o mesmo agente em três estágios de vida. O laboratório que segue te guia na construção dele.

## Laboratório Prático: Um Agente de Suporte ao Cliente Pronto para Produção

Abra [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) e execute-o de ponta a ponta. Você montará um **agente de suporte ao cliente Contoso** com todas as preocupações de produção integradas:

1. **Chamada de ferramentas** — consulte status de pedidos e abra tickets de suporte.
2. **RAG** — responda perguntas de política a partir de uma base de conhecimento (Azure AI Search, com fallback em memória para que o notebook rode sem recurso Search).
3. **Memória** — lembre-se do cliente ao longo das turnos da conversa.
4. **Roteamento de modelo** — um classificador de complexidade direciona cada requisição para um modelo pequeno ou grande.
5. **Cache de respostas** — perguntas repetidas são servidas do cache.
6. **Aprovação humana** — reembolsos acima de um limite pausam para consentimento humano.
7. **Pipeline de avaliação** — um conjunto pequeno de testes offline classifica o agente e atua como portão de lançamento.
8. **Observabilidade** — rastreamento OpenTelemetry em cada requisição.

### Passo a passo

O notebook é organizado para que cada preocupação de produção seja uma seção auto-contida e executável. O coração dele é o manipulador de requisições roteamento-mais-cache:

```python
async def handle_support_request(query: str, customer_id: str) -> str:
    # 1. Serve from cache when we can.
    cached = response_cache.get(normalize(query))
    if cached:
        return cached

    # 2. Route by complexity to control cost.
    model = "gpt-5-nano" if is_simple(query) else "gpt-5-mini"

    # 3. Run the agent inside a trace span for observability.
    with tracer.start_as_current_span("support_request") as span:
        span.set_attribute("routed.model", model)
        span.set_attribute("customer.id", customer_id)
        response = await support_agent.run(query, model=model)

    # 4. Cache and return.
    response_cache.set(normalize(query), response.text)
    return response.text
```

O portão de avaliação que guarda um lançamento é assim:

```python
async def evaluation_gate(agent, test_cases, threshold: float = 0.8) -> bool:
    passed = 0
    for case in test_cases:
        result = await agent.run(case["input"])
        if score_response(result.text, case["expected"]) >= 0.8:
            passed += 1
    pass_rate = passed / len(test_cases)
    print(f"Evaluation pass rate: {pass_rate:.0%} (gate: {threshold:.0%})")
    return pass_rate >= threshold  # only deploy if the gate passes
```

Leia cada linha — o notebook mantém os primitivos deliberadamente pequenos para que nada fique escondido por trás de uma chamada de framework.

## Validando um Agente Implantado com Testes de Fumaça

O portão de avaliação acima roda *offline* contra seu objeto agente. Uma vez que o agente está implantado como um Agente Hospedado, você precisa de mais um cheque, ainda mais barato: **o endpoint implantado está realmente respondendo?**

Implantar "com sucesso" somente prova que o plano de controle aceitou a definição — não prova que o agente responde. Uma dependência faltante, um roteamento de modelo ruim ou uma conexão expirada podem deixar uma implantação verde que não retorna nada. Um **teste de fumaça** detecta isso em segundos, a cada implantação, sem o custo de uma avaliação completa.

Este repositório oferece um pipeline pronto para uso para teste de fumaça baseado no GitHub Action [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test):

- **Catálogo** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) contém prompts e afirmações para o agente de suporte Contoso (respostas baseadas em políticas, consulta de pedidos, mantendo o foco e continuidade de tópico em múltiplas interações). Catálogos para agentes de outras lições coexistem ao lado — veja [`tests/README.md`](../tests/README.md).
- **Fluxo de Trabalho** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) faz login com Azure OIDC e envia via POST cada prompt para o endpoint de Respostas do agente, falhando o trabalho em qualquer afirmação incorreta.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Execute a partir da aba **Actions** assim que seu agente estiver implantado, fornecendo o endpoint do projeto Foundry e o nome do agente. A identidade federada precisa da função **Azure AI User** no escopo do projeto Foundry. Pense nas camadas como uma pirâmide: testes de fumaça (acessível e respondendo?) rodam a cada implantação, avaliação offline (bom o suficiente para liberar?) ocorre antes da promoção, e avaliação online (como está se saindo no ambiente real?) acontece continuamente.

## Verificação de Conhecimento

Teste seu entendimento antes de avançar para o exercício.

**1. Aproximadamente quanto de um agente de produção é "o modelo" e qual é o restante?**

<details>
<summary>Resposta</summary>

O modelo é uma minoria do sistema — frequentemente citado como cerca de 20%. O restante é o esqueleto operacional: hospedagem e versionamento, identidade e RBAC, estado externalizado, tratamento de falhas, controle de custos, avaliação e controles com intervenção humana. Passar para produção é basicamente construir tudo *em torno* do ciclo de raciocínio.
</details>

**2. Quando você escolheria um Agente Hospedado em vez de um agente hospedado no cliente?**

<details>
<summary>Resposta</summary>

Escolha um agente hospedado quando quiser manter seu próprio framework e ciclo de raciocínio enquanto a Foundry gerencia hospedagem do container, o endpoint, escalonamento, identidade e observabilidade. Você ainda mantém seu código e dependências. Escolha hospedagem no cliente quando esse código precisa ficar no seu próprio processo de aplicação; escolha um agente de prompt quando quiser que a Foundry também gerencie a orquestração.
</details>

**3. Por que um agente escalável deve ser sem estado na memória do próprio processo?**

<details>
<summary>Resposta</summary>

Assim qualquer instância pode atender a qualquer requisição, o que permite escalonamento horizontal sem sessões fixas. O estado da conversa por usuário fica externalizado em um repositório de threads ou serviço de memória. Se o estado estivesse na memória do processo, você o perderia na reinicialização e não poderia distribuir a carga livremente.
</details>

**4. Qual problema o roteamento de modelo resolve e como ele se relaciona à avaliação?**

<details>
<summary>Resposta</summary>

O roteamento envia requisições simples para um modelo pequeno, barato e rápido e reserva o modelo grande para raciocínio genuíno, controlando tanto latência quanto custo. Relaciona-se à avaliação porque a avaliação é o que *prova* que o modelo pequeno é bom o suficiente para uma classe de requisições — roteamento sem avaliação é um palpite.
</details>

**5. O que é um "portão de avaliação" e onde ele fica no ciclo de vida?**

<details>
<summary>Resposta</summary>

Um portão de avaliação executa um conjunto de testes offline contra uma nova versão do agente e bloqueia a implantação a menos que a taxa de aprovação ultrapasse um limite. Ele fica entre "versão" e "implantação" no ciclo de vida, tornando a qualidade uma pré-condição para a liberação em vez de algo checado após o envio.
</details>

**6. Por que um servidor MCP deve ser tratado como uma fronteira não confiável em produção?**

<details>
<summary>Resposta</summary>

Porque é uma dependência externa à qual seu agente faz chamadas. Você deve fixar sua versão, executá-lo com uma identidade com escopo, validar suas saídas, limitar a taxa de acesso e nunca expor segredos a ele — a mesma disciplina aplicada a qualquer dependência terceirizada. Suas saídas alimentam o raciocínio do seu agente, então confiança não validada é um risco de segurança.
</details>

**7. Qual mudança única costuma ter o maior impacto no custo do agente em produção, e por quê?**

<details>
<summary>Resposta</summary>

Ajustar o tamanho do modelo — usando o menor modelo que ainda passe no seu portão de avaliação. O custo é dominado por tokens, e um modelo menor que atenda ao padrão de qualidade é quase sempre mais barato que um maior. Cache e roteamento reduzem o custo ainda mais, mas escolher o modelo base certo tem o maior efeito de primeira ordem.
</details>

**8. Qual é o papel dos atributos de span como `customer.tier` e `routed.model` na observabilidade?**

<details>
<summary>Resposta</summary>

Eles transformam rastreamentos brutos em perguntas comerciais respondíveis. Sem atributos, você tem uma parede de spans; com eles, você pode perguntar "os clientes empresariais estão sendo roteados para o modelo pequeno com muita frequência?" ou "qual modelo lida com nossas requisições mais lentas?" Atributos são como você fatiar a telemetria pelas dimensões que importam para sua operação.
</details>

## Exercício

Pegue o agente de suporte ao cliente do laboratório e o fortaleça para um cenário específico: **um agente de suporte de faturamento por assinatura para uma empresa SaaS.**

Sua submissão deve:

1. **Substituir as ferramentas** por outras relevantes à cobrança: `get_subscription_status`, `get_invoice` e `issue_credit` (créditos acima de $50 requerem aprovação humana).
2. **Adicionar três documentos RAG** cobrindo a política de reembolso da empresa, ciclo de faturamento e política de cancelamento.
3. **Estender o conjunto de avaliação** para ao menos oito casos, incluindo pelo menos dois que *devem* acionar o caminho de aprovação humana, e confirmar se seu portão de avaliação passa ou falha corretamente.
4. **Adicionar um relatório de custo**: depois de rodar dez consultas variadas pelo agente, imprimir quantas foram para o modelo pequeno, quantas para o modelo grande e quantas foram atendidas do cache.

Escreva um parágrafo curto (em uma célula markdown) explicando qual regra de roteamento de modelo você escolheu e como você a validaria com tráfego real. Não existe uma única resposta correta — você será avaliado se as preocupações de produção estiverem conectadas de forma coerente.

## Resumo

Nesta lição você moveu um agente do protótipo para a produção com Microsoft Foundry:

- A transição para produção é principalmente sobre o **esqueleto operacional** em torno do modelo — hospedagem, identidade, estado, tratamento de falhas, custo, qualidade e confiança.
- Você aprendeu os três **padrões de implantação** — hospedagem no cliente, Agentes Hospedados e Fluxos de Trabalho de Agentes — e quando cada um se encaixa.
- Você percorreu o **ciclo de vida do agente**, onde a **avaliação offline atua como portão de liberação** e a observabilidade online realimenta falhas para o conjunto de testes.
- Você aplicou **estratégias de escalonamento** — design sem estado, roteamento de modelo, cache e concorrência limitada — e conectou elas à **otimização de custo**.
- Você conectou **controles empresariais**: RBAC, aprovação humana no loop e integração MCP segura em produção.
- Você construiu um **agente de suporte ao cliente pronto para produção** que amarra todas essas preocupações em código executável.

A próxima lição faz a jornada oposta: ao invés de escalar agentes para a nuvem, você os trará *para baixo* a uma única máquina do desenvolvedor e os executará inteiramente localmente.

## Recursos Adicionais

- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Documentação Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/agents/overview" target="_blank">Visão geral do Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/ai-foundry/openai/concepts/model-router" target="_blank">Model Router no Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">GitHub Action de Teste de Fumaça AI</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Protocolo de Contexto de Modelo (MCP)</a>

## Lição Anterior

[Construindo Agentes de Uso Computacional (CUA)](../15-browser-use/README.md)

## Próxima Lição

[Criando Agentes de IA Locais](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->