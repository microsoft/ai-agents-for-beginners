# Implementar agentes escaláveis com o Microsoft Foundry

![Implementar agentes escaláveis](../../../translated_images/pt-PT/lesson-16-thumbnail.d78cace536bc5d50.webp)

Até este ponto do curso, criou agentes que são executados no seu portátil, dentro de um notebook, controlados por `az login` e um punhado de variáveis de ambiente. É exatamente a forma certa de aprender. Mas não é a forma certa de executar um agente de que milhares de clientes dependem às 3 da manhã.

Esta lição aborda a diferença entre «funciona na minha máquina» e «funciona de forma fiável e económica em produção». Eliminamos essa diferença com o **Microsoft Foundry** e o **Microsoft Foundry Agent Service**, construindo um verdadeiro agente de apoio ao cliente com ferramentas, recuperação, memória, avaliação e monitorização.

## Introdução

Esta lição abordará:

- A diferença entre um **agente de protótipo** e um **agente implementado**, e por que razão a transição diz respeito sobretudo a tudo o que está *à volta* do modelo.
- **Padrões de implementação** de agentes: alojados no cliente, alojados num serviço (Hosted Agents) e orquestrados por fluxos de trabalho.
- O **ciclo de vida do agente** no Microsoft Foundry — criar, controlar versões, implementar, avaliar, observar, desativar.
- **Estratégias de escalabilidade**: encaminhamento de modelos, colocação em cache, simultaneidade e conceção sem estado.
- **Observabilidade** com OpenTelemetry e rastreio do Foundry.
- **Otimização de custos** através da seleção e do encaminhamento de modelos, e de critérios de avaliação.
- **Considerações empresariais**: governação, aprovação humana e execução segura de servidores MCP em produção.

## Objetivos de aprendizagem

Depois de concluir esta lição, saberá como:

- Escolher o padrão de implementação adequado para uma determinada carga de trabalho de agente.
- Implementar um agente no Microsoft Foundry Agent Service para que tenha controlo de versões, governação e observabilidade.
- Instrumentar um agente para rastreio e configurar um pipeline de avaliação executado antes de cada lançamento.
- Aplicar o encaminhamento e a colocação em cache de modelos para manter a latência e os custos sob controlo à escala.
- Adicionar um ponto de aprovação humana para ações de alto risco e integrar um servidor MCP de forma segura em produção.

## Pré-requisitos

Esta lição pressupõe que concluiu as lições anteriores e que se sente à vontade para:

- Criar agentes com o [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lição 14).
- [Utilização de ferramentas](../04-tool-use/README.md) (Lição 4) e [RAG agentic](../05-agentic-rag/README.md) (Lição 5).
- [Memória de agente](../13-agent-memory/README.md) (Lição 13) e [Protocolos agentic / MCP](../11-agentic-protocols/README.md) (Lição 11).
- [Observabilidade e avaliação](../10-ai-agents-production/README.md) (Lição 10) — esta lição baseia-se diretamente nessa.

Também precisará de:

