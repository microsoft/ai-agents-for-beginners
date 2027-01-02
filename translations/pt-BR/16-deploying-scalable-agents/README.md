# Implantando agentes escaláveis com o Microsoft Foundry

![Implantando agentes escaláveis](../../../translated_images/pt-BR/lesson-16-thumbnail.d78cace536bc5d50.webp)

Até este ponto do curso, você criou agentes que são executados no seu laptop, dentro de um notebook, controlados por `az login` e algumas variáveis de ambiente. Essa é exatamente a maneira certa de aprender. Mas não é a maneira certa de executar um agente do qual milhares de clientes dependem às 3 da manhã.

Esta lição trata da lacuna entre “funciona na minha máquina” e “funciona de forma confiável e acessível em produção”. Vamos fechar essa lacuna usando **Microsoft Foundry** e o **Microsoft Foundry Agent Service**, e faremos isso criando um agente real de suporte ao cliente com ferramentas, recuperação de informações, memória, avaliação e monitoramento.

## Introdução

Esta lição abordará:

- A diferença entre um **agente protótipo** e um **agente implantado**, e por que a transição tem mais a ver com tudo o que está *ao redor* do modelo.
- **Padrões de implantação** para agentes: hospedados no cliente, hospedados no serviço (Hosted Agents), e orquestrados por fluxo de trabalho.
- O **ciclo de vida do agente** no Microsoft Foundry — criar, versionar, implantar, avaliar, observar e desativar.
- **Estratégias de escalabilidade**: roteamento de modelos, cache, simultaneidade e design sem estado.
- **Observabilidade** com OpenTelemetry e rastreamento do Foundry.
- **Otimização de custos** por meio da seleção de modelos, do roteamento e de critérios de avaliação.
- **Considerações empresariais**: governança, aprovação humana e execução segura de servidores MCP em produção.

## Objetivos de aprendizagem

Ao concluir esta lição, você saberá como:

- Escolher o padrão de implantação adequado para determinada carga de trabalho de agente.
- Implantar um agente no Microsoft Foundry Agent Service para que ele seja versionado, governado e observável.
- Instrumentar um agente para rastreamento e configurar um pipeline de avaliação executado antes de cada versão.
- Aplicar roteamento de modelos e cache para manter a latência e os custos sob controle em escala.
- Adicionar uma etapa de aprovação humana para ações de alto risco e integrar um servidor MCP de maneira segura para produção.

## Pré-requisitos

Esta lição pressupõe que você concluiu as lições anteriores e está familiarizado com:

- Como criar agentes com o [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lição 14).
- [Uso de ferramentas](../04-tool-use/README.md) (Lição 4) e [RAG agêntico](../05-agentic-rag/README.md) (Lição 5).
- [Memória de agente](../13-agent-memory/README.md) (Lição 13) e [Protocolos agênticos / MCP](../11-agentic-protocols/README.md) (Lição 11).
- [Observabilidade e avaliação](../10-ai-agents-production/README.md) (Lição 10) — esta lição se baseia diretamente nela.

Você também precisará de:

