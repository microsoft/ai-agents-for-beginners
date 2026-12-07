# Alojamento Escalável de Agentes com Microsoft Foundry

![Alojamento Escalável de Agentes](../../../translated_images/pt-PT/lesson-16-thumbnail.d78cace536bc5d50.webp)

Até este ponto do curso, construiu agentes que correm no seu portátil, dentro de um notebook, impulsionados por `az login` e um punhado de variáveis de ambiente. Essa é exatamente a forma certa de aprender. Não é a forma certa de executar um agente do qual milhares de clientes dependem às 3 da manhã.

Esta lição trata da distância entre "funciona na minha máquina" e "funciona, de forma fiável e acessível, em produção." Fechamos essa distância usando **Microsoft Foundry** e o **Microsoft Foundry Agent Service**, e fazemos isso ao construir um agente real de suporte ao cliente que possui ferramentas, recuperação, memória, avaliação e monitorização.

## Introdução

Esta lição irá cobrir:

- A diferença entre um **agente protótipo** e um **agente alojado**, e por que a transição é principalmente sobre tudo *à volta* do modelo.
- **Padrões de alojamento** para agentes: alojado pelo cliente, alojado como serviço (Agentes Alojados), e orquestrado por workflows.
- O **ciclo de vida do agente** no Microsoft Foundry — criar, versionar, alojar, avaliar, observar, reformar.
- **Estratégias de escalabilidade**: encaminhamento do modelo, cache, concorrência e desenho sem estado.
- **Observabilidade** com OpenTelemetry e rastreamento Foundry.
- **Otimização de custos** através da seleção do modelo, encaminhamento e portas de avaliação.
- **Considerações empresariais**: governança, aprovação humana, e execução segura de servidores MCP em produção.

## Objetivos de Aprendizagem

Após completar esta lição, saberá como:

- Escolher o padrão de alojamento certo para uma dada carga de trabalho do agente.
- Alojamento de um agente no Microsoft Foundry Agent Service para que seja versionado, governado e observável.
- Instrumentar um agente para rastreamento e configurar uma pipeline de avaliação que corre antes de cada versão.
- Aplicar encaminhamento do modelo e cache para manter a latência e o custo sob controlo em escala.
- Adicionar uma porta de aprovação humana para ações de alto risco e integrar um servidor MCP de forma segura em produção.

## Pré-requisitos

Esta lição assume que completou as lições anteriores e está confortável com:

- Construção de agentes com o [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lição 14).
- [Uso de Ferramentas](../04-tool-use/README.md) (Lição 4) e [Agentic RAG](../05-agentic-rag/README.md) (Lição 5).
- [Memória do Agente](../13-agent-memory/README.md) (Lição 13) e [Protocolos Agentes / MCP](../11-agentic-protocols/README.md) (Lição 11).
- [Observabilidade e Avaliação](../10-ai-agents-production/README.md) (Lição 10) — esta lição constrói diretamente nessa.

Também precisará de:

- Uma **subscrição Azure** e um **projeto Microsoft Foundry** com pelo menos um modelo de chat alojado.
- A **Azure CLI** autenticada (`az login`).
- Python 3.12+ e os pacotes no repositório [`requirements.txt`](../../../requirements.txt).

## De Protótipo para Produção: O Que Realmente Muda

Um agente protótipo e um agente em produção partilham o mesmo ciclo central — raciocinar, chamar ferramentas, responder. O que muda é tudo o que está à volta desse ciclo. O modelo é talvez 20% de um agente em produção; os outros 80% são o esqueleto operacional.

| Preocupação | Protótipo | Produção |
| --- | --- | --- |
| **Alojamento** | Corre no seu notebook | Corre como serviço alojado, versionado e implementado |
| **Identidade** | O seu token `az login` | Identidade gerida com RBAC com escopo |
| **Estado** | Em memória, perdido na reinicialização | Exteriorizado (armazenamento em thread, serviço de memória) |
| **Falha** | Vê o traceback | Repetições, alternativas, dead-letter, alertas |
| **Custo** | "São uns cêntimos" | Rastreado por pedido, encaminhado, cacheado, orçamentado |
| **Qualidade** | Avalia visualmente a saída | Avaliado automaticamente antes de cada versão |
| **Confiança** | Aprova cada ação | Política + humano no ciclo para ações de risco |

Tenha esta tabela em mente. Cada secção abaixo corresponde a uma destas linhas.