- Uma **subscrição do Azure** e um **projeto do Microsoft Foundry** com, pelo menos, um modelo de chat implementado.
- A **CLI do Azure** com sessão iniciada no diretório do projeto e com a função **Foundry User** no projeto. Siga as [instruções de configuração do curso e as verificações de início de sessão](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ e os pacotes no repositório [`requirements.txt`](../../../requirements.txt).

Uma implementação e os dados de política em memória são suficientes para todo o notebook. Para experimentar dois níveis de encaminhamento, defina `AZURE_AI_SMALL_MODEL` e `AZURE_AI_LARGE_MODEL` com nomes de implementações existentes no mesmo projeto. Para usar opcionalmente o Azure AI Search, forneça `AZURE_SEARCH_SERVICE_ENDPOINT` e uma chave de consulta só de leitura em `AZURE_SEARCH_API_KEY`. O índice existente (`contoso-policies` ou `AZURE_SEARCH_INDEX_NAME`) tem de conter texto de políticas pesquisável e devolvê-lo num campo `content` recuperável. O notebook consulta o índice; não o cria nem preenche.

## Do protótipo à produção: o que muda realmente

Um agente de protótipo e um agente de produção partilham o mesmo ciclo principal — raciocinar, chamar ferramentas, responder. O que muda é tudo o que envolve esse ciclo. O modelo representa talvez 20% de um agente de produção; os outros 80% são a estrutura operacional.

| Aspeto | Protótipo | Produção |
| --- | --- | --- |
| **Alojamento** | É executado no seu notebook | É executado como serviço alojado, com controlo de versões e implementação faseada |
| **Identidade** | O seu token `az login` | Identidade gerida com RBAC de âmbito limitado |
| **Estado** | Em memória, perde-se ao reiniciar | Externalizado (armazenamento de threads, serviço de memória) |
| **Falhas** | Vê o traceback | Novas tentativas, alternativas, fila de mensagens não entregues, alertas |
| **Custo** | «São alguns cêntimos» | Registado por pedido, encaminhado, colocado em cache, orçamentado |
| **Qualidade** | Avalia o resultado a olho | Avaliado automaticamente antes de cada lançamento |
| **Confiança** | Aprova todas as ações | Políticas + supervisão humana para ações de risco |

Tenha esta tabela presente. Cada secção abaixo corresponde a uma destas linhas.

## Padrões de implementação de agentes

Existem três padrões que irá utilizar, muitas vezes em combinação.

Antes de escolher um ambiente de execução de produção, compare os [tipos de agentes da Microsoft de relance na Lição 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Escolha um agente de prompt do Foundry quando o modelo, as instruções e as ferramentas forem suficientes, ou um agente alojado quando precisar da sua própria framework, estado, middleware ou orquestração de vários agentes. Um agente de prompt com o harness do Microsoft Copilot (pré-visualização) acrescenta gestão de ficheiros, ferramentas e competências em várias etapas, mas a Microsoft não recomenda esta pré-visualização para cargas de trabalho de produção. O harness é uma escolha de ambiente de execução para um agente de prompt, não um tipo de agente separado.

### 1. Agentes alojados no cliente

O objeto do agente reside no processo da *sua* aplicação. O seu código chama diretamente o fornecedor do modelo; o ciclo de raciocínio é executado no seu serviço. Foi isso que aconteceu em todas as lições anteriores.

- **Utilize-o quando** precisar de controlo total sobre o ciclo, de middleware personalizado ou de incorporar o agente num backend existente.
- **Compromisso**: fica a seu cargo gerir a escalabilidade, o estado e a resiliência.

### 2. Agentes alojados (Foundry Agent Service)

Empacote o seu próprio código e framework de agente num contentor. O seu código é responsável pelo ciclo de raciocínio e pela orquestração; o Foundry executa o contentor e fornece o ponto final, a identidade, a escalabilidade e a observabilidade. É diferente de um agente de prompt, em que o Foundry também é responsável pela orquestração.

- **Utilize-o quando** precisar da sua própria framework, estado, middleware ou orquestração de vários agentes com alojamento gerido pelo Foundry.
- **Compromisso**: continua a manter a lógica e as dependências do agente, apesar de o Foundry gerir o alojamento.

### 3. Fluxos de trabalho de agentes

Vários agentes (e ferramentas) são compostos num grafo com fluxo de controlo explícito — passos sequenciais, ramificações, nós de aprovação humana e pontos de controlo persistentes que podem ser pausados e retomados. Esta é a capacidade **Workflows** do Microsoft Agent Framework aplicada à escala de implementação.

- **Utilize-os quando** uma única tarefa abranger vários agentes especializados ou exigir uma etapa de aprovação a meio.
- **Compromisso**: há mais componentes em movimento; é necessária observabilidade ao nível da orquestração.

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

## O ciclo de vida do agente no Microsoft Foundry

Implementar um agente não é uma ação única de `push`. É um ciclo, muito semelhante ao ciclo de lançamento de software, porque é exatamente isso que é.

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

A ideia principal, retomada da [Lição 10](../10-ai-agents-production/README.md): **a avaliação offline é um critério de aprovação, não um pormenor a considerar mais tarde.** Uma nova versão do agente não é lançada se não cumprir os limites definidos para a avaliação. Em seguida, a observabilidade online devolve as falhas do mundo real ao seu conjunto de testes offline. Esse é o ciclo completo.

## Estratégias de escalabilidade

Escalar um agente é diferente de escalar uma API Web sem estado, porque cada pedido pode desencadear várias chamadas dispendiosas a modelos e ferramentas. Quatro técnicas dão resposta à maior parte das necessidades.

**Processamento de pedidos sem estado.** Não mantenha estado por utilizador na memória do processo. Persista as threads de conversação no armazenamento de threads do Foundry ou num serviço de memória, para que qualquer instância possa processar qualquer pedido. É isto que permite escalar horizontalmente — adicionar instâncias sem sessões persistentes.

**Encaminhamento de modelos.** Nem todos os pedidos precisam do seu modelo mais avançado (e mais dispendioso). Encaminhe pedidos simples — classificação de intenções, respostas factuais curtas — para um modelo pequeno e rápido, e reserve o modelo grande para raciocínio genuíno. O **Model Router** do Foundry pode fazê-lo por si; em alternativa, pode implementar o seu próprio classificador leve. Irá criar a versão DIY no laboratório.

**Colocação de respostas em cache.** Muitas consultas de apoio são quase duplicados («como posso repor a minha palavra-passe?»). Coloque em cache as respostas às perguntas mais comuns e forneça-as sem recorrer ao modelo. Mesmo uma taxa de acertos modesta na cache reduz significativamente os custos e a latência.

**Simultaneidade e controlo de fluxo.** Os fornecedores de modelos têm limites de taxa. Limite a simultaneidade, utilize novas tentativas com recuo exponencial e falhe de forma controlada (uma resposta em fila do tipo «estamos a tratar disso» é preferível a um erro 500).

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

## Observabilidade em produção

Não é possível operar aquilo que não se consegue ver. Como abordado na Lição 10, o Microsoft Agent Framework emite nativamente rastreios de **OpenTelemetry** — cada chamada a um modelo, invocação de uma ferramenta e etapa de orquestração transforma-se num span. Em produção, exporta esses spans para o Microsoft Foundry (ou qualquer backend compatível com OTel) para poder:

- Rastrear uma reclamação de um cliente de ponta a ponta, através de todas as chamadas a modelos e ferramentas.
- Acompanhar ao longo do tempo a latência p50/p95 e o custo por pedido.
- Gerar alertas sobre picos na taxa de erros e anomalias de custos antes de os seus utilizadores (ou a sua equipa financeira) darem por elas.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Atributos como `customer.tier` e `routed.model` são o que transforma uma parede de rastreios em perguntas que podem ser respondidas («os clientes empresariais estão a ser encaminhados para o modelo pequeno com demasiada frequência?»).

## Otimização de custos

Em agentes de produção, os custos são sobretudo determinados pelos tokens. Existem três alavancas, por ordem de impacto:

1. **Escolha o modelo adequado.** Um modelo pequeno que passe os critérios de avaliação é quase sempre mais barato do que um modelo grande que também os passe. Utilize a avaliação para *comprovar* que o modelo pequeno é suficientemente bom, em vez de optar por defeito pelo maior modelo por precaução.
2. **Encaminhe em função da complexidade.** Como referido acima — pague preços de modelo grande apenas pelos pedidos que precisem do raciocínio de um modelo grande.
3. **Coloque agressivamente em cache.** A chamada de modelo mais barata é aquela que nunca faz.

Os critérios de avaliação e o controlo de custos são a mesma disciplina vista de dois ângulos: a avaliação indica-lhe o *limiar mínimo de qualidade*; o encaminhamento e a colocação em cache mantêm os custos tão próximos quanto possível do *custo* desse limiar.

## Considerações empresariais sobre a implementação

**Governação.** Os Hosted Agents herdam o RBAC, a segurança de conteúdo e o registo de auditoria do Foundry. Atribua a cada agente uma identidade gerida com o mínimo de privilégios necessários — acesso só de leitura à base de conhecimento, acesso de âmbito limitado à API de gestão de pedidos de suporte e nada mais.

**Supervisão humana.** Algumas ações são demasiado importantes para serem automatizadas sem restrições — emitir um reembolso, eliminar uma conta, encaminhar um caso para uma equipa jurídica. O Microsoft Agent Framework suporta ferramentas que **exigem aprovação**: o agente propõe a ação, a execução é pausada, uma pessoa aprova ou rejeita e o fluxo de trabalho é retomado. Viu o mecanismo básico na [Lição 6](../06-building-trustworthy-agents/README.md); aqui vai implementá-lo.

**MCP em produção.** O [MCP](../11-agentic-protocols/README.md) permite ao agente consumir ferramentas externas através de uma interface padrão. Em produção, trate cada servidor MCP como um limite não fidedigno: fixe a versão do servidor, execute-o com uma identidade de âmbito limitado, valide os respetivos resultados e nunca lhe exponha segredos. Um servidor MCP é uma dependência, e as dependências têm de ser atualizadas com correções, auditadas e sujeitas a limites de taxa.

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

Estes três diagramas — desenvolvimento, implementação, tempo de execução — representam o mesmo agente em três fases da sua vida. O laboratório que se segue irá guiá-lo na sua criação.

## Laboratório prático: um agente de apoio ao cliente pronto para produção

Abra [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) e percorra-o do princípio ao fim. Irá montar um **agente de apoio ao cliente da Contoso** com todas as preocupações de produção devidamente integradas:

1. **Chamada de ferramentas** — consultar o estado das encomendas e abrir pedidos de suporte.
2. **RAG** — responder a perguntas sobre políticas a partir de uma base de conhecimento (Azure AI Search, com uma alternativa em memória para que o notebook seja executado sem um recurso Search).
3. **Memória** — recordar o cliente ao longo dos turnos da conversa.
4. **Encaminhamento de modelos** — um classificador de complexidade encaminha cada pedido para um modelo pequeno ou grande.
5. **Colocação de respostas em cache** — as perguntas repetidas são respondidas a partir da cache.
6. **Aprovação humana** — os reembolsos acima de um determinado limite são pausados até à aprovação de uma pessoa.
7. **Pipeline de avaliação** — um pequeno conjunto de testes offline avalia o agente e funciona como critério de aprovação para o lançamento.
8. **Observabilidade** — rastreio OpenTelemetry em torno de cada pedido.

### Passo a passo

O notebook está organizado de modo que cada preocupação de produção seja abordada numa secção autónoma e executável. O elemento central é o processador de pedidos que combina encaminhamento e colocação em cache:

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

O critério de avaliação que protege um lançamento tem este aspeto:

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

Leia cada linha — o notebook mantém os mecanismos básicos deliberadamente simples, para que nada fique oculto por detrás de uma chamada de framework.

## Validar um agente implementado com testes de verificação

O critério de avaliação acima é executado *offline* com o seu objeto de agente. Depois de o agente ser implementado como Hosted Agent, precisa de mais uma verificação, ainda mais simples e barata: **o ponto final implementado está realmente a responder?**

Implementar "com sucesso" apenas prova que o plano de controlo aceitou a definição — não prova que o agente responde. Uma dependência em falta, um encaminhamento de modelo incorreto ou uma ligação expirada podem deixar uma implementação a verde que não devolve nada. Um **teste de fumo** deteta isso em segundos, em cada implementação, sem o custo de uma avaliação completa.

Este repositório inclui um pipeline de teste de fumo pronto a usar, criado com a [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Catálogo** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) contém instruções e asserções para o agente de suporte da Contoso (respostas a perguntas sobre políticas fundamentadas, consulta de encomendas, manutenção do tópico e continuidade da conversa em vários turnos). Os catálogos dos agentes de outras lições estão junto a este — consulte [`tests/README.md`](../tests/README.md).
- **Fluxo de trabalho** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) inicia sessão com Azure OIDC e envia cada instrução por POST para o ponto final Responses do agente, fazendo falhar a tarefa se alguma asserção não for satisfeita.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Execute-o no separador **Actions** depois de implementar o seu agente, fornecendo o ponto final do projeto Foundry e o nome do agente. A identidade federada chama o ponto final sem modificar o agente: atribua-lhe a função **Foundry Agent Consumer** no agente ou no projeto, para testar vários agentes. Pense nas camadas como uma pirâmide: os testes de fumo (está acessível e responde?) são executados em cada implementação, a avaliação offline (tem qualidade suficiente para ser lançada?) é executada antes da promoção e a avaliação online (como se está a comportar em condições reais?) é executada continuamente.

## Verificação de conhecimentos

Teste os seus conhecimentos antes de passar ao trabalho.

**1. Aproximadamente, que parte de um agente de produção corresponde ao «modelo» e o que constitui o restante?**

<details>
<summary>Resposta</summary>

O modelo é uma parte minoritária do sistema — muitas vezes, estima-se que corresponda a cerca de 20%. O restante é a estrutura operacional: alojamento e controlo de versões, identidade e RBAC, estado externalizado, tratamento de falhas, acompanhamento de custos, avaliação e controlos com intervenção humana. A passagem para produção consiste, na sua maioria, em criar tudo *à volta* do ciclo de raciocínio.
</details>

**2. Em que situação escolheria um agente alojado em vez de um agente alojado no cliente?**

<details>
<summary>Resposta</summary>

Escolha um agente alojado quando quiser manter a sua própria estrutura de trabalho e ciclo de raciocínio, enquanto o Foundry gere o alojamento do contentor, o ponto final, o dimensionamento, a identidade e a observabilidade. Continua a ser responsável pelo seu código e pelas dependências. Escolha um agente alojado no cliente quando esse código tiver de permanecer no processo da sua própria aplicação; escolha um agente de instruções quando também quiser que o Foundry seja responsável pela orquestração.
</details>

**3. Porque é que um agente escalável tem de ser sem estado na memória do seu próprio processo?**

<details>
<summary>Resposta</summary>

Para que qualquer instância possa tratar qualquer pedido, o que permite o dimensionamento horizontal sem sessões persistentes. O estado da conversa de cada utilizador é externalizado para um serviço de armazenamento de threads ou de memória. Se o estado residisse na memória do processo, perdê-lo-ia ao reiniciar e não poderia distribuir a carga livremente.
</details>

**4. Que problema resolve o encaminhamento de modelos e qual é a sua relação com a avaliação?**

<details>
<summary>Resposta</summary>

O encaminhamento envia os pedidos simples para um modelo pequeno, económico e rápido, reservando o modelo grande para raciocínio genuíno, o que permite controlar a latência e o custo. Está relacionado com a avaliação porque é esta que *comprova* que o modelo pequeno é suficientemente bom para uma categoria de pedidos — encaminhar sem avaliar é fazer uma suposição.
</details>

**5. O que é uma «barreira de avaliação» e em que ponto do ciclo de vida se situa?**

<details>
<summary>Resposta</summary>

Uma barreira de avaliação executa um conjunto de testes offline numa nova versão do agente e bloqueia a implementação, a menos que a taxa de aprovação ultrapasse um limiar. Situa-se entre «versão» e «implementação» no ciclo de vida, tornando a qualidade um requisito para o lançamento, em vez de algo que se verifica depois de disponibilizar o agente.
</details>

**6. Porque deve um servidor MCP ser tratado como um limite não fiável em produção?**

<details>
<summary>Resposta</summary>

Porque é uma dependência externa a que o agente recorre. Deve fixar a respetiva versão, executá-lo com uma identidade de âmbito limitado, validar os resultados, limitar a taxa de pedidos e nunca lhe expor segredos — a mesma disciplina que aplica a qualquer dependência de terceiros. Os resultados alimentam o raciocínio do agente, pelo que confiar neles sem validação representa um risco de segurança.
</details>

**7. Que alteração costuma ter o maior impacto no custo de um agente em produção, e porquê?**

<details>
<summary>Resposta</summary>

Dimensionar corretamente o modelo — utilizar o modelo mais pequeno que continua a passar a barreira de avaliação. O custo é dominado pelos tokens, e um modelo mais pequeno que cumpra o patamar de qualidade é quase sempre mais económico do que um modelo maior. A colocação em cache e o encaminhamento reduzem ainda mais os custos, mas escolher o modelo base adequado tem o maior impacto inicial.
</details>

**8. Que papel desempenham atributos de spans como `customer.tier` e `routed.model` na observabilidade?**

<details>
<summary>Resposta</summary>

Transformam os rastos em bruto em perguntas de negócio a que é possível responder. Sem atributos, tem uma parede de spans; com eles, pode perguntar «os clientes empresariais estão a ser encaminhados demasiadas vezes para o modelo pequeno?» ou «que modelo trata os nossos pedidos mais lentos?». Os atributos permitem segmentar a telemetria pelas dimensões relevantes para a sua operação.
</details>

## Trabalho

Pegue no agente de suporte ao cliente do laboratório e prepare-o para um cenário específico: **um agente de suporte à faturação de subscrições para uma empresa SaaS.**

A sua submissão deve:

1. **Substituir as ferramentas** por ferramentas relevantes para a faturação: `get_subscription_status`, `get_invoice` e `issue_credit` (os créditos acima de 50 $ requerem aprovação humana).
2. **Adicionar três documentos RAG** sobre a política de reembolsos, o ciclo de faturação e a política de cancelamento da empresa.
3. **Alargar o conjunto de avaliação** a pelo menos oito casos, incluindo pelo menos dois que *devam* acionar o processo de aprovação humana, e confirmar que a barreira de avaliação aprova ou reprova corretamente.
4. **Adicionar um relatório de custos**: depois de executar dez consultas variadas através do agente, indicar quantas foram encaminhadas para o modelo pequeno, quantas para o modelo grande e quantas foram servidas a partir da cache.

Escreva um parágrafo curto (numa célula Markdown) a explicar qual a regra de encaminhamento de modelos que escolheu e como a validaria com tráfego real. Não existe uma única resposta correta — a avaliação incide sobre a coerência com que os aspetos de produção estão articulados.

## Resumo

Nesta lição, passou um agente de protótipo a produção com o Microsoft Foundry:

- A passagem para produção consiste, na sua maioria, na **estrutura operacional** à volta do modelo — alojamento, identidade, estado, tratamento de falhas, custos, qualidade e confiança.
- Aprendeu os três **padrões de implementação** — alojado no cliente, Hosted Agents e Agent Workflows — e em que situações cada um é adequado.
- Percorreu o **ciclo de vida do agente**, no qual a **avaliação offline funciona como barreira de lançamento** e a observabilidade online devolve as falhas ao conjunto de testes.
- Aplicou **estratégias de dimensionamento** — conceção sem estado, encaminhamento de modelos, colocação em cache e simultaneidade limitada — e relacionou-as com a **otimização de custos**.
- Implementou **controlos empresariais**: RBAC, aprovação com intervenção humana e integração segura em produção do MCP.
- Criou um **agente de suporte ao cliente pronto para produção** que articula todos estes aspetos em código executável.

A próxima lição segue o percurso inverso: em vez de escalar os agentes para a nuvem, vai trazê-los *para baixo*, para uma única máquina de desenvolvimento, e executá-los inteiramente em local.

## Recursos adicionais

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Documentação do Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Descrição geral do Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router no Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">GitHub Action AI Smoke Test</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Protocolo de Contexto de Modelo (MCP)</a>

## Lição anterior

[Criar agentes de utilização do computador (CUA)](../15-browser-use/README.md)

## Próxima lição

[Criar agentes de IA locais](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->