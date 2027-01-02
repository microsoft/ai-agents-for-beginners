# Implementar agentes escaláveis com o Microsoft Foundry

![Implementar agentes escaláveis](../../../translated_images/pt-PT/lesson-16-thumbnail.d78cace536bc5d50.webp)

Até este ponto do curso, criou agentes que são executados no seu computador portátil, dentro de um notebook, orientados por `az login` e um conjunto de variáveis de ambiente. Esta é exatamente a forma certa de aprender. Não é a forma certa de executar um agente de que milhares de clientes dependem às 3 da manhã.

Esta lição aborda a diferença entre «funciona na minha máquina» e «funciona de forma fiável e económica em produção». Vamos eliminar essa diferença com o **Microsoft Foundry** e o **Microsoft Foundry Agent Service**, e fazê-lo criando um verdadeiro agente de suporte ao cliente com ferramentas, recuperação de informação, memória, avaliação e monitorização.

## Introdução

Nesta lição, irá abordar:

- A diferença entre um agente de **protótipo** e um agente **implementado**, e a razão pela qual a transição diz sobretudo respeito a tudo o que está *à volta* do modelo.
- **Padrões de implementação** para agentes: alojados no cliente, alojados no serviço (agentes alojados), e orquestrados por fluxos de trabalho.
- O **ciclo de vida do agente** no Microsoft Foundry — criar, controlar versões, implementar, avaliar, observar e retirar.
- **Estratégias de escalabilidade**: encaminhamento de modelos, colocação em cache, simultaneidade e conceção sem estado.
- **Observabilidade** com OpenTelemetry e rastreio do Foundry.
- **Otimização de custos** através da seleção de modelos, do encaminhamento e de critérios de avaliação.
- **Considerações empresariais**: governação, aprovação humana e execução segura de servidores MCP em produção.

## Objetivos de aprendizagem

Após concluir esta lição, saberá como:

- Escolher o padrão de implementação adequado para uma determinada carga de trabalho de agente.
- Implementar um agente no Microsoft Foundry Agent Service para que tenha controlo de versões, governação e observabilidade.
- Instrumentar um agente para o rastreio e configurar um pipeline de avaliação que é executado antes de cada lançamento.
- Aplicar encaminhamento de modelos e colocação em cache para controlar a latência e os custos à escala.
- Adicionar uma etapa de aprovação humana para ações de alto risco e integrar um servidor MCP de forma segura em produção.

## Pré-requisitos

Esta lição pressupõe que concluiu as lições anteriores e que está familiarizado com:

- Criar agentes com o [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lição 14).
- [Utilização de ferramentas](../04-tool-use/README.md) (Lição 4) e [RAG agêntico](../05-agentic-rag/README.md) (Lição 5).
- [Memória de agentes](../13-agent-memory/README.md) (Lição 13) e [Protocolos agênticos / MCP](../11-agentic-protocols/README.md) (Lição 11).
- [Observabilidade e avaliação](../10-ai-agents-production/README.md) (Lição 10) — esta lição baseia-se diretamente nessa matéria.

Também irá precisar de:

- Uma **subscrição do Azure** e um **projeto do Microsoft Foundry** com pelo menos um modelo de chat implementado.
- A **CLI do Azure** com sessão iniciada no diretório do projeto e com a função **Foundry User** no projeto. Siga as [instruções de configuração do curso e as verificações de início de sessão](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ e os pacotes no repositório [`requirements.txt`](../../../requirements.txt).

Uma implementação e os dados de políticas em memória são suficientes para todo o notebook. Para experimentar dois níveis de encaminhamento, defina `AZURE_AI_SMALL_MODEL` e `AZURE_AI_LARGE_MODEL` com nomes de implementação reais no mesmo projeto, por exemplo `gpt-6-luna` para o nível pequeno e `gpt-5-mini` para o nível grande. Consulte o [calendário de descontinuação de modelos do Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) antes de escolher. Para utilizar opcionalmente o Azure AI Search, forneça ambos `AZURE_SEARCH_SERVICE_ENDPOINT` e uma chave de consulta só de leitura em `AZURE_SEARCH_API_KEY`. O índice existente (`contoso-policies`, ou `AZURE_SEARCH_INDEX_NAME`) tem de conter texto de políticas pesquisável e devolvê-lo num `content` campo recuperável. O notebook consulta o índice, mas não o cria nem preenche.

## Do protótipo à produção: o que muda realmente

Um agente de protótipo e um agente de produção partilham o mesmo ciclo central — raciocinar, chamar ferramentas, responder. O que muda é tudo o que envolve esse ciclo. Talvez o modelo represente 20% de um agente de produção; os outros 80% são a estrutura operacional.

| Aspeto | Protótipo | Produção |
| --- | --- | --- |
| **Alojamento** | É executado no seu notebook | É executado como serviço alojado, com controlo de versões e implementação gradual |
| **Identidade** | O seu `az login` token | Identidade gerida com RBAC delimitado |
| **Estado** | Em memória, perdido ao reiniciar | Externalizado (armazenamento de threads, serviço de memória) |
| **Falhas** | Vê o rastreio da pilha | Repetições, alternativas, fila de mensagens não entregues, alertas |
| **Custo** | «São apenas alguns cêntimos» | Acompanhado por pedido, encaminhado, colocado em cache, sujeito a orçamento |
| **Qualidade** | Inspeciona o resultado visualmente | Avaliado automaticamente antes de cada lançamento |
| **Confiança** | Aprova todas as ações | Política + intervenção humana para ações de risco |

Tenha esta tabela presente. Cada secção abaixo corresponde a uma destas linhas.

## Padrões de implementação de agentes

Há três padrões que irá utilizar, muitas vezes em combinação.

Antes de escolher um ambiente de execução de produção, compare [os tipos de agentes da Microsoft num relance na Lição 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Escolha um agente de prompt do Foundry quando o modelo, as instruções e as ferramentas forem suficientes, ou um agente alojado quando precisar da sua própria framework, estado, middleware ou orquestração multiagente. Um agente de prompt com o ambiente de execução do Microsoft Copilot (pré-visualização) adiciona gestão de ficheiros, ferramentas e tarefas com competências em várias etapas, mas a Microsoft não recomenda esta pré-visualização para cargas de trabalho de produção. O ambiente de execução é uma opção para um agente de prompt, não um tipo de agente separado.

### 1. Agentes alojados no cliente

O objeto do agente reside dentro do processo da *sua* aplicação. O seu código chama diretamente o fornecedor do modelo; o ciclo de raciocínio é executado no seu serviço. Foi assim que funcionaram todas as lições anteriores.

- **Utilize-o quando** precisar de controlo total sobre o ciclo, de middleware personalizado ou de integrar o agente num back-end existente.
- **Compromisso**: fica responsável pela escalabilidade, pelo estado e pela resiliência.

### 2. Agentes alojados (Foundry Agent Service)

Empacote o seu próprio código e framework de agente num contentor. O seu código controla o ciclo de raciocínio e a orquestração; o Foundry executa o contentor e fornece o ponto final, a identidade, a escalabilidade e a observabilidade. Isto difere de um agente de prompt, em que o Foundry também controla a orquestração.

- **Utilize-o quando** precisar da sua própria framework, estado, middleware ou orquestração multiagente com alojamento gerido pelo Foundry.
- **Compromisso**: continua a manter a lógica e as dependências do agente, embora o Foundry faça a gestão do alojamento.

### 3. Fluxos de trabalho de agentes

Vários agentes (e ferramentas) são compostos num grafo com fluxo de controlo explícito — etapas sequenciais, ramificações, nós de aprovação humana e pontos de controlo duradouros que podem ser interrompidos e retomados. Esta é a capacidade de **Fluxos de trabalho** do Microsoft Agent Framework, aplicada à escala da implementação.

- **Utilize-o quando** uma única tarefa envolver vários agentes especializados ou exigir uma etapa de aprovação a meio.
- **Compromisso**: mais elementos móveis; requer observabilidade ao nível da orquestração.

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

Implementar um agente não é algo que se faça apenas uma vez `push`. É um ciclo, muito semelhante a um ciclo de lançamento de software, porque é exatamente isso que é.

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

A ideia principal, retomada da [Lição 10](../10-ai-agents-production/README.md): **a avaliação offline é um critério de aprovação, não algo a tratar depois.** Uma nova versão do agente não é lançada a menos que cumpra os limiares de avaliação. A observabilidade online alimenta então o conjunto de testes offline com falhas do mundo real. É esse o ciclo completo.

## Estratégias de escalabilidade

A escalabilidade de um agente é diferente da de uma API Web sem estado, porque cada pedido pode desencadear várias chamadas dispendiosas a modelos e ferramentas. Quatro técnicas dão resposta à maior parte das necessidades.

**Processamento de pedidos sem estado.** Não mantenha estado por utilizador na memória do processo. Persista as threads de conversação no armazenamento de threads do Foundry ou num serviço de memória, para que qualquer instância possa processar qualquer pedido. É isto que permite escalar horizontalmente — adicionar instâncias sem sessões persistentes.

**Encaminhamento de modelos.** Nem todos os pedidos precisam do seu modelo mais avançado (e mais dispendioso) . Encaminhe pedidos simples — classificação de intenções, respostas factuais curtas — para um modelo pequeno e rápido, e reserve o modelo grande para raciocínios complexos. O **Model Router** do Foundry pode fazê-lo por si, ou pode implementar o seu próprio classificador simples. Irá criar a versão personalizada no laboratório.

**Colocação de respostas em cache.** Muitas consultas de suporte são quase duplicadas («como posso repor a minha palavra-passe?»). Coloque em cache as respostas a perguntas frequentes e forneça-as sem sequer chamar o modelo. Mesmo uma taxa de acertos modesta na cache reduz significativamente os custos e a latência.

**Simultaneidade e controlo de sobrecarga.** Os fornecedores de modelos têm limites de taxa. Limite a simultaneidade, utilize novas tentativas com recuo exponencial e falhe de forma controlada (uma resposta em fila a dizer «estamos a tratar do assunto» é melhor do que um erro 500).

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

Não é possível operar aquilo que não se consegue ver. Conforme abordado na Lição 10, o Microsoft Agent Framework emite **OpenTelemetry** de forma nativa — cada chamada a um modelo, invocação de ferramenta e etapa de orquestração torna-se um intervalo. Em produção, exporte esses intervalos para o Microsoft Foundry (ou qualquer back-end compatível com OTel) para poder:

- Rastrear uma reclamação de um cliente de ponta a ponta, através de todas as chamadas a modelos e ferramentas.
- Acompanhar a latência p50/p95 e o custo por pedido ao longo do tempo.
- Receber alertas sobre picos na taxa de erros e anomalias de custos antes de os seus utilizadores (ou a sua equipa financeira) darem por isso.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-6-luna")
    # agent execution is traced automatically inside this span
```

Atributos como `customer.tier` e `routed.model` transformam um conjunto de rastreios numa parede de dados em perguntas que podem ser respondidas («os clientes empresariais estão a ser encaminhados para o modelo pequeno com demasiada frequência?»).

## Otimização de custos

Em agentes de produção, os custos são dominados pelos tokens. Três alavancas, por ordem de impacto:

1. **Escolha um modelo com a dimensão adequada.** Um modelo pequeno que passe os seus critérios de avaliação é quase sempre mais barato do que um modelo grande que também os passe. Utilize a avaliação para *provar* que o modelo pequeno é suficientemente bom, em vez de optar por predefinição pelo maior modelo por precaução.
2. **Encaminhe de acordo com a complexidade.** Como referido acima — pague preços de modelo grande apenas pelos pedidos que exigem raciocínio de modelo grande.
3. **Utilize a cache de forma intensiva.** A chamada ao modelo mais barata é aquela que nunca faz.

Os critérios de avaliação e o controlo de custos são a mesma disciplina vista de dois ângulos: a avaliação indica-lhe o *patamar mínimo de qualidade*, e o encaminhamento e a colocação em cache mantêm-no tão próximo quanto possível do *custo* desse patamar.

## Considerações sobre a implementação empresarial

**Governação.** Os agentes alojados herdam o RBAC, a segurança de conteúdo e o registo de auditoria do Foundry. Atribua a cada agente uma identidade gerida com o menor nível de privilégio de que necessita — acesso só de leitura à base de conhecimento, acesso delimitado à API de gestão de pedidos de suporte, e nada mais.

**Intervenção humana.** Algumas ações têm consequências demasiado importantes para serem totalmente automatizadas — emitir um reembolso, eliminar uma conta, encaminhar um caso para uma equipa jurídica. O Microsoft Agent Framework suporta ferramentas que **exigem aprovação** : o agente propõe a ação, a execução é interrompida, uma pessoa aprova ou rejeita e o fluxo de trabalho é retomado. Viu o mecanismo básico na [Lição 6](../06-building-trustworthy-agents/README.md); aqui, irá implementá-lo.

**MCP em produção.** [O MCP](../11-agentic-protocols/README.md) permite que o agente utilize ferramentas externas através de uma interface padrão. Em produção, trate cada servidor MCP como um limite não fiável: fixe a versão do servidor, execute-o com uma identidade delimitada, valide os resultados e nunca lhe exponha segredos. Um servidor MCP é uma dependência, e as dependências têm de ser atualizadas, auditadas e sujeitas a limites de taxa.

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

Estes três diagramas — desenvolvimento, implementação e tempo de execução — representam o mesmo agente em três fases da sua vida. O laboratório que se segue orienta-o na sua criação.

## Laboratório prático: um agente de suporte ao cliente pronto para produção

Abra [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) e trabalhe nele do princípio ao fim. Irá montar um **agente de suporte ao cliente da Contoso** com todos os aspetos de produção integrados:

1. **Chamada de ferramentas** — consultar o estado das encomendas e abrir pedidos de suporte.
2. **RAG** — responder a perguntas sobre políticas com base numa base de conhecimento (Azure AI Search, com uma alternativa em memória para que o notebook seja executado sem um recurso do Search).
3. **Memória** — lembrar-se do cliente ao longo das interações da conversa.
4. **Encaminhamento de modelos** — um classificador de complexidade encaminha cada pedido para um modelo pequeno ou grande.
5. **Colocação de respostas em cache** — as perguntas repetidas são respondidas a partir da cache.
6. **Aprovação humana** — cada reembolso é suspenso até ser tomada uma decisão, e os reembolsos acima de um determinado limiar têm de ser aprovados por uma pessoa.
7. **Pipeline de avaliação** — um pequeno conjunto de testes offline avalia o agente e funciona como critério de aprovação para o lançamento.
8. **Observabilidade** — rastreio OpenTelemetry em torno de cada pedido.

### Passo a passo

O notebook está organizado de forma a que cada aspeto de produção seja uma secção autónoma e executável. O núcleo é o processador de pedidos que combina encaminhamento e colocação em cache:

```python
async def handle_support_request(query: str, customer_id: str) -> str:
    # 1. Serve from cache when we can.
    cached = response_cache.get(normalize(query))
    if cached:
        return cached

    # 2. Route by complexity to control cost.
    model = "gpt-6-luna" if is_simple(query) else "gpt-5-mini"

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

Leia todas as linhas — o notebook mantém os mecanismos básicos deliberadamente simples, para que nada fique oculto por detrás de uma chamada à framework.

## Validar um agente implementado com testes smoke

A avaliação acima executa-se *offline* contra o objeto do agente. Depois de o agente ser implementado como Hosted Agent, precisa de mais uma verificação, ainda mais barata: **o endpoint implementado está realmente a responder?**

Uma implementação «bem-sucedida» só prova que o plano de controlo aceitou a definição — não prova que o agente responde. Uma dependência em falta, um encaminhamento incorreto para o modelo ou uma ligação expirada podem deixar uma implementação assinalada a verde que não devolve nada. Um **teste smoke** deteta isso em segundos, em cada implementação, sem o custo de uma avaliação completa.

Este repositório inclui um pipeline de testes smoke pronto a utilizar, criado com a [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Catálogo** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) contém prompts e asserções para o agente de suporte da Contoso (respostas a políticas fundamentadas, consulta de encomendas, manutenção do tópico e continuidade de conversas com várias interações). Os catálogos dos agentes de outras lições encontram-se junto deste — consulte [`tests/README.md`](../tests/README.md).
- **Fluxo de trabalho** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) autentica-se com Azure OIDC e envia cada prompt por POST para o endpoint Responses do agente, fazendo falhar a tarefa se alguma asserção não for satisfeita.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Execute-o no separador **Ações** assim que o agente estiver implementado, fornecendo o endpoint do projeto Foundry e o nome do agente. A identidade federada chama o endpoint sem modificar o agente: atribua-lhe **Foundry Agent Consumer** no agente ou no projeto, para testar vários agentes. Pense nas camadas como uma pirâmide: os testes smoke verificam (está acessível e a responder?) executam-se em cada implementação; a avaliação offline verifica se (é suficientemente bom para lançar?) executa-se antes da promoção; e a avaliação online verifica (como está a funcionar em produção?) executa-se continuamente.

## Verificação de conhecimentos

Teste os seus conhecimentos antes de avançar para o trabalho.

**1. Aproximadamente que parte de um agente de produção corresponde ao «modelo» e o que constitui o resto?**

<details>
<summary>Resposta</summary>

O modelo é uma parte minoritária do sistema — estima-se frequentemente que corresponda a cerca de 20%. O resto é a estrutura operacional: alojamento e controlo de versões, identidade e RBAC, estado externalizado, tratamento de falhas, acompanhamento de custos, avaliação e controlos com intervenção humana. Passar à produção consiste sobretudo em criar tudo o que está *à volta* do ciclo de raciocínio.
</details>

**2. Em que situações escolheria um Hosted Agent em vez de um agente alojado no cliente?**

<details>
<summary>Resposta</summary>

Escolha um agente alojado quando quiser manter a sua própria framework e ciclo de raciocínio, deixando a Foundry gerir o alojamento do contentor, o endpoint, o dimensionamento, a identidade e a observabilidade. Continua a ser responsável pelo seu código e pelas dependências. Escolha um agente alojado no cliente quando esse código tiver de permanecer no processo da sua própria aplicação; escolha um agente de prompt quando também quiser que a Foundry se encarregue da orquestração.
</details>

**3. Porque tem de ser apátrida na memória do próprio processo um agente que possa ser dimensionado?**

<details>
<summary>Resposta</summary>

Para que qualquer instância possa tratar qualquer pedido, o que permite o dimensionamento horizontal sem sessões persistentes. O estado das conversas por utilizador é externalizado para um arquivo de threads ou um serviço de memória. Se o estado estivesse na memória do processo, perdê-lo-ia ao reiniciar e não poderia distribuir a carga livremente.
</details>

**4. Que problema resolve o encaminhamento para modelos e como se relaciona com a avaliação?**

<details>
<summary>Resposta</summary>

O encaminhamento envia pedidos simples para um modelo pequeno, barato e rápido, reservando o modelo grande para raciocínios genuínos, o que permite controlar a latência e os custos. Relaciona-se com a avaliação porque é a avaliação que *comprova* que o modelo pequeno é suficientemente bom para uma classe de pedidos — encaminhar sem avaliar é fazer uma suposição.
</details>

**5. O que é uma «barreira de avaliação» e em que ponto do ciclo de vida se encontra?**

<details>
<summary>Resposta</summary>

Uma barreira de avaliação executa um conjunto de testes offline numa nova versão do agente e impede a implementação, a menos que a taxa de aprovação ultrapasse um determinado limiar. Situa-se entre «versão» e «implementação» no ciclo de vida, tornando a qualidade uma condição prévia à disponibilização, em vez de algo que se verifica depois do lançamento.
</details>

**6. Porque deve um servidor MCP ser tratado como um limite não fiável em produção?**

<details>
<summary>Resposta</summary>

Porque é uma dependência externa chamada pelo agente. Deve fixar a respetiva versão, executá-lo com uma identidade de âmbito limitado, validar os resultados, limitar a taxa de pedidos e nunca lhe expor segredos — a mesma disciplina que aplica a qualquer dependência de terceiros. Os resultados alimentam o raciocínio do agente, pelo que confiar neles sem validação constitui um risco de segurança.
</details>

**7. Que alteração isolada costuma ter o maior impacto nos custos de um agente em produção e porquê?**

<details>
<summary>Resposta</summary>

Escolher um modelo com a dimensão adequada — utilizar o modelo mais pequeno que continue a passar a barreira de avaliação. Os custos são determinados sobretudo pelos tokens, e um modelo mais pequeno que satisfaça o nível de qualidade é quase sempre mais barato do que um modelo maior. A colocação em cache e o encaminhamento reduzem ainda mais os custos, mas a escolha do modelo base adequado tem o maior efeito inicial.
</details>

**8. Que papel desempenham atributos de spans, como `customer.tier` e `routed.model` na observabilidade?**

<details>
<summary>Resposta</summary>

Transformam rastos brutos em perguntas de negócio que podem ser respondidas. Sem atributos, só tem uma parede de spans; com eles, pode perguntar «os clientes empresariais estão a ser encaminhados para o modelo pequeno demasiadas vezes?» ou «que modelo trata os nossos pedidos mais lentos?». Os atributos permitem segmentar a telemetria pelas dimensões relevantes para a sua operação.
</details>

## Trabalho

Pegue no agente de suporte ao cliente do laboratório e torne-o mais robusto para um cenário específico: **um agente de suporte à faturação de subscrições para uma empresa SaaS.**

O seu trabalho deve:

1. **Substituir as ferramentas** por ferramentas relevantes para a faturação: `get_subscription_status`, `get_invoice`, e `issue_credit` (créditos acima de $50 exigem aprovação humana).
2. **Adicionar três documentos RAG** sobre a política de reembolsos, o ciclo de faturação e a política de cancelamento da empresa.
3. **Alargar o conjunto de avaliação** a pelo menos oito casos, incluindo pelo menos dois que *devem* acionar o processo de aprovação humana, e confirmar que a barreira de avaliação passa ou falha corretamente.
4. **Adicionar um relatório de custos**: após executar dez consultas variadas através do agente, imprimir quantas foram encaminhadas para o modelo pequeno, quantas para o modelo grande e quantas foram servidas a partir da cache.

Escrever um parágrafo curto (numa célula Markdown) a explicar que regra de encaminhamento para modelos escolheu e como a validaria com tráfego real. Não existe uma única resposta correta — a avaliação incidirá sobre a coerência com que as preocupações de produção estão interligadas.

## Resumo

Nesta lição, passou um agente do protótipo à produção com o Microsoft Foundry:

- A passagem para produção consiste sobretudo em criar a **estrutura operacional** à volta do modelo — alojamento, identidade, estado, tratamento de falhas, custos, qualidade e confiança.
- Aprendeu os três **padrões de implementação** — alojado no cliente, Hosted Agents e Agent Workflows — e quando cada um é adequado.
- Percorreu o **ciclo de vida do agente**, em que a avaliação **offline funciona como barreira de lançamento** e a observabilidade online devolve as falhas ao conjunto de testes.
- Aplicou **estratégias de dimensionamento** — conceção apátrida, encaminhamento para modelos, colocação em cache e concorrência limitada — e associou-as à **otimização de custos**.
- Integraram-se **controlos empresariais**: RBAC, aprovação com intervenção humana e integração MCP segura para produção.
- Criou um **agente de suporte ao cliente pronto para produção** que reúne todas estas preocupações num código executável.

A próxima lição segue o percurso oposto: em vez de dimensionar os agentes na cloud, vai trazê-los *de volta* a uma única máquina de desenvolvimento e executá-los inteiramente em local.

## Recursos adicionais

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Documentação do Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Descrição geral do Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router no Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Pronto para lançar?

Conheceu a estrutura operacional de um agente de produção: padrões de implementação, barreiras de avaliação, observabilidade, controlos de custos e salvaguardas empresariais. As lições 17 e 18 prosseguem o curso com agentes locais e segurança dos agentes. Para explorar um percurso de produção completo e autónomo que reúne estas práticas num só agente, consulte:

**[Criar agentes de IA do zero até à produção](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** foi concebido para ser acompanhado pela ordem apresentada, utilizando um único exemplo: um **agente de integração de programadores**. Acompanha esse agente ao longo de todo o ciclo de vida:

- **Conceber**, e depois **criar** com o Microsoft Agent Framework.
- **Avaliar** no Microsoft Foundry, aplicando a mesma ideia de barreira de lançamento que utilizou nesta lição.
- **Implementar** como agente alojado e prepará-lo para produção: governação, memória, um conjunto de ferramentas através de MCP e A2A.

O curso interliga as preocupações de produção abordadas aqui ao longo de todo o ciclo de vida de um agente.

## Lição anterior

[Criar agentes de utilização do computador (CUA)](../15-browser-use/README.md)

## Lição seguinte

[Criar agentes de IA locais](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->