# Agentes de IA em produção: observabilidade e avaliação

[![Agentes de IA em produção](../../../translated_images/pt-BR/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

À medida que os agentes de IA deixam de ser protótipos experimentais e passam a ser aplicações do mundo real, torna-se importante conseguir entender seu comportamento, monitorar seu desempenho e avaliar sistematicamente suas saídas.

## Objetivos de aprendizagem

Ao concluir esta lição, você saberá/entender:
- Conceitos fundamentais de observabilidade e avaliação de agentes
- Técnicas para melhorar o desempenho, os custos e a eficácia dos agentes
- O que avaliar em seus agentes de IA e como avaliá-los sistematicamente
- Como controlar os custos ao implantar agentes de IA em produção
- Como instrumentar agentes criados com o Microsoft Agent Framework

O objetivo é fornecer a você o conhecimento necessário para transformar seus agentes de “caixa-preta” em sistemas transparentes, gerenciáveis e confiáveis.

_**Observação:** É importante implantar agentes de IA seguros e confiáveis. Confira também a lição [Construindo agentes de IA confiáveis](../06-building-trustworthy-agents/README.md) sobre esse tema._

## Rastreamentos e spans

Ferramentas de observabilidade, como [Langfuse](https://langfuse.com/) ou [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) geralmente representam as execuções de agentes como rastreamentos e spans.

- **Rastreamento** representa uma tarefa completa do agente, do início ao fim (como processar uma consulta de usuário).
- **Spans** são etapas individuais dentro do rastreamento (como chamar um modelo de linguagem ou recuperar dados).

![Árvore de rastreamento no Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Sem observabilidade, um agente de IA pode parecer uma “caixa-preta”: seu estado interno e seu raciocínio são opacos, o que dificulta diagnosticar problemas ou otimizar o desempenho. Com a observabilidade, os agentes se tornam “caixas de vidro”, oferecendo a transparência essencial para criar confiança e garantir que funcionem conforme o esperado. 

## Por que a observabilidade é importante em ambientes de produção

A transição de agentes de IA para ambientes de produção traz um novo conjunto de desafios e requisitos. A observabilidade deixou de ser algo “bom de ter” e se tornou um recurso essencial:

*   **Depuração e análise da causa raiz**: Quando um agente falha ou produz uma saída inesperada, as ferramentas de observabilidade fornecem os rastreamentos necessários para identificar a origem do erro. Isso é especialmente importante em agentes complexos, que podem envolver várias chamadas a LLMs, interações com ferramentas e lógica condicional.
*   **Gerenciamento de latência e custos**: Os agentes de IA geralmente dependem de LLMs e outras APIs externas, cobradas por token ou chamada. A observabilidade permite acompanhar essas chamadas com precisão, ajudando a identificar operações excessivamente lentas ou caras. Isso permite que as equipes otimizem prompts, escolham modelos mais eficientes ou reformulem fluxos de trabalho para gerenciar custos operacionais e garantir uma boa experiência para o usuário.
*   **Confiança, segurança e conformidade**: Em muitas aplicações, é importante garantir que os agentes se comportem de maneira segura e ética. A observabilidade fornece um registro de auditoria das ações e decisões do agente. Isso pode ser usado para detectar e mitigar problemas como injeção de prompt, geração de conteúdo nocivo ou tratamento inadequado de informações de identificação pessoal (PII). Por exemplo, você pode revisar os rastreamentos para entender por que um agente forneceu determinada resposta ou usou uma ferramenta específica.
*   **Ciclos de melhoria contínua**: Os dados de observabilidade são a base de um processo de desenvolvimento iterativo. Ao monitorar o desempenho dos agentes no mundo real, as equipes podem identificar pontos a melhorar, coletar dados para ajustar modelos e validar o impacto das alterações. Isso cria um ciclo de feedback no qual os insights da avaliação on-line em produção orientam a experimentação e o refinamento off-line, levando a um desempenho progressivamente melhor dos agentes.

## Principais métricas a acompanhar

Para monitorar e entender o comportamento dos agentes, é preciso acompanhar uma variedade de métricas e sinais. Embora as métricas específicas possam variar conforme a finalidade do agente, algumas são importantes em todos os casos.

Veja algumas das métricas mais comuns monitoradas pelas ferramentas de observabilidade:

**Latência:** Com que rapidez o agente responde? Tempos de espera longos prejudicam a experiência do usuário. Você deve medir a latência das tarefas e das etapas individuais rastreando as execuções do agente. Por exemplo, um agente que leva 20 segundos para realizar todas as chamadas ao modelo pode ser acelerado com um modelo mais rápido ou executando as chamadas em paralelo.

**Custos:** Qual é o custo por execução do agente? Os agentes de IA dependem de chamadas a LLMs cobradas por token ou de APIs externas. O uso frequente de ferramentas ou de vários prompts pode aumentar os custos rapidamente. Por exemplo, se um agente chama um LLM cinco vezes para obter uma melhoria marginal na qualidade, é preciso avaliar se o custo se justifica ou se é possível reduzir o número de chamadas ou usar um modelo mais barato. O monitoramento em tempo real também pode ajudar a identificar picos inesperados (por exemplo, bugs que causam loops excessivos de chamadas à API).

**Erros de solicitação:** Quantas solicitações o agente não conseguiu atender? Isso pode incluir erros de API ou chamadas a ferramentas que falharam. Para tornar seu agente mais robusto em produção, você pode configurar alternativas ou novas tentativas. Por exemplo, se o provedor A de LLM estiver fora do ar, você pode usar o provedor B como alternativa.

**Feedback do usuário:** Coletar avaliações diretamente dos usuários fornece insights valiosos. Isso pode incluir avaliações explícitas (👍positivo/👎negativo, ⭐de 1 a 5 estrelas) ou comentários em texto. Feedback negativo recorrente deve servir de alerta, pois é um sinal de que o agente não está funcionando como esperado. 

**Feedback implícito do usuário:** O comportamento dos usuários fornece feedback indireto, mesmo sem avaliações explícitas. Isso pode incluir reformular uma pergunta imediatamente, repetir consultas ou clicar em um botão para tentar novamente. Por exemplo, se você perceber que os usuários fazem repetidamente a mesma pergunta, isso é um sinal de que o agente não está funcionando como esperado.

**Precisão:** Com que frequência o agente produz saídas corretas ou desejáveis? As definições de precisão variam (por exemplo, correção na resolução de problemas, precisão na recuperação de informações, satisfação do usuário). O primeiro passo é definir como é o sucesso para seu agente. Você pode acompanhar a precisão por meio de verificações automatizadas, pontuações de avaliação ou rótulos de conclusão de tarefas. Por exemplo, marcando os rastreamentos como “bem-sucedidos” ou “malsucedidos”. 

**Métricas de avaliação automatizada:** Você também pode configurar avaliações automatizadas. Por exemplo, pode usar um LLM para pontuar a saída do agente, avaliando se ela é útil, precisa ou não. Também existem várias bibliotecas de código aberto que ajudam a pontuar diferentes aspectos do agente. Por exemplo, [RAGAS](https://docs.ragas.io/) para agentes RAG ou [LLM Guard](https://github.com/protectai/llm-guard) para detectar linguagem nociva ou injeção de prompt. 

Na prática, uma combinação dessas métricas oferece a melhor visão geral da saúde de um agente de IA. Neste capítulo, o [notebook de exemplo](./code_samples/10-expense_claim-demo.ipynb)mostrará como essas métricas aparecem em exemplos reais, mas primeiro vamos aprender como é um fluxo de trabalho típico de avaliação.

## Instrumente seu agente

Para coletar dados de rastreamento, você precisará instrumentar seu código. O objetivo é instrumentar o código do agente para emitir rastreamentos e métricas que possam ser capturados, processados e visualizados por uma plataforma de observabilidade.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) tornou-se um padrão do setor para observabilidade de LLMs. Ele oferece um conjunto de APIs, SDKs e ferramentas para gerar, coletar e exportar dados de telemetria. 

Há muitas bibliotecas de instrumentação que envolvem estruturas de agentes existentes e facilitam a exportação de spans do OpenTelemetry para uma ferramenta de observabilidade. O Microsoft Agent Framework integra o OpenTelemetry nativamente. Veja abaixo um exemplo de instrumentação de um agente MAF:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

O [notebook de exemplo](./code_samples/10-expense_claim-demo.ipynb) deste capítulo demonstrará como instrumentar seu agente MAF.

**Criação manual de spans:** Embora as bibliotecas de instrumentação forneçam uma boa base, muitas vezes são necessárias informações mais detalhadas ou personalizadas. Você pode criar spans manualmente para adicionar lógica de aplicação personalizada. Mais importante ainda, eles podem enriquecer spans criados automática ou manualmente com atributos personalizados (também conhecidos como tags ou metadados). Esses atributos podem incluir dados específicos do negócio, cálculos intermediários ou qualquer contexto que possa ser útil para depuração ou análise, como `user_id`, `session_id`, ou `model_version`.

Exemplo de criação manual de rastreamentos e spans com o [SDK do Langfuse para Python](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Avaliação de agentes

A observabilidade nos fornece métricas, mas a avaliação é o processo de analisar esses dados (e realizar testes) para determinar o desempenho de um agente de IA e como ele pode ser aprimorado. Em outras palavras, depois de obter rastreamentos e métricas, como usá-los para avaliar o agente e tomar decisões? 

A avaliação regular é importante porque os agentes de IA costumam ser não determinísticos e podem mudar (por meio de atualizações ou de alterações no comportamento do modelo) – sem avaliação, você não saberia se seu “agente inteligente” está realmente fazendo bem seu trabalho ou se seu desempenho regrediu.

Há duas categorias de avaliação para agentes de IA: **avaliação on-line** e **avaliação off-line**. Ambas são valiosas e se complementam. Geralmente começamos com a avaliação off-line, pois ela é a etapa mínima necessária antes da implantação de qualquer agente.

### Avaliação off-line

![Itens de conjunto de dados no Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Isso envolve avaliar o agente em um ambiente controlado, geralmente usando conjuntos de dados de teste, e não consultas de usuários reais. Você usa conjuntos de dados selecionados, nos quais conhece a saída esperada ou o comportamento correto, e então executa o agente com esses dados. 

Por exemplo, se você criou um agente para resolver problemas matemáticos em texto, pode ter um [conjunto de dados de teste](https://huggingface.co/datasets/openai/gsm8k) com 100 problemas cujas respostas são conhecidas. A avaliação off-line costuma ser feita durante o desenvolvimento (e pode fazer parte dos pipelines de CI/e CD) para verificar melhorias ou evitar regressões. A vantagem é que ela é **repetível e fornece métricas claras de precisão, pois você tem os valores de referência**. Você também pode simular consultas de usuários e comparar as respostas do agente com respostas ideais, ou usar métricas automatizadas conforme descrito acima. 

O principal desafio da avaliação off-line é garantir que o conjunto de dados de teste seja abrangente e permaneça relevante: o agente pode ter um bom desempenho em um conjunto de teste fixo, mas encontrar consultas muito diferentes em produção. Portanto, você deve atualizar os conjuntos de teste com novos casos extremos e exemplos que reflitam situações do mundo real. É útil combinar conjuntos pequenos de testes rápidos com conjuntos maiores de avaliação: os pequenos para verificações rápidas e os maiores para métricas de desempenho mais abrangentes.

### Avaliação on-line 

![Visão geral das métricas de observabilidade](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Isso se refere à avaliação do agente em um ambiente real, ou seja, durante o uso efetivo em produção. A avaliação on-line envolve monitorar continuamente o desempenho do agente nas interações reais com os usuários e analisar os resultados. 

Por exemplo, você pode acompanhar taxas de sucesso, índices de satisfação do usuário ou outras métricas do tráfego em tempo real. A vantagem da avaliação on-line é que ela **capta situações que talvez você não previsse em um ambiente de laboratório** – você pode observar desvios no modelo ao longo do tempo (se a eficácia do agente diminuir à medida que os padrões de entrada mudarem) e detectar consultas ou situações inesperadas que não estavam nos dados de teste. Isso fornece uma visão real de como o agente se comporta no mundo real. 

A avaliação on-line geralmente envolve coletar feedback implícito e explícito dos usuários, como já foi discutido, e possivelmente realizar testes sombra ou testes A/B (nos quais uma nova versão do agente é executada em paralelo para comparação com a versão antiga). O desafio é que pode ser difícil obter rótulos ou pontuações confiáveis para interações em tempo real: talvez seja necessário recorrer ao feedback dos usuários ou a métricas posteriores (como saber se o usuário clicou no resultado). 

### Combinando as duas

As avaliações on-line e off-line não são excludentes; elas se complementam muito bem. Os insights do monitoramento on-line (por exemplo, novos tipos de consultas de usuários em que o agente tem um desempenho ruim) podem ser usados para ampliar e aprimorar os conjuntos de dados de teste off-line. Por outro lado, agentes com bom desempenho em testes off-line podem ser implantados com mais confiança e monitorados on-line. 

Na verdade, muitas equipes adotam um ciclo: 

_avaliar off-line -> implantar -> monitorar on-line -> coletar novos casos de falha -> adicionar ao conjunto de dados off-line -> refinar o agente -> repetir_.

## Problemas comuns

Ao implantar agentes de IA em produção, você pode enfrentar vários desafios. Veja alguns problemas comuns e suas possíveis soluções:

| **Problema**    | **Solução possível**   |
| ------------- | ------------------ |
| O agente de IA não executa as tarefas de forma consistente | - Refine o prompt fornecido ao agente de IA; deixe os objetivos claros.<br>- Identifique quando dividir as tarefas em subtarefas e executá-las com vários agentes pode ajudar. |
| O agente de IA entra em loops contínuos  | - Defina termos e condições de encerramento claros para que o agente saiba quando interromper o processo.<br>- Para tarefas complexas que exigem raciocínio e planejamento, use um modelo maior, especializado em tarefas de raciocínio. |
| As chamadas de ferramentas do agente de IA não têm bom desempenho   | - Teste e valide a saída da ferramenta fora do sistema do agente.<br>- Refine os parâmetros definidos, os prompts e os nomes das ferramentas.  |
| O sistema multiagente não funciona de forma consistente | - Refine os prompts fornecidos a cada agente para garantir que sejam específicos e distintos entre si.<br>- Crie um sistema hierárquico usando um agente de “roteamento” ou controlador para determinar qual agente é o mais adequado. |

Muitos desses problemas podem ser identificados com mais eficiência quando há observabilidade. Os rastreamentos e as métricas discutidos anteriormente ajudam a identificar exatamente onde ocorrem os problemas no fluxo de trabalho do agente, tornando a depuração e a otimização muito mais eficientes.

## Gerenciamento de custos

Veja algumas estratégias para gerenciar os custos da implantação de agentes de IA em produção:

**Usando modelos menores:** Modelos de linguagem pequenos (SLMs) podem ter bom desempenho em determinados casos de uso agênticos e reduzir significativamente os custos. Como mencionado anteriormente, criar um sistema de avaliação para determinar e comparar o desempenho com o de modelos maiores é a melhor forma de entender o desempenho de um SLM no seu caso de uso. Considere usar SLMs para tarefas mais simples, como classificação de intenção ou extração de parâmetros, e reservar os modelos maiores para raciocínios complexos.

**Usando um modelo roteador:** Uma estratégia semelhante é usar uma variedade de modelos e tamanhos. Você pode usar um LLM/SLM ou uma função sem servidor para encaminhar solicitações, com base na complexidade, aos modelos mais adequados. Isso também ajudará a reduzir os custos e, ao mesmo tempo, garantir o desempenho nas tarefas certas. Por exemplo, encaminhe consultas simples para modelos menores e mais rápidos, e use modelos grandes e caros somente para tarefas de raciocínio complexo.

**Armazenando respostas em cache:** Identificar solicitações e tarefas comuns e fornecer as respostas antes que elas passem pelo seu sistema agêntico é uma boa forma de reduzir o volume de solicitações semelhantes. Você pode até implementar um fluxo para identificar o grau de semelhança entre uma solicitação e as solicitações armazenadas em cache usando modelos de IA mais básicos. Essa estratégia pode reduzir significativamente os custos de perguntas frequentes ou fluxos de trabalho comuns.

## Veja como isso funciona na prática

Para executar o [notebook de avaliação do Foundry](./code_samples/10-python-agent-framework.ipynb), conclua a [configuração do curso](../00-course-setup/README.md#verify-your-setup). O avaliador usa a mesma implantação de modelo e não requer um serviço externo de telemetria.

No [notebook de exemplo desta seção](./code_samples/10-expense_claim-demo.ipynb), veremos exemplos de como podemos usar ferramentas de observabilidade para monitorar e avaliar nosso agente.


### Ainda tem dúvidas sobre agentes de IA em produção?

Participe do [Discord do Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conhecer outros alunos, participar de sessões de atendimento e tirar suas dúvidas sobre agentes de IA.

## Pronto para colocar em produção?

Agora você sabe como observar um agente com rastreamentos, spans e métricas, e como avaliá-lo offline e online. Essas ideias se complementam nas próximas lições, incluindo a Lição 16, sobre implantação em escala. Para conhecer um curso separado, de ponta a ponta, que reúne práticas de produção em um único agente, explore:

**[Construindo agentes de IA do zero à produção](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** foi desenvolvido para ser seguido em ordem, usando um único exemplo: um agente de **integração de desenvolvedores**. Ele acompanha esse agente durante todo o ciclo de vida:

- **Projete**, e depois **construa-o** com o Microsoft Agent Framework.
- **Avalie** no Microsoft Foundry, aplicando as ideias de avaliação offline e online desta lição.
- **Implante** como um agente hospedado e prepare-o para produção: governança, memória, um conjunto de ferramentas via MCP e A2A.

Embora este curso apresente conceitos de produção em várias lições, Do zero à produção reúne tudo em uma jornada de ponta a ponta com um único agente.

## Lição anterior

[Padrão de projeto de metacognição](../09-metacognition/README.md)

## Próxima lição

[Protocolos agênticos](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->