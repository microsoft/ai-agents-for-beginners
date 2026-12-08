# Implantando agentes escaláveis com o Microsoft Foundry

![Implantando agentes escaláveis](../../../translated_images/pt-BR/lesson-16-thumbnail.d78cace536bc5d50.webp)

Até este ponto do curso, você criou agentes que são executados no seu laptop, dentro de um notebook, controlados por `az login` e algumas variáveis de ambiente. Essa é exatamente a maneira certa de aprender. Mas não é a maneira certa de executar um agente do qual milhares de clientes dependem às 3 da manhã.

Esta lição aborda a distância entre "funciona na minha máquina" e "funciona de forma confiável e acessível na produção". Vamos diminuir essa distância usando o **Microsoft Foundry** e o **Microsoft Foundry Agent Service**, e faremos isso criando um agente real de suporte ao cliente com ferramentas, recuperação, memória, avaliação e monitoramento.

## Introdução

Esta lição abordará:

- A diferença entre um **agente de protótipo** e um **agente implantado**, e por que a transição diz respeito, em grande parte, a tudo o que está *ao redor* do modelo.
- **Padrões de implantação** para agentes: hospedados no cliente, hospedados no serviço (Hosted Agents) e orquestrados por fluxos de trabalho.
- O **ciclo de vida do agente** no Microsoft Foundry — criar, versionar, implantar, avaliar, observar e retirar.
- **Estratégias de escalabilidade**: roteamento de modelos, cache, simultaneidade e design sem estado.
- **Observabilidade** com OpenTelemetry e rastreamento do Foundry.
- **Otimização de custos** por meio da seleção e do roteamento de modelos e de etapas de avaliação.
- **Considerações empresariais**: governança, aprovação humana e execução segura de servidores MCP na produção.

## Objetivos de aprendizagem

Ao concluir esta lição, você saberá como:

- Escolher o padrão de implantação certo para determinada carga de trabalho do agente.
- Implantar um agente no Microsoft Foundry Agent Service para que ele seja versionado, governado e observável.
- Instrumentar um agente para rastreamento e configurar um pipeline de avaliação executado antes de cada lançamento.
- Aplicar roteamento de modelos e cache para manter a latência e os custos sob controle em grande escala.
- Adicionar uma etapa de aprovação humana para ações de alto risco e integrar um servidor MCP de maneira segura para produção.

## Pré-requisitos

Esta lição pressupõe que você concluiu as lições anteriores e está familiarizado com:

- A criação de agentes com o [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lição 14).
- [Uso de ferramentas](../04-tool-use/README.md) (Lição 4) e [RAG agêntico](../05-agentic-rag/README.md) (Lição 5).
- [Memória de agentes](../13-agent-memory/README.md) (Lição 13) e [Protocolos agênticos / MCP](../11-agentic-protocols/README.md) (Lição 11).
- [Observabilidade e avaliação](../10-ai-agents-production/README.md) (Lição 10) — esta lição se baseia diretamente nela.

Você também precisará de:

- Uma **assinatura do Azure** e um **projeto do Microsoft Foundry** com pelo menos um modelo de chat implantado.
- A **Azure CLI** conectada ao diretório do projeto, com a função **Foundry User** no projeto. Siga as [instruções de configuração do curso e de verificação de entrada](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ e os pacotes no repositório [`requirements.txt`](../../../requirements.txt).

Uma implantação e os dados de política em memória são suficientes para todo o notebook. Para testar dois níveis de roteamento, defina `AZURE_AI_SMALL_MODEL` e `AZURE_AI_LARGE_MODEL` como nomes de implantação existentes no mesmo projeto. Para usar o Azure AI Search opcional, forneça `AZURE_SEARCH_SERVICE_ENDPOINT` e uma chave de consulta somente leitura em `AZURE_SEARCH_API_KEY`. O índice existente (`contoso-policies` ou `AZURE_SEARCH_INDEX_NAME`) deve conter texto de política pesquisável e retorná-lo em um campo recuperável `content`. O notebook consulta o índice; ele não o cria nem o preenche.

## Do protótipo à produção: o que realmente muda

Um agente de protótipo e um agente de produção compartilham o mesmo ciclo principal — raciocinar, chamar ferramentas, responder. O que muda é tudo o que envolve esse ciclo. Talvez o modelo corresponda a 20% de um agente de produção; os outros 80% são a estrutura operacional.

| Aspecto | Protótipo | Produção |
| --- | --- | --- |
| **Hospedagem** | Executado no seu notebook | Executado como serviço hospedado, com versão e implantação gradual |
| **Identidade** | Seu token `az login` | Identidade gerenciada com RBAC de escopo definido |
| **Estado** | Em memória, perdido ao reiniciar | Externalizado (armazenamento de threads, serviço de memória) |
| **Falha** | Você vê o rastreamento de pilha | Novas tentativas, alternativas, fila de mensagens não entregues, alertas |
| **Custo** | "Custa alguns centavos" | Acompanhado por solicitação, roteado, armazenado em cache e orçado |
| **Qualidade** | Você confere o resultado visualmente | Avaliado automaticamente antes de cada lançamento |
| **Confiança** | Você aprova cada ação | Política + participação humana para ações arriscadas |

Tenha esta tabela em mente. Cada seção abaixo corresponde a uma dessas linhas.

## Padrões de implantação de agentes

Há três padrões que você usará, muitas vezes em combinação.

Antes de escolher um ambiente de execução de produção, compare [os tipos de agentes da Microsoft de relance na Lição 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Escolha um agente de prompt do Foundry quando o modelo, as instruções e as ferramentas forem suficientes, ou um agente hospedado quando precisar de sua própria estrutura, estado, middleware ou orquestração multiagente. Um agente de prompt com o harness do Microsoft Copilot (versão prévia) adiciona gerenciamento de tarefas de várias etapas com arquivos, ferramentas e habilidades, mas a Microsoft não recomenda essa versão prévia para cargas de trabalho de produção. O harness é uma opção de ambiente de execução para um agente de prompt, não um tipo de agente separado.

### 1. Agentes hospedados no cliente

O objeto do agente fica dentro do processo da *sua* aplicação. Seu código chama diretamente o provedor do modelo; o ciclo de raciocínio é executado no seu serviço. Foi isso que todas as lições anteriores fizeram.

- **Use quando** precisar de controle total sobre o ciclo, middleware personalizado ou quiser incorporar o agente a um back-end existente.
- **Compensação**: você mesmo é responsável pela escalabilidade, pelo estado e pela resiliência.

### 2. Agentes hospedados (Foundry Agent Service)

Empacote seu próprio código e estrutura de agente em um contêiner. Seu código é responsável pelo ciclo de raciocínio e pela orquestração; o Foundry executa o contêiner e fornece o endpoint, a identidade, a escalabilidade e a observabilidade. Isso é diferente de um agente de prompt, em que o Foundry também é responsável pela orquestração.

- **Use quando** precisar de sua própria estrutura, estado, middleware ou orquestração multiagente com hospedagem gerenciada pelo Foundry.
- **Compensação**: você ainda mantém a lógica e as dependências do agente, embora o Foundry gerencie a hospedagem.

### 3. Fluxos de trabalho de agentes

Vários agentes (e ferramentas) são combinados em um grafo com fluxo de controle explícito — etapas sequenciais, ramificações, nós de aprovação humana e pontos de verificação persistentes que podem pausar e retomar a execução. Esse é o recurso **Workflows** do Microsoft Agent Framework aplicado em escala de implantação.

- **Use quando** uma única tarefa envolver vários agentes especializados ou exigir uma etapa de aprovação no meio do processo.
- **Compensação**: há mais componentes em movimento; é necessária observabilidade no nível da orquestração.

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

Implantar um agente não é uma `push` única. É um ciclo, muito parecido com o de lançamento de software, porque é exatamente isso que ele é.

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

A ideia principal, retomada da [Lição 10](../10-ai-agents-production/README.md): **a avaliação offline é uma etapa de aprovação, não algo a ser considerado depois.** Uma nova versão do agente só é lançada se ultrapassar os limites definidos na avaliação. A observabilidade online, então, realimenta os testes offline com falhas do mundo real. Esse é o ciclo completo.

## Estratégias de escalabilidade

Escalar um agente é diferente de escalar uma API Web sem estado, pois cada solicitação pode acionar várias chamadas dispendiosas a modelos e ferramentas. Quatro técnicas dão conta da maior parte da carga.

**Processamento de solicitações sem estado.** Não mantenha estado por usuário na memória do processo. Persista as threads de conversa no armazenamento de threads do Foundry ou em um serviço de memória, para que qualquer instância possa processar qualquer solicitação. Isso permite escalar horizontalmente — adicionar instâncias sem sessões fixas.

**Roteamento de modelos.** Nem toda solicitação precisa do seu modelo mais capaz (e mais caro). Encaminhe solicitações simples — classificação de intenção, respostas factuais curtas — para um modelo pequeno e rápido, e reserve o modelo grande para raciocínios que realmente o exijam. O **Model Router** do Foundry pode fazer isso por você, ou você pode implementar um classificador leve. Você criará a versão personalizada no laboratório.

**Cache de respostas.** Muitas solicitações de suporte são quase duplicadas ("como redefino minha senha?"). Armazene em cache as respostas às perguntas comuns e forneça-as sem sequer chamar o modelo. Mesmo uma taxa de acertos modesta no cache reduz significativamente os custos e a latência.

**Simultaneidade e controle de sobrecarga.** Os provedores de modelos têm limites de taxa. Limite a simultaneidade, use novas tentativas com espera exponencial e falhe de forma controlada (uma resposta na fila como "estamos cuidando disso" é melhor do que um erro 500).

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

Você não pode operar aquilo que não consegue ver. Como abordado na Lição 10, o Microsoft Agent Framework emite rastreamentos **OpenTelemetry** nativamente — cada chamada de modelo, invocação de ferramenta e etapa de orquestração se torna um span. Na produção, exporte esses spans para o Microsoft Foundry (ou qualquer back-end compatível com OTel) para poder:

- Rastrear uma reclamação específica de um cliente de ponta a ponta, passando por cada chamada de modelo e ferramenta.
- Acompanhar a latência p50/p95 e o custo por solicitação ao longo do tempo.
- Alertar sobre picos na taxa de erros e anomalias de custo antes que seus usuários (ou sua equipe financeira) percebam.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Atributos como `customer.tier` e `routed.model` são o que transformam uma parede de rastreamentos em perguntas que podem ser respondidas ("os clientes corporativos estão sendo encaminhados para o modelo pequeno com frequência demais?").

## Otimização de custos

Na produção, os custos dos agentes são dominados pelos tokens. Há três alavancas, em ordem de impacto:

1. **Escolha o modelo do tamanho certo.** Um modelo pequeno que passa pela sua etapa de avaliação quase sempre custa menos do que um grande que também passa. Use a avaliação para *comprovar* que o modelo pequeno é bom o suficiente, em vez de escolher por padrão o maior modelo por precaução.
2. **Roteie por complexidade.** Como mencionado acima — pague preços de modelo grande apenas pelas solicitações que precisam do raciocínio de um modelo grande.
3. **Use o cache de forma agressiva.** A chamada de modelo mais barata é aquela que você nunca faz.

As etapas de avaliação e o controle de custos são a mesma disciplina vista de dois ângulos: a avaliação indica o *nível mínimo de qualidade*, enquanto o roteamento e o cache mantêm você o mais próximo possível do *custo* desse nível.

## Considerações empresariais sobre implantação

**Governança.** Os Hosted Agents herdam o RBAC, a segurança de conteúdo e o registro de auditoria do Foundry. Dê a cada agente uma identidade gerenciada com o mínimo de privilégios necessários — acesso somente leitura à base de conhecimento, acesso limitado à API do sistema de chamados, nada além disso.

**Participação humana.** Algumas ações têm consequências sérias demais para serem totalmente automatizadas — emitir um reembolso, excluir uma conta, encaminhar um caso para a equipe jurídica. O Microsoft Agent Framework oferece suporte a ferramentas que **exigem aprovação**: o agente propõe a ação, a execução é pausada, uma pessoa aprova ou rejeita e o fluxo de trabalho é retomado. Você viu o recurso básico na [Lição 6](../06-building-trustworthy-agents/README.md); aqui, você o implanta.

**MCP em produção.** O [MCP](../11-agentic-protocols/README.md) permite que seu agente use ferramentas externas por meio de uma interface padrão. Na produção, trate cada servidor MCP como um limite não confiável: fixe a versão do servidor, execute-o com uma identidade de escopo limitado, valide os resultados e nunca exponha segredos a ele. Um servidor MCP é uma dependência, e dependências precisam ser corrigidas, auditadas e sujeitas a limites de taxa.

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

Esses três diagramas — desenvolvimento, implantação e execução — representam o mesmo agente em três etapas de sua vida. O laboratório a seguir orienta você na criação dele.

## Laboratório prático: um agente de suporte ao cliente pronto para produção

Abra [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) e percorra todas as etapas. Você montará um **agente de suporte ao cliente da Contoso** com todos os aspectos de produção integrados:

1. **Chamada de ferramentas** — consultar o status de pedidos e abrir chamados de suporte.
2. **RAG** — responder a perguntas sobre políticas usando uma base de conhecimento (Azure AI Search, com uma alternativa em memória para que o notebook seja executado sem um recurso do Search).
3. **Memória** — lembrar-se do cliente ao longo das interações da conversa.
4. **Roteamento de modelos** — um classificador de complexidade encaminha cada solicitação para um modelo pequeno ou grande.
5. **Cache de respostas** — perguntas repetidas são respondidas a partir do cache.
6. **Aprovação humana** — reembolsos acima de um limite são pausados e aguardam aprovação humana.
7. **Pipeline de avaliação** — um pequeno conjunto de testes offline avalia o agente e funciona como etapa de aprovação para o lançamento.
8. **Observabilidade** — rastreamento com OpenTelemetry em torno de cada solicitação.

### Passo a passo

O notebook está organizado para que cada aspecto de produção seja uma seção independente e executável. O núcleo é o manipulador de solicitações que combina roteamento e cache:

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

A etapa de avaliação que protege um lançamento é assim:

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

Leia cada linha — o notebook mantém os recursos básicos deliberadamente simples para que nada fique oculto por trás de uma chamada de estrutura.

## Validação de um agente implantado com testes de fumaça

A etapa de avaliação acima é executada *offline* com o objeto do agente. Depois que o agente é implantado como Hosted Agent, você precisa de mais uma verificação, ainda mais barata: **o endpoint implantado está realmente respondendo?**

Fazer o deploy "com sucesso" apenas prova que o plano de controle aceitou a definição — não prova que o agente responde. Uma dependência ausente, um roteamento de modelo incorreto ou uma conexão expirada podem deixar um deploy verde que não retorna nada. Um **teste de fumaça** detecta isso em segundos, a cada deploy, sem o custo de uma avaliação completa.

Este repositório inclui um pipeline de teste de fumaça pronto para uso, baseado na ação do GitHub [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test):

- **Catálogo** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) contém prompts e asserções para o agente de suporte da Contoso (respostas fundamentadas sobre políticas, consulta de pedidos, manter-se no assunto e continuidade em conversas com várias interações). Os catálogos para os agentes de outras lições estão junto dele — veja [`tests/README.md`](../tests/README.md).
- **Fluxo de trabalho** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) faz login com Azure OIDC e envia cada prompt por POST ao endpoint Responses do agente, falhando o trabalho se qualquer asserção não for atendida.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Execute-o na guia **Actions** depois que seu agente estiver implantado, informando o endpoint do projeto Foundry e o nome do agente. A identidade federada chama o endpoint sem modificar o agente: conceda a ela a função **Foundry Agent Consumer** no agente ou no projeto para testar vários agentes. Pense nas camadas como uma pirâmide: testes de fumaça (está acessível e respondendo?) são executados a cada deploy, a avaliação offline (é bom o suficiente para lançar?) é executada antes da promoção, e a avaliação online (como está se saindo no mundo real?) é executada continuamente.