- Uma **assinatura do Azure** e um **projeto do Microsoft Foundry** com pelo menos um modelo de chat implantado.
- A **CLI do Azure** conectada ao diretório do projeto e com a função **Foundry User** no projeto. Siga as [instruções de configuração do curso e as verificações de entrada](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ e os pacotes no repositório [`requirements.txt`](../../../requirements.txt).

Uma implantação e os dados de política na memória são suficientes para o notebook inteiro. Para experimentar duas camadas de roteamento, defina `AZURE_AI_SMALL_MODEL` e `AZURE_AI_LARGE_MODEL` como nomes de implantação reais no mesmo projeto, por exemplo, `gpt-6-luna` para a camada pequena e `gpt-5-mini` para a camada grande. Consulte a [programação de descontinuação de modelos do Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) antes de escolher. Para usar o Azure AI Search opcional, forneça ambos `AZURE_SEARCH_SERVICE_ENDPOINT` e uma chave de consulta somente leitura em `AZURE_SEARCH_API_KEY`. O índice existente (`contoso-policies`, ou `AZURE_SEARCH_INDEX_NAME`) deve conter texto de política pesquisável e retorná-lo em um `content` campo recuperável. O notebook consulta o índice; não o cria nem o preenche.

## Do protótipo à produção: o que realmente muda

Um agente protótipo e um agente de produção compartilham o mesmo ciclo central — raciocinar, chamar ferramentas e responder. O que muda é tudo o que envolve esse ciclo. O modelo talvez represente 20% de um agente de produção; os outros 80% são a estrutura operacional.

| Aspecto | Protótipo | Produção |
| --- | --- | --- |
| **Hospedagem** | Executado no seu notebook | Executado como serviço hospedado, com versões e implantação gradual |
| **Identidade** | Seu `az login` token | Identidade gerenciada com RBAC de escopo definido |
| **Estado** | Na memória, perdido ao reiniciar | Externalizado (armazenamento de threads, serviço de memória) |
| **Falha** | Você vê o rastreamento de pilha | Novas tentativas, alternativas, fila de mensagens não entregues e alertas |
| **Custo** | “Custa alguns centavos” | Rastreado por solicitação, roteado, armazenado em cache e orçado |
| **Qualidade** | Você confere o resultado visualmente | Avaliado automaticamente antes de cada versão |
| **Confiança** | Você aprova cada ação | Política + intervenção humana para ações arriscadas |

Tenha esta tabela em mente. Cada seção abaixo corresponde a uma dessas linhas.

## Padrões de implantação de agentes

Há três padrões que você usará, muitas vezes em combinação.

Antes de escolher um runtime de produção, compare os [tipos de agentes da Microsoft de relance na Lição 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Escolha um agente de prompt do Foundry quando modelo, instruções e ferramentas forem suficientes, ou um agente hospedado quando precisar de sua própria estrutura, estado, middleware ou orquestração multiagente. Um agente de prompt com o ambiente de execução do Microsoft Copilot (em versão prévia) adiciona recursos gerenciados para trabalhar com arquivos, ferramentas e habilidades em várias etapas, mas a Microsoft não recomenda essa versão prévia para cargas de trabalho de produção. O ambiente de execução é uma opção para um agente de prompt, não um tipo de agente separado.

### 1. Agentes hospedados no cliente

O objeto do agente fica dentro do *seu* processo de aplicação. Seu código chama diretamente o provedor do modelo; o ciclo de raciocínio é executado no seu serviço. Foi assim que todas as lições anteriores funcionaram.

- **Use quando** você precisar de controle total sobre o ciclo, de middleware personalizado ou de incorporar o agente a um back-end existente.
- **Desvantagem**: você mesmo cuida da escalabilidade, do estado e da resiliência.

### 2. Agentes hospedados (Foundry Agent Service)

Empacote seu próprio código de agente e sua estrutura em um contêiner. Seu código controla o ciclo de raciocínio e a orquestração; o Foundry executa o contêiner e fornece o endpoint, a identidade, a escalabilidade e a observabilidade. Isso é diferente de um agente de prompt, cuja orquestração também é controlada pelo Foundry.

- **Use quando** você precisar de sua própria estrutura, estado, middleware ou orquestração multiagente com hospedagem gerenciada pelo Foundry.
- **Desvantagem**: você ainda mantém a lógica e as dependências do agente, embora o Foundry gerencie a hospedagem.

### 3. Fluxos de trabalho de agentes

Vários agentes (e ferramentas) são compostos em um grafo com fluxo de controle explícito — etapas sequenciais, ramificações, nós de aprovação humana e pontos de verificação duráveis que podem pausar e retomar. Esse é o recurso de **Workflows** do Microsoft Agent Framework aplicado em escala de implantação.

- **Use quando** uma única tarefa envolver vários agentes especializados ou exigir uma etapa de aprovação no meio.
- **Desvantagem**: mais componentes; requer observabilidade no nível da orquestração.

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

Implantar um agente não é algo que se faz apenas uma vez `push`. É um ciclo, muito parecido com um ciclo de lançamento de software, porque é exatamente isso que ele é.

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

A ideia principal, retomada da [Lição 10](../10-ai-agents-production/README.md): **é que a avaliação offline é um critério de aprovação, não algo a ser feito depois.** Uma nova versão do agente não é lançada a menos que atinja seus limites de avaliação. A observabilidade online então retroalimenta seu conjunto de testes offline com falhas do mundo real. Esse é o ciclo completo.

## Estratégias de escalabilidade

Escalar um agente é diferente de escalar uma API Web sem estado, porque cada solicitação pode acionar várias chamadas dispendiosas a modelos e ferramentas. Quatro técnicas dão conta da maior parte do trabalho.

**Processamento de solicitações sem estado.** Não mantenha estado por usuário na memória do processo. Persista os threads de conversa no armazenamento de threads do Foundry ou em um serviço de memória para que qualquer instância possa atender a qualquer solicitação. Isso permite escalar horizontalmente — adicionar instâncias sem sessões fixas.

**Roteamento de modelos.** Nem toda solicitação precisa do seu modelo mais capaz (e mais caro) . Encaminhe solicitações simples — classificação de intenção, respostas factuais curtas — para um modelo pequeno e rápido, e reserve o modelo grande para raciocínios que realmente precisem dele. O **Model Router** do Foundry pode fazer isso por você, ou você pode implementar um classificador leve. Você criará a versão por conta própria no laboratório.

**Cache de respostas.** Muitas consultas de suporte são quase duplicadas (“como faço para redefinir minha senha?”). Armazene em cache as respostas às perguntas comuns e forneça-as sem sequer chamar o modelo. Até mesmo uma taxa modesta de acertos no cache reduz significativamente o custo e a latência.

**Simultaneidade e controle de fluxo.** Os provedores de modelos têm limites de taxa. Limite a simultaneidade, use novas tentativas com espera exponencial e trate as falhas de forma graciosa (uma resposta na fila dizendo “estamos cuidando disso” é melhor do que um erro 500).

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

Você não consegue operar o que não consegue ver. Como abordado na Lição 10, o Microsoft Agent Framework emite **OpenTelemetry** rastreamentos nativamente — cada chamada de modelo, invocação de ferramenta e etapa de orquestração se torna um span. Em produção, você exporta esses spans para o Microsoft Foundry (ou qualquer back-end compatível com OTel) para poder:

- Rastrear uma reclamação de cliente de ponta a ponta, incluindo cada chamada de modelo e ferramenta.
- Monitorar a latência p50/a latência p95 e o custo por solicitação ao longo do tempo.
- Alertar sobre picos na taxa de erros e anomalias de custo antes que seus usuários (ou sua equipe financeira) percebam.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-6-luna")
    # agent execution is traced automatically inside this span
```

Atributos como `customer.tier` e `routed.model` são o que transforma um emaranhado de rastreamentos em perguntas que podem ser respondidas (“os clientes corporativos estão sendo encaminhados ao modelo pequeno com frequência demais?”).

## Otimização de custos

Em agentes de produção, o custo é dominado por tokens. Três alavancas, em ordem de impacto:

1. **Escolha um modelo do tamanho certo.** Um modelo pequeno que passe pelo seu critério de avaliação quase sempre custa menos do que um modelo grande que também passe. Use a avaliação para *comprovar* que o modelo pequeno é bom o suficiente, em vez de escolher o maior por precaução.
2. **Roteie por complexidade.** Como mencionado acima — pague os preços de modelo grande apenas por solicitações que precisem desse nível de raciocínio.
3. **Use o cache de forma agressiva.** A chamada de modelo mais barata é aquela que você nunca faz.

Os critérios de avaliação e o controle de custos são a mesma disciplina vista de dois ângulos: a avaliação informa o *patamar mínimo de qualidade*, e o roteamento e o cache mantêm você o mais próximo possível do *custo* desse patamar.

## Considerações sobre implantação empresarial

**Governança.** Os agentes hospedados herdam o RBAC, a segurança de conteúdo e o registro de auditoria do Foundry. Atribua a cada agente uma identidade gerenciada com o mínimo de privilégios necessários — acesso somente leitura à base de conhecimento, acesso com escopo definido à API de chamados e nada além disso.

**Intervenção humana.** Algumas ações são importantes demais para serem totalmente automatizadas — emitir um reembolso, excluir uma conta, encaminhar um caso para a equipe jurídica. O Microsoft Agent Framework oferece suporte a ferramentas que **exigem aprovação** : o agente propõe a ação, a execução é pausada, uma pessoa aprova ou rejeita e o fluxo de trabalho é retomado. Você viu o recurso básico na [Lição 6](../06-building-trustworthy-agents/README.md); aqui, você o implantará.

**MCP em produção.** [O MCP](../11-agentic-protocols/README.md) permite que seu agente use ferramentas externas por meio de uma interface padrão. Em produção, trate cada servidor MCP como um limite não confiável: fixe a versão do servidor, execute-o com uma identidade de escopo definido, valide as saídas e nunca exponha segredos a ele. Um servidor MCP é uma dependência, e dependências precisam receber atualizações, ser auditadas e ter limites de taxa.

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

Esses três diagramas — desenvolvimento, implantação e runtime — representam o mesmo agente em três etapas de sua vida. O laboratório a seguir orienta você na criação dele.

## Laboratório prático: um agente de suporte ao cliente pronto para produção

Abra [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) e percorra todo o processo. Você montará um **agente de suporte ao cliente da Contoso** com todos os aspectos de produção integrados:

1. **Chamadas de ferramentas** — consultar o status de pedidos e abrir chamados de suporte.
2. **RAG** — responder a perguntas sobre políticas com base em uma base de conhecimento (Azure AI Search, com uma alternativa na memória para executar o notebook sem um recurso do Search).
3. **Memória** — lembrar do cliente ao longo dos turnos da conversa.
4. **Roteamento de modelos** — um classificador de complexidade encaminha cada solicitação para um modelo pequeno ou grande.
5. **Cache de respostas** — perguntas repetidas são atendidas pelo cache.
6. **Aprovação humana** — todo reembolso é pausado para uma decisão, e reembolsos acima de um limite são encaminhados a uma pessoa para aprovação.
7. **Pipeline de avaliação** — um pequeno conjunto de testes offline avalia o agente e funciona como critério de aprovação para o lançamento.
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

O critério de avaliação que protege um lançamento é assim:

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

Leia cada linha — o notebook mantém os elementos básicos deliberadamente simples para que nada fique oculto por trás de uma chamada de estrutura.

## Validando um agente implantado com testes de fumaça

A etapa de avaliação acima é executada *offline* em relação ao objeto do agente. Depois que o agente é implantado como um Agente Hospedado, você precisa de mais uma verificação, ainda mais barata: **o endpoint implantado está realmente respondendo?**

Uma implantação "bem-sucedida" só prova que o plano de controle aceitou a definição — não prova que o agente responde. Uma dependência ausente, um roteamento de modelo incorreto ou uma conexão expirada podem deixar uma implantação verde sem retornar nada. Um **teste de fumaça** detecta isso em segundos, a cada implantação, sem o custo de uma avaliação completa.

Este repositório inclui um pipeline de teste de fumaça pronto para uso, criado com a [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Catálogo** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) contém prompts e asserções para o agente de suporte da Contoso (respostas sobre políticas baseadas em fontes, consulta de pedidos, manutenção do foco no assunto e continuidade de conversas com várias interações). Os catálogos dos agentes de outras lições estão disponíveis junto com ele — veja [`tests/README.md`](../tests/README.md).
- **Fluxo de trabalho** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) faz login com Azure OIDC e envia cada prompt por POST ao endpoint Responses do agente, interrompendo o trabalho se alguma asserção falhar.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Execute-o na guia **Actions** depois que seu agente for implantado, informando o endpoint do projeto do Foundry e o nome do agente. A identidade federada chama o endpoint sem modificar o agente: conceda a ela a função **Foundry Agent Consumer** no agente ou no projeto para testar vários agentes. Pense nas camadas como uma pirâmide: os testes de fumaça verificam se o agente está (acessível e respondendo?) em toda implantação, a avaliação offline verifica se ele é (bom o suficiente para ser lançado?) antes da promoção, e a avaliação online verifica (como ele está se saindo em produção?) continuamente.

## Teste de conhecimento

Teste sua compreensão antes de passar para a tarefa.

**1. Aproximadamente que proporção de um agente de produção é "o modelo" e o que compõe o restante?**

<details>
<summary>Resposta</summary>

O modelo é uma parte minoritária do sistema — costuma-se dizer que representa cerca de 20%. O restante é a estrutura operacional: hospedagem e controle de versões, identidade e RBAC, estado externalizado, tratamento de falhas, acompanhamento de custos, avaliação e controles com participação humana. Levar um agente à produção consiste principalmente em criar tudo *em torno* do ciclo de raciocínio.
</details>

**2. Quando você escolheria um Agente Hospedado em vez de um agente hospedado no cliente?**

<details>
<summary>Resposta</summary>

Escolha um agente hospedado quando quiser manter seu próprio framework e ciclo de raciocínio, enquanto o Foundry gerencia a hospedagem do contêiner, o endpoint, o dimensionamento, a identidade e a observabilidade. Você ainda mantém seu código e suas dependências. Escolha um agente hospedado no cliente quando esse código precisar permanecer no processo da sua própria aplicação; escolha um agente de prompt quando quiser que o Foundry também seja responsável pela orquestração.
</details>

**3. Por que um agente escalável precisa ser sem estado na memória do próprio processo?**

<details>
<summary>Resposta</summary>

Assim, qualquer instância pode atender a qualquer solicitação, o que permite o escalonamento horizontal sem sessões persistentes. O estado das conversas de cada usuário é externalizado para um armazenamento de threads ou serviço de memória. Se o estado ficasse na memória do processo, você o perderia ao reiniciar e não poderia distribuir a carga livremente.
</details>

**4. Que problema o roteamento de modelos resolve e qual é sua relação com a avaliação?**

<details>
<summary>Resposta</summary>

O roteamento envia solicitações simples para um modelo pequeno, barato e rápido, e reserva o modelo grande para raciocínios realmente complexos, controlando tanto a latência quanto o custo. Ele se relaciona com a avaliação porque é ela que *comprova* que o modelo pequeno é bom o suficiente para uma categoria de solicitações — roteamento sem avaliação é apenas um palpite.
</details>

**5. O que é uma "etapa de aprovação da avaliação" e em que ponto do ciclo de vida ela se encaixa?**

<details>
<summary>Resposta</summary>

Uma etapa de aprovação da avaliação executa um conjunto de testes offline em relação a uma nova versão do agente e bloqueia a implantação, a menos que a taxa de aprovação ultrapasse um limite. Ela fica entre "versionar" e "implantar" no ciclo de vida, tornando a qualidade um pré-requisito para o lançamento, em vez de algo que você verifica depois da publicação.
</details>

**6. Por que um servidor MCP deve ser tratado como um limite não confiável em produção?**

<details>
<summary>Resposta</summary>

Porque ele é uma dependência externa que seu agente chama. Você deve fixar a versão, executá-lo com uma identidade de escopo limitado, validar suas saídas, limitar sua taxa de solicitações e nunca expor segredos a ele — a mesma disciplina que aplica a qualquer dependência de terceiros. As saídas dele alimentam o raciocínio do seu agente, então confiar nelas sem validação representa um risco de segurança.
</details>

**7. Qual é a única mudança que costuma ter o maior impacto no custo de um agente em produção e por quê?**

<details>
<summary>Resposta</summary>

Dimensionar corretamente o modelo — usando o menor modelo que ainda passa pela sua etapa de aprovação da avaliação. O custo é dominado pelos tokens, e um modelo menor que atinge o nível de qualidade exigido quase sempre custa menos que um modelo maior. O cache e o roteamento reduzem ainda mais os custos, mas escolher o modelo base certo tem o maior efeito inicial.
</details>

**8. Qual é a função dos atributos de span, como `customer.tier` e `routed.model` na observabilidade?**

<details>
<summary>Resposta</summary>

Eles transformam rastreamentos brutos em perguntas de negócio que podem ser respondidas. Sem atributos, você tem uma parede de spans; com eles, pode perguntar "os clientes corporativos estão sendo encaminhados para o modelo pequeno com frequência demais?" ou "qual modelo atende às nossas solicitações mais lentas?" Os atributos permitem segmentar a telemetria pelas dimensões importantes para sua operação.
</details>

## Tarefa

Pegue o agente de suporte ao cliente do laboratório e prepare-o para um cenário específico: **um agente de suporte de cobrança de assinaturas para uma empresa SaaS.**

Sua entrega deve:

1. **Substituir as ferramentas** por ferramentas relacionadas à cobrança: `get_subscription_status`, `get_invoice`, e `issue_credit` (créditos acima de $50 exigem aprovação humana).
2. **Adicionar três documentos de RAG** sobre a política de reembolso, o ciclo de cobrança e a política de cancelamento da empresa.
3. **Ampliar o conjunto de avaliações** para pelo menos oito casos, incluindo pelo menos dois que *devem* acionar o fluxo de aprovação humana, e confirmar que sua etapa de aprovação da avaliação aprova ou reprova corretamente.
4. **Adicionar um relatório de custos**: após executar dez consultas variadas pelo agente, informando quantas foram encaminhadas ao modelo pequeno, quantas ao modelo grande e quantas foram atendidas pelo cache.

Escrever um parágrafo curto (em uma célula Markdown) explicando qual regra de roteamento de modelos você escolheu e como a validaria com tráfego real. Não há uma única resposta correta — a avaliação considera se as preocupações de produção estão integradas de forma coerente.

## Resumo

Nesta lição, você levou um agente de protótipo à produção com o Microsoft Foundry:

- A passagem para a produção trata principalmente da **estrutura operacional** em torno do modelo — hospedagem, identidade, estado, tratamento de falhas, custos, qualidade e confiança.
- Você aprendeu os três **padrões de implantação** — hospedado no cliente, Agentes Hospedados e Fluxos de Trabalho de Agentes — e quando cada um é adequado.
- Você percorreu o **ciclo de vida do agente**, em que a avaliação **offline funciona como uma etapa de aprovação do lançamento** e a observabilidade online envia as falhas de volta ao conjunto de testes.
- Você aplicou **estratégias de escalabilidade** — design sem estado, roteamento de modelos, cache e concorrência limitada — e as conectou à **otimização de custos**.
- Você integrou **controles corporativos**: como RBAC, aprovação com participação humana e integração segura de MCP para produção.
- Você criou um **agente de suporte ao cliente pronto para produção** que reúne todas essas preocupações em código executável.

A próxima lição segue o caminho oposto: em vez de ampliar os agentes na nuvem, você vai trazê-los *de volta* a uma única máquina de desenvolvedor e executá-los totalmente localmente.

## Recursos adicionais

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Documentação do Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Visão geral do Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Roteador de modelos no Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Pronto para lançar?

Você conheceu a estrutura operacional de um agente em produção: padrões de implantação, etapas de aprovação da avaliação, observabilidade, controles de custo e proteções corporativas. As lições 17 e 18 dão continuidade ao curso com agentes locais e segurança de agentes. Para acompanhar uma jornada de produção completa e independente que reúna essas práticas em um só agente, explore:

**[Criando agentes de IA do zero à produção](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** foi desenvolvido para ser acompanhado em ordem, usando um único exemplo: um **agente de integração de desenvolvedores**. Ele conduz esse agente por todo o ciclo de vida:

- **Projetar**, e depois **criar** com o Microsoft Agent Framework.
- **Avaliar** no Microsoft Foundry, usando a mesma ideia de etapa de aprovação do lançamento que você aplicou nesta lição.
- **Implantar** como agente hospedado e prepará-lo para produção: governança, memória, um conjunto de ferramentas via MCP e A2A.

O curso reúne as preocupações de produção abordadas aqui ao longo de todo o ciclo de vida de um agente.

## Lição anterior

[Criando agentes de uso do computador (CUA)](../15-browser-use/README.md)

## Próxima lição

[Criando agentes de IA locais](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->