## Padrões de Alojamento de Agentes

Existem três padrões que usará, frequentemente em combinação.

Antes de escolher um runtime para produção, compare os [tipos de agentes Microsoft rapidamente na Lição 02](../02-explore-agentic-frameworks/README.md#tipos-de-agentes-microsoft-de-um-olhar). Escolha um agente por prompt Foundry quando o modelo, instruções e ferramentas forem suficientes, ou um agente alojado quando precisar do seu próprio framework, estado, middleware, ou orquestração multi-agente. Um agente por prompt com o arnês Microsoft Copilot (pré-visualização) adiciona trabalho multi-etapas gerido sobre ficheiros, ferramentas e skills, mas a Microsoft não recomenda esta pré-visualização para cargas em produção. O arnês é uma escolha de runtime para um agente por prompt, não um tipo separado de agente.

### 1. Agentes Alojados pelo Cliente

O objeto agente vive dentro do *seu* processo de aplicação. O seu código chama diretamente o fornecedor do modelo; o ciclo de raciocínio corre no seu serviço. É isto que todas as lições anteriores fizeram.

- **Use quando** precisar de controlo total sobre o ciclo, middleware personalizado, ou estiver a embutir o agente dentro de um backend existente.
- **Compromisso**: fica responsável pela escalabilidade, estado e resiliência.

### 2. Agentes Alojados (Foundry Agent Service)

Empacote o seu código e framework de agente num contentor. O seu código é responsável pelo ciclo de raciocínio e orquestração; o Foundry corre o contentor e fornece o endpoint, identidade, escalabilidade e observabilidade. Isto é diferente de um agente por prompt, onde o Foundry também gere a orquestração.

- **Use quando** precisar do seu próprio framework, estado, middleware, ou orquestração multi-agente com alojamento gerido pelo Foundry.
- **Compromisso**: ainda mantém a lógica e dependências do agente, embora o Foundry gere o alojamento.

### 3. Workflows de Agentes

Vários agentes (e ferramentas) são compostos numa grafo com fluxo de controlo explícito — passos sequenciais, ramificações, nós de aprovação humana, e checkpoints duráveis que podem pausar e retomar. Esta é a capacidade **Workflows** do Microsoft Agent Framework aplicada em escala de alojamento.

- **Use quando** uma única tarefa abarca vários agentes especializados ou exige um passo de aprovação no meio.
- **Compromisso**: mais partes móveis; necessita de observabilidade ao nível da orquestração.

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

Alojar um agente não é um `push` único. É um ciclo, e assemelha-se muito a um ciclo de lançamento de software porque é exatamente isso.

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

A ideia chave, transferida da [Lição 10](../10-ai-agents-production/README.md): **a avaliação offline é uma porta, não uma reflexão tardia.** Uma nova versão do agente não é lançada a menos que ultrapasse os seus limiares de avaliação. A observabilidade online então retroalimenta falhas do mundo real no seu conjunto de testes offline. Esse é todo o ciclo.

## Estratégias de Escalabilidade

Escalar um agente é diferente de escalar uma API web sem estado, porque cada pedido pode desencadear várias chamadas dispendiosas a modelos e ferramentas. Quatro técnicas assumem a maior parte da carga.

**Tratamento de pedidos sem estado.** Não mantenha estado por utilizador na memória do processo. Persevere os fios de conversa na loja de threads Foundry ou num serviço de memória para que qualquer instância possa tratar qualquer pedido. Isto é o que lhe permite escalar horizontalmente — adicionar instâncias, sem sessões fixas.

**Encaminhamento do modelo.** Nem todos os pedidos necessitam do seu modelo mais capaz (e mais caro). Encaminhe pedidos simples — classificação de intenção, respostas factuais curtas — para um modelo pequeno e rápido, e reserve o modelo grande para raciocínios genuínos. O **Model Router** do Foundry pode fazer isto por si, ou pode implementar o seu próprio classificador leve. Construirá a versão DIY no laboratório.

**Cache de respostas.** Muitas consultas de suporte são quase duplicadas ("como redefino a minha palavra-passe?"). Cache as respostas às perguntas comuns e sirva-as sem recorrer ao modelo. Mesmo uma taxa de acerto modesta no cache reduz significativamente custo e latência.

**Concorrência e backpressure.** Os fornecedores de modelos têm limites de taxa. Limite sua concorrência, use repetições com backoff exponencial, e falhe com graça (uma resposta enfileirada a dizer "estamos em cima disso" é melhor que um 500).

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

Não pode operar o que não consegue ver. Como abordado na Lição 10, o Microsoft Agent Framework emite rastreamentos **OpenTelemetry** nativamente — cada chamada de modelo, invocação de ferramenta, e passo de orquestração torna-se numa span. Em produção exporta essas spans para Microsoft Foundry (ou qualquer backend compatível com OTel) para que possa:

- Rastrear uma única reclamação de cliente de ponta a ponta através de todas as chamadas de modelo e ferramenta.
- Ver a latência p50/p95 e custos por pedido ao longo do tempo.
- Alertar sobre picos de taxa de erro e anomalias de custo antes que os seus utilizadores (ou a equipa financeira) reparem.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Atributos como `customer.tier` e `routed.model` são o que transformam uma parede de rastreamentos em perguntas passíveis de resposta ("os clientes empresariais estão a ser encaminhados para o modelo pequeno com demasiada frequência?").

## Otimização de Custos

O custo em agentes de produção é dominado por tokens. Três alavancas, por ordem de impacto:

1. **Dimensionar correctamente o modelo.** Um modelo pequeno que passe a sua porta de avaliação é quase sempre mais barato que um modelo grande que também passe. Use a avaliação para *provar* que o modelo pequeno é suficientemente bom em vez de optar por defeito pelo maior modelo por precaução.
2. **Encaminhar por complexidade.** Como acima — pague preços de modelo grande apenas para pedidos que necessitem de raciocínio de modelo grande.
3. **Cache agressivamente.** A chamada de modelo mais barata é aquela que nunca faz.

Portas de avaliação e controlo de custos são a mesma disciplina vista por dois ângulos: avaliação indica o *piso de qualidade*, encaminhamento e cache mantém o *custo* perto desse piso tanto quanto possível.

## Considerações Empresariais para Alojamento

**Governança.** Agentes Alojados herdam o RBAC, segurança de conteúdo e registo de auditoria do Foundry. Dê a cada agente uma identidade gerida com o menor privilégio necessário — acesso só de leitura à base de conhecimento, acesso com escopo à API de tickets, nada mais.

**Humano no ciclo.** Algumas ações são demasiado consequentes para automatizar completamente — emitir um reembolso, apagar uma conta, escalar para a equipa legal. O Microsoft Agent Framework suporta ferramentas **que requerem aprovação**: o agente propõe a ação, a execução pausa, um humano aprova ou rejeita, e o workflow retoma. Viu o primitivo na [Lição 6](../06-building-trustworthy-agents/README.md); aqui o implementa.

**MCP em produção.** [MCP](../11-agentic-protocols/README.md) permite que o seu agente consuma ferramentas externas através de uma interface padrão. Em produção, trate cada servidor MCP como uma fronteira não confiável: fixe a versão do servidor, execute-o com identidade com escopo, valide as saídas, e nunca exponha segredos a ele. Um servidor MCP é uma dependência, e dependências são corrigidas, auditadas, e sujeitas a limitação de taxa.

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

Esses três diagramas — desenvolvimento, alojamento, runtime — são o mesmo agente em três fases da sua vida. O laboratório que se segue guia-o na construção do mesmo.

## Laboratório Prático: Um Agente de Suporte ao Cliente Pronto para Produção

Abra [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) e siga-o de ponta a ponta. Montará um **agente Contoso de suporte ao cliente** com todas as preocupações de produção ligadas:

1. **Chamada de ferramentas** — consultar o estado do pedido e abrir tickets de suporte.
2. **RAG** — responder a perguntas de políticas a partir de uma base de conhecimento (Azure AI Search, com fallback em memória para que o notebook funcione sem recurso ao Search).
3. **Memória** — lembrar o cliente através das conversas.
4. **Encaminhamento do modelo** — um classificador de complexidade encaminha cada pedido para modelo pequeno ou grande.
5. **Cache de respostas** — perguntas repetidas são servidas a partir do cache.
6. **Aprovação humana** — reembolsos acima de um limite pausam para aprovação humana.
7. **Pipeline de avaliação** — um pequeno conjunto de testes offline pontua o agente e atua como porta de lançamento.
8. **Observabilidade** — rastreamento OpenTelemetry em cada pedido.

### Passo-a-passo

O notebook está organizado para que cada preocupação de produção seja uma secção autónoma e executável. O coração é o manipulador de pedidos com encaminhamento mais cache:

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

A porta de avaliação que protege um lançamento parece isto:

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

Leia cada linha — o notebook mantém os primitivos deliberadamente pequenos para que nada esteja escondido atrás de uma chamada de framework.

## Validação de um Agente Alojado com Testes Smoke

A porta de avaliação acima executa-se *offline* contra o seu objeto agente. Uma vez que o agente está alojado como Agente Alojado, precisa de mais um teste, ainda mais barato: **o endpoint alojado realmente responde?**

Alojamento "com sucesso" só prova que o plano de controlo aceitou a definição — não prova que o agente responde. Uma dependência em falta, encaminhamento do modelo errado ou uma ligação expirada podem deixar um alojamento verde que não retorna nada. Um **teste smoke** apanha isso em segundos, em cada alojamento, sem o custo de uma avaliação completa.

Este repositório disponibiliza uma pipeline de teste smoke pronta a usar construída com o GitHub Action [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test):

- **Catálogo** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) contém prompts e afirmações para o agente de suporte Contoso (respostas de política fundamentadas, consulta de encomendas, manter o tema, e continuidade de conversas com múltiplos turnos). Catálogos para agentes de outras lições vivem ao lado — veja [`tests/README.md`](../tests/README.md).
- **Fluxo de Trabalho** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) inicia sessão com Azure OIDC e faz POST de cada prompt ao ponto de extremidade Responses do agente, falhando a tarefa se alguma afirmação falhar.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Execute-o na aba **Actions** assim que o seu agente estiver implementado, fornecendo o endpoint do projeto Foundry e o nome do agente. A identidade federada precisa do papel **Azure AI User** ao nível do projeto Foundry. Pense nas camadas como uma pirâmide: testes básicos (acessível e responde?) são executados em cada deploy, avaliação offline (bom o suficiente para enviar?) corre antes da promoção, e avaliação online (como está a correr na prática?) corre continuamente.

## Verificação de Conhecimento

Teste a sua compreensão antes de avançar para a tarefa.

**1. Aproximadamente quanto de um agente de produção é "o modelo", e o que é o resto?**

<details>
<summary>Resposta</summary>

O modelo é uma minoria do sistema — frequentemente citado como cerca de 20%. O resto é o esqueleto operacional: alojamento e versionamento, identidade e RBAC, estado externalizado, tratamento de erros, monitorização de custos, avaliação e controlos human-in-the-loop. Passar para produção é principalmente construir tudo *à volta* do ciclo de raciocínio.
</details>

**2. Quando escolheria um Agente Hospedado em vez de um agente hospedado no cliente?**

<details>
<summary>Resposta</summary>

Escolha um agente hospedado quando quiser manter o seu próprio framework e ciclo de raciocínio enquanto o Foundry gere o alojamento do contentor, o endpoint, o dimensionamento, a identidade e a observabilidade. Ainda mantém o seu código e dependências. Escolha client-hosted quando esse código precisar de permanecer no seu próprio processo de aplicação; escolha um agente prompt quando quiser que o Foundry também detenha a orquestração.
</details>

**3. Por que motivo um agente escalável deve ser sem estado na sua memória de processo?**

<details>
<summary>Resposta</summary>

Para que qualquer instância possa tratar qualquer pedido, o que permite dimensionamento horizontal sem sessões persistentes. O estado da conversa por utilizador é externalizado para um armazenador de threads ou serviço de memória. Se o estado vivesse na memória do processo, perderia após reinício e não poderia distribuir carga livremente.
</details>

**4. Que problema a encaminhamento de modelos resolve, e como se relaciona com a avaliação?**

<details>
<summary>Resposta</summary>

O encaminhamento envia pedidos simples para um modelo pequeno, barato e rápido e reserva o modelo grande para raciocínio genuíno, controlando tanto a latência como o custo. Relaciona-se com a avaliação porque a avaliação é o que *prova* que o modelo pequeno é suficientemente bom para uma classe de pedidos — encaminhamento sem avaliação é um palpite.
</details>

**5. O que é um "portão de avaliação" e onde se situa no ciclo de vida?**

<details>
<summary>Resposta</summary>

Um portão de avaliação executa um conjunto de testes offline contra uma nova versão do agente e bloqueia a implementação a menos que a taxa de aprovação ultrapasse um limiar. Está entre "versão" e "deploy" no ciclo de vida, fazendo da qualidade uma pré-condição para o lançamento e não algo que se verifica depois de lançar.
</details>

**6. Por que um servidor MCP deve ser tratado como uma fronteira não confiável em produção?**

<details>
<summary>Resposta</summary>

Porque é uma dependência externa à qual o seu agente chama. Deve fixar a sua versão, executar com uma identidade restrita, validar as suas saídas, aplicar limitação de taxa, e nunca expor segredos a ele — a mesma disciplina que se aplica a qualquer dependência externa. As suas saídas alimentam o raciocínio do seu agente, por isso confiança sem validação é um risco de segurança.
</details>

**7. Qual a alteração que costuma ter maior impacto no custo de um agente de produção, e porquê?**

<details>
<summary>Resposta</summary>

Dimensionar correctamente o modelo — usar o modelo mais pequeno que ainda passe o seu portão de avaliação. O custo é dominado por tokens, e um modelo mais pequeno que atinja o patamar de qualidade é quase sempre mais barato que um maior. Cache e encaminhamento reduzem ainda mais o custo, mas escolher o modelo base certo tem o maior efeito de primeira ordem.
</details>

**8. Que papel têm os atributos span como `customer.tier` e `routed.model` na observabilidade?**

<details>
<summary>Resposta</summary>

Transformam traços brutos em perguntas de negócios respondíveis. Sem atributos tem um muro de spans; com eles pode perguntar "os clientes empresariais estão a ser encaminhados para o modelo pequeno com que frequência?" ou "qual modelo trata os nossos pedidos mais lentos?" Os atributos permitem segmentar a telemetria pelas dimensões importantes para a sua operação.
</details>

## Tarefa

Pegue no agente de suporte ao cliente do laboratório e reforce-o para um cenário específico: **um agente de suporte de faturação para uma empresa SaaS.**

A sua submissão deve:

1. **Substituir as ferramentas** por outras relevantes para faturação: `get_subscription_status`, `get_invoice`, e `issue_credit` (créditos acima de $50 requerem aprovação humana).
2. **Adicionar três documentos RAG** cobrindo a política de reembolso, ciclo de faturação, e política de cancelamento da empresa.
3. **Expandir o conjunto de avaliação** para pelo menos oito casos, incluindo pelo menos dois que *devem* disparar o caminho de aprovação humana, e confirmar que o seu portão de avaliação passa ou falha corretamente.
4. **Adicionar um relatório de custos**: depois de executar dez consultas mistas pelo agente, indicar quantas foram para o modelo pequeno, quantas para o modelo grande, e quantas foram servidas a partir do cache.

Escreva um pequeno parágrafo (numa célula markdown) explicando qual regra de encaminhamento de modelos escolheu e como a validaria com tráfego real. Não há uma resposta certa — o que será avaliado é se as preocupações de produção estão coerentemente integradas.

## Resumo

Nesta lição passou um agente de protótipo para produção com Microsoft Foundry:

- O salto para produção é principalmente sobre o **esqueleto operacional** à volta do modelo — alojamento, identidade, estado, tratamento de falhas, custo, qualidade e confiança.
- Aprendeu os três **padrões de implementação** — client-hosted, Hosted Agents, e Agent Workflows — e quando usar cada um.
- Percorreu o **ciclo de vida do agente**, onde a avaliação **offline funciona como um portão de lançamento** e a observabilidade online retroalimenta falhas ao conjunto de testes.
- Aplicou **estratégias de escalamento** — design sem estado, encaminhamento de modelos, cache, e concorrência limitada — e ligou-as à **otimização de custos**.
- Integrado **controlos empresariais**: RBAC, aprovação human-in-the-loop, e integração MCP segura para produção.
- Criou um **agente de suporte ao cliente pronto para produção** que integra todas estas preocupações num código executável.

A lição seguinte faz a viagem oposta: em vez de escalar agentes para a cloud, irá trazê-los *para baixo* para uma única máquina de desenvolvimento e executá-los inteiramente localmente.

## Recursos Adicionais

- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Documentação Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/agents/overview" target="_blank">Visão geral do Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/ai-foundry/openai/concepts/model-router" target="_blank">Model Router no Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Lição Anterior

[Construir Agentes de Utilização de Computador (CUA)](../15-browser-use/README.md)

## Próxima Lição

[Criar Agentes de IA Locais](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->