## Verificação de conhecimentos

Teste sua compreensão antes de passar para a atividade.

**1. Aproximadamente, que parte de um agente de produção é "o modelo" e o que compõe o restante?**

<details>
<summary>Resposta</summary>

O modelo é uma parte minoritária do sistema — frequentemente estimada em cerca de 20%. O restante é a estrutura operacional: hospedagem e controle de versões, identidade e RBAC, estado externalizado, tratamento de falhas, acompanhamento de custos, avaliação e controles com intervenção humana. Levar um agente para produção consiste principalmente em construir tudo *ao redor* do ciclo de raciocínio.
</details>

**2. Quando você escolheria um Hosted Agent em vez de um agente hospedado pelo cliente?**

<details>
<summary>Resposta</summary>

Escolha um agente hospedado quando quiser manter seu próprio framework e ciclo de raciocínio, enquanto o Foundry gerencia a hospedagem do contêiner, o endpoint, o escalonamento, a identidade e a observabilidade. Você ainda mantém seu código e suas dependências. Escolha um agente hospedado pelo cliente quando esse código precisar permanecer no processo do seu próprio aplicativo; escolha um agente de prompt quando quiser que o Foundry também seja responsável pela orquestração.
</details>

**3. Por que um agente escalável precisa ser sem estado na memória do próprio processo?**

<details>
<summary>Resposta</summary>

Para que qualquer instância possa lidar com qualquer solicitação, o que permite o escalonamento horizontal sem sessões persistentes. O estado da conversa de cada usuário é externalizado para um armazenamento de threads ou serviço de memória. Se o estado ficasse na memória do processo, você o perderia ao reiniciar e não poderia distribuir a carga livremente.
</details>

**4. Que problema o roteamento de modelos resolve e como ele se relaciona com a avaliação?**

<details>
<summary>Resposta</summary>

O roteamento envia solicitações simples para um modelo pequeno, barato e rápido e reserva o modelo grande para raciocínios de fato, controlando tanto a latência quanto o custo. Ele se relaciona com a avaliação porque é a avaliação que *comprova* que o modelo pequeno é bom o suficiente para uma classe de solicitações — roteamento sem avaliação é adivinhação.
</details>

**5. O que é um "gate de avaliação" e em que ponto do ciclo de vida ele fica?**

<details>
<summary>Resposta</summary>

Um gate de avaliação executa um conjunto de testes offline em uma nova versão do agente e bloqueia o deploy, a menos que a taxa de aprovação ultrapasse um limite. Ele fica entre "versionar" e "implantar" no ciclo de vida, tornando a qualidade um pré-requisito para o lançamento, em vez de algo que se verifica depois da publicação.
</details>

**6. Por que um servidor MCP deve ser tratado como um limite não confiável em produção?**

<details>
<summary>Resposta</summary>

Porque ele é uma dependência externa chamada pelo seu agente. Você deve fixar a versão, executá-lo com uma identidade de escopo limitado, validar as saídas, limitar a taxa de solicitações e nunca expor segredos a ele — a mesma disciplina que você aplica a qualquer dependência de terceiros. As saídas dele alimentam o raciocínio do seu agente, portanto confiar sem validar é um risco de segurança.
</details>

**7. Qual mudança isolada costuma ter o maior impacto no custo de um agente em produção e por quê?**

<details>
<summary>Resposta</summary>

Dimensionar corretamente o modelo — usar o menor modelo que ainda passa pelo seu gate de avaliação. O custo é dominado pelos tokens, e um modelo menor que atenda ao nível de qualidade quase sempre é mais barato que um maior. O cache e o roteamento reduzem ainda mais o custo, mas escolher o modelo base certo tem o maior efeito inicial.
</details>

**8. Qual é o papel de atributos de span como `customer.tier` e `routed.model` na observabilidade?**

<details>
<summary>Resposta</summary>

Eles transformam rastreamentos brutos em perguntas de negócio que podem ser respondidas. Sem atributos, você tem uma parede de spans; com eles, pode perguntar "clientes corporativos estão sendo direcionados ao modelo pequeno com frequência excessiva?" ou "qual modelo atende às nossas solicitações mais lentas?" Os atributos permitem segmentar a telemetria pelas dimensões importantes para sua operação.
</details>

## Atividade

Pegue o agente de suporte ao cliente do laboratório e prepare-o para um cenário específico: **um agente de suporte para cobrança de assinaturas de uma empresa SaaS.**

Sua entrega deve:

1. **Substituir as ferramentas** por outras relevantes para cobrança: `get_subscription_status`, `get_invoice` e `issue_credit` (créditos acima de US$ 50 exigem aprovação humana).
2. **Adicionar três documentos RAG** que abordem a política de reembolso, o ciclo de cobrança e a política de cancelamento da empresa.
3. **Ampliar o conjunto de avaliação** para pelo menos oito casos, incluindo pelo menos dois que *devem* acionar o fluxo de aprovação humana, e confirmar que seu gate de avaliação aprova ou reprova corretamente.
4. **Adicionar um relatório de custos**: após executar dez consultas variadas pelo agente, imprimir quantas foram direcionadas ao modelo pequeno, quantas ao modelo grande e quantas foram atendidas pelo cache.

Escreva um parágrafo curto (em uma célula Markdown) explicando qual regra de roteamento de modelos você escolheu e como a validaria com tráfego real. Não há uma única resposta correta — sua avaliação será baseada em se as preocupações de produção estão conectadas de forma coerente.

## Resumo

Nesta lição, você levou um agente do protótipo à produção com o Microsoft Foundry:

- A transição para produção trata principalmente da **estrutura operacional** ao redor do modelo — hospedagem, identidade, estado, tratamento de falhas, custo, qualidade e confiança.
- Você aprendeu os três **padrões de implantação** — hospedado pelo cliente, Hosted Agents e Agent Workflows — e quando cada um é adequado.
- Você percorreu o **ciclo de vida do agente**, no qual a **avaliação offline atua como um gate de lançamento** e a observabilidade online realimenta o conjunto de testes com as falhas.
- Você aplicou **estratégias de escalonamento** — design sem estado, roteamento de modelos, cache e concorrência limitada — e as conectou à **otimização de custos**.
- Você integrou **controles empresariais**: RBAC, aprovação com intervenção humana e integração segura do MCP para produção.
- Você criou um **agente de suporte ao cliente pronto para produção** que reúne todas essas preocupações em código executável.

A próxima lição percorre a jornada oposta: em vez de escalar agentes para a nuvem, você os trará *para baixo*, para uma única máquina de desenvolvimento, e os executará inteiramente localmente.

## Recursos adicionais

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Documentação do Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Visão geral do Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router no Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">Ação do GitHub AI Smoke Test</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Lição anterior

[Criando agentes de uso do computador (CUA)](../15-browser-use/README.md)

## Próxima lição

[Criando agentes de IA locais](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->