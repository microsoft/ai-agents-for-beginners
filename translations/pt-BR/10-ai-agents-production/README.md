# Agentes de IA em produção: observabilidade e avaliação

[![Agentes de IA em produção](../../../translated_images/pt-BR/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

À medida que os agentes de IA passam de protótipos experimentais para aplicações reais, torna-se importante compreender seu comportamento, monitorar seu desempenho e avaliar seus resultados de forma sistemática.

## Objetivos de aprendizagem

Após concluir esta lição, você saberá como/entender:
- Conceitos fundamentais de observabilidade e avaliação de agentes
- Técnicas para melhorar o desempenho, os custos e a eficácia dos agentes
- O que e como avaliar sistematicamente em seus agentes de IA
- Como controlar os custos ao implantar agentes de IA em produção
- Como instrumentar agentes criados com o Microsoft Agent Framework

O objetivo é fornecer o conhecimento necessário para transformar seus agentes de "caixa-preta" em sistemas transparentes, gerenciáveis e confiáveis.

_**Observação:** É importante implantar agentes de IA seguros e confiáveis. Confira também a lição [Construindo agentes de IA confiáveis](../06-building-trustworthy-agents/README.md) para saber mais._

## Traces e spans

Ferramentas de observabilidade como [Langfuse](https://langfuse.com/) ou [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) geralmente representam as execuções de agentes como traces e spans.

- **Trace** representa uma tarefa completa do agente, do início ao fim (como o processamento de uma consulta do usuário).
- **Spans** são etapas individuais dentro do trace (como chamar um modelo de linguagem ou recuperar dados).

![Árvore de traces no Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Sem observabilidade, um agente de IA pode parecer uma "caixa-preta": seu estado interno e seu raciocínio são opacos, dificultando o diagnóstico de problemas ou a otimização do desempenho. Com observabilidade, os agentes se tornam "caixas de vidro", oferecendo a transparência essencial para gerar confiança e garantir que funcionem como esperado. 

## Por que a observabilidade é importante em ambientes de produção

A transição de agentes de IA para ambientes de produção traz novos desafios e requisitos. A observabilidade deixa de ser um recurso opcional e passa a ser uma capacidade essencial:

*   **Depuração e análise de causa raiz**: Quando um agente falha ou produz um resultado inesperado, as ferramentas de observabilidade fornecem os traces necessários para identificar a origem do erro. Isso é especialmente importante em agentes complexos que podem envolver várias chamadas a LLMs, interações com ferramentas e lógica condicional.
*   **Gerenciamento de latência e custos**: Agentes de IA frequentemente dependem de LLMs e outras APIs externas cobradas por token ou por chamada. A observabilidade permite acompanhar essas chamadas com precisão, ajudando a identificar operações excessivamente lentas ou caras. Isso permite que as equipes otimizem prompts, selecionem modelos mais eficientes ou reformulem fluxos de trabalho para gerenciar custos operacionais e garantir uma boa experiência ao usuário.
*   **Confiança, segurança e conformidade**: Em muitas aplicações, é importante garantir que os agentes se comportem de forma segura e ética. A observabilidade fornece uma trilha de auditoria das ações e decisões do agente. Ela pode ser usada para detectar e mitigar problemas como injeção de prompt, geração de conteúdo prejudicial ou tratamento inadequado de informações de identificação pessoal (PII). Por exemplo, você pode analisar traces para entender por que um agente forneceu determinada resposta ou usou uma ferramenta específica.
*   **Ciclos de melhoria contínua**: Os dados de observabilidade são a base de um processo de desenvolvimento iterativo. Ao monitorar o desempenho dos agentes no mundo real, as equipes podem identificar áreas de melhoria, coletar dados para o ajuste fino de modelos e validar o impacto das mudanças. Isso cria um ciclo de feedback em que os insights da avaliação online em produção orientam a experimentação e o refinamento offline, levando a um desempenho progressivamente melhor dos agentes.

## Principais métricas a acompanhar

Para monitorar e compreender o comportamento dos agentes, é necessário acompanhar uma série de métricas e sinais. Embora as métricas específicas possam variar conforme a finalidade do agente, algumas são importantes em qualquer situação.

Estas são algumas das métricas mais comuns monitoradas por ferramentas de observabilidade:

**Latência:** Com que rapidez o agente responde? Longos tempos de espera afetam negativamente a experiência do usuário. Você deve medir a latência de tarefas e etapas individuais por meio do rastreamento das execuções do agente. Por exemplo, um agente que leva 20 segundos para realizar todas as chamadas ao modelo poderia ser acelerado usando um modelo mais rápido ou executando as chamadas em paralelo.

**Custos:** Qual é o custo por execução do agente? Agentes de IA dependem de chamadas a LLMs cobradas por token ou de APIs externas. O uso frequente de ferramentas ou vários prompts podem aumentar rapidamente os custos. Por exemplo, se um agente chama um LLM cinco vezes para obter uma pequena melhoria de qualidade, é preciso avaliar se o custo se justifica ou se seria possível reduzir o número de chamadas ou usar um modelo mais barato. O monitoramento em tempo real também pode ajudar a identificar picos inesperados (por exemplo, bugs que causam loops excessivos de chamadas à API).

**Erros de requisição:** Quantas requisições do agente falharam? Isso pode incluir erros de API ou falhas em chamadas de ferramentas. Para tornar seu agente mais robusto diante desses problemas em produção, você pode configurar alternativas ou novas tentativas. Por exemplo, se o provedor de LLM A estiver indisponível, você passa a usar o provedor de LLM B como reserva.

**Feedback do usuário:** A implementação de avaliações diretas dos usuários fornece insights valiosos. Elas podem incluir classificações explícitas (👍 positivo/👎 negativo, ⭐ de 1 a 5 estrelas) ou comentários em texto. Feedback negativo recorrente deve servir de alerta, pois é um sinal de que o agente não está funcionando como esperado. 

**Feedback implícito do usuário:** O comportamento dos usuários fornece feedback indireto mesmo sem avaliações explícitas. Isso pode incluir a reformulação imediata de perguntas, consultas repetidas ou cliques em um botão para tentar novamente. Por exemplo, se você observar que os usuários fazem repetidamente a mesma pergunta, isso indica que o agente não está funcionando como esperado.

**Precisão:** Com que frequência o agente produz resultados corretos ou desejáveis? As definições de precisão variam (por exemplo, correção na resolução de problemas, precisão na recuperação de informações e satisfação do usuário). O primeiro passo é definir o que significa sucesso para seu agente. Você pode acompanhar a precisão por meio de verificações automatizadas, pontuações de avaliação ou classificações de conclusão de tarefas. Por exemplo, marcando traces como "bem-sucedidos" ou "malsucedidos". 

**Métricas de avaliação automatizada:** Você também pode configurar avaliações automatizadas. Por exemplo, é possível usar um LLM para pontuar o resultado do agente quanto à sua utilidade e precisão. Há também várias bibliotecas de código aberto que ajudam a avaliar diferentes aspectos do agente. Por exemplo, [RAGAS](https://docs.ragas.io/) para agentes RAG ou [LLM Guard](https://github.com/protectai/llm-guard) para detectar linguagem prejudicial ou injeção de prompt. 

Na prática, uma combinação dessas métricas oferece a melhor visão da saúde de um agente de IA. No [notebook de exemplo](./code_samples/10-expense_claim-demo.ipynb)deste capítulo, mostraremos como essas métricas aparecem em exemplos reais, mas primeiro aprenderemos como funciona um fluxo de avaliação típico.

## Instrumente seu agente

Para coletar dados de rastreamento, você precisará instrumentar seu código. O objetivo é instrumentar o código do agente para emitir traces e métricas que possam ser capturados, processados e visualizados por uma plataforma de observabilidade.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) tornou-se um padrão do setor para observabilidade de LLMs. Ele fornece um conjunto de APIs, SDKs e ferramentas para gerar, coletar e exportar dados de telemetria. 

Existem muitas bibliotecas de instrumentação que envolvem frameworks de agentes existentes e facilitam a exportação de spans do OpenTelemetry para uma ferramenta de observabilidade. O Microsoft Agent Framework integra-se nativamente ao OpenTelemetry. A seguir, há um exemplo de instrumentação de um agente MAF:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

O [notebook de exemplo](./code_samples/10-expense_claim-demo.ipynb) deste capítulo demonstrará como instrumentar seu agente MAF.

**Criação manual de spans:** Embora as bibliotecas de instrumentação forneçam uma boa base, muitas vezes são necessárias informações mais detalhadas ou personalizadas. Você pode criar spans manualmente para adicionar lógica personalizada da aplicação. Mais importante ainda, esses spans podem enriquecer spans criados automática ou manualmente com atributos personalizados (também conhecidos como tags ou metadados). Esses atributos podem incluir dados específicos do negócio, cálculos intermediários ou qualquer contexto útil para depuração ou análise, como `user_id`, `session_id`, ou `model_version`.

Exemplo de criação manual de traces e spans com o [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Avaliação de agentes

A observabilidade nos fornece métricas, mas a avaliação é o processo de analisar esses dados (e realizar testes) para determinar o desempenho de um agente de IA e como ele pode ser melhorado. Em outras palavras, depois de obter esses traces e métricas, como usá-los para avaliar o agente e tomar decisões? 

A avaliação regular é importante porque agentes de IA frequentemente não são determinísticos e podem evoluir (por meio de atualizações ou mudanças no comportamento do modelo) – sem avaliação, você não saberia se seu “agente inteligente” está realmente desempenhando bem sua função ou se sofreu uma regressão.

Há duas categorias de avaliação de agentes de IA: **avaliação online** e **avaliação offline**. Ambas são valiosas e se complementam. Geralmente começamos pela avaliação offline, pois ela é a etapa mínima necessária antes da implantação de qualquer agente.

### Avaliação offline

![Itens de conjunto de dados no Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Consiste em avaliar o agente em um ambiente controlado, normalmente usando conjuntos de dados de teste, e não consultas reais de usuários. Você usa conjuntos de dados selecionados para os quais conhece o resultado esperado ou o comportamento correto e executa seu agente com esses dados. 

Por exemplo, se você criou um agente para resolver problemas matemáticos descritos em texto, poderia ter um [conjunto de dados de teste](https://huggingface.co/datasets/openai/gsm8k) com 100 problemas cujas respostas são conhecidas. A avaliação offline costuma ser feita durante o desenvolvimento (e pode fazer parte de pipelines de CI/CD) para verificar melhorias ou prevenir regressões. A vantagem é que ela é **repetível e permite obter métricas claras de precisão, já que você tem os resultados de referência**. Você também pode simular consultas de usuários e comparar as respostas do agente com respostas ideais ou usar métricas automatizadas, conforme descrito acima. 

O principal desafio da avaliação offline é garantir que seu conjunto de dados de teste seja abrangente e continue relevante: o agente pode ter bom desempenho em um conjunto fixo de testes, mas encontrar consultas muito diferentes em produção. Portanto, mantenha os conjuntos de teste atualizados com novos casos extremos e exemplos que reflitam cenários reais. É útil combinar pequenos conjuntos de testes rápidos de verificação com conjuntos maiores de avaliação: os pequenos para verificações rápidas e os maiores para métricas de desempenho mais abrangentes.

### Avaliação online 

![Visão geral das métricas de observabilidade](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Refere-se à avaliação do agente em um ambiente real e ativo, ou seja, durante o uso efetivo em produção. A avaliação online envolve monitorar o desempenho do agente em interações reais com usuários e analisar os resultados continuamente. 

Por exemplo, você pode acompanhar taxas de sucesso, pontuações de satisfação dos usuários ou outras métricas no tráfego real. A vantagem da avaliação online é que ela **captura situações que talvez você não antecipe em um ambiente de laboratório** – você pode observar mudanças no comportamento do modelo ao longo do tempo (caso a eficácia do agente diminua à medida que os padrões de entrada mudam) e identificar consultas ou situações inesperadas que não estavam nos dados de teste. Ela fornece uma visão real de como o agente se comporta em uso. 

A avaliação online frequentemente envolve coletar feedback implícito e explícito dos usuários, conforme discutido, e possivelmente executar testes em sombra ou testes A/B (nos quais uma nova versão do agente é executada em paralelo para comparação com a anterior). O desafio é que pode ser difícil obter classificações ou pontuações confiáveis para interações reais – talvez seja necessário depender do feedback dos usuários ou de métricas posteriores (como se o usuário clicou no resultado). 

### Combinando as duas

As avaliações online e offline não são mutuamente exclusivas; elas são altamente complementares. Os insights do monitoramento online (por exemplo, novos tipos de consultas de usuários nos quais o agente tem desempenho ruim) podem ser usados para ampliar e melhorar os conjuntos de dados de teste offline. Por outro lado, agentes que apresentam bom desempenho em testes offline podem ser implantados com mais confiança e monitorados online. 

Na verdade, muitas equipes adotam um ciclo: 

_avaliar offline -> implantar -> monitorar online -> coletar novos casos de falha -> adicionar ao conjunto de dados offline -> refinar o agente -> repetir_.

## Problemas comuns

Ao implantar agentes de IA em produção, você pode encontrar vários desafios. Veja alguns problemas comuns e suas possíveis soluções:

| **Problema**    | **Possível solução**   |
| ------------- | ------------------ |
| O agente de IA não executa tarefas de forma consistente | - Refine o prompt fornecido ao agente de IA; seja claro quanto aos objetivos.<br>- Identifique onde pode ser útil dividir as tarefas em subtarefas e distribuí-las entre vários agentes. |
| O agente de IA entra em loops contínuos  | - Garanta que haja termos e condições de encerramento claros para que o agente saiba quando interromper o processo.<br>- Para tarefas complexas que exigem raciocínio e planejamento, use um modelo maior especializado em tarefas de raciocínio. |
| As chamadas de ferramentas do agente de IA não apresentam bom desempenho   | - Teste e valide o resultado da ferramenta fora do sistema de agentes.<br>- Refine os parâmetros definidos, os prompts e os nomes das ferramentas.  |
| O sistema multiagente não apresenta desempenho consistente | - Refine os prompts fornecidos a cada agente para garantir que sejam específicos e distintos entre si.<br>- Crie um sistema hierárquico usando um agente de roteamento ou controlador para determinar qual é o agente adequado. |

Muitos desses problemas podem ser identificados com mais eficácia quando há observabilidade. Os traces e as métricas discutidos anteriormente ajudam a identificar exatamente onde os problemas ocorrem no fluxo de trabalho do agente, tornando a depuração e a otimização muito mais eficientes.

## Gerenciamento de custos

Veja algumas estratégias para gerenciar os custos de implantação de agentes de IA em produção:

**Usando modelos menores:** Modelos pequenos de linguagem (SLMs) podem ter um bom desempenho em determinados casos de uso com agentes e reduzirão significativamente os custos. Como mencionado anteriormente, criar um sistema de avaliação para determinar e comparar o desempenho em relação a modelos maiores é a melhor maneira de entender o desempenho de um SLM no seu caso de uso. Considere usar SLMs para tarefas mais simples, como classificação de intenção ou extração de parâmetros, e reservar os modelos maiores para raciocínios complexos.

**Usando um modelo roteador:** Uma estratégia semelhante é usar uma diversidade de modelos e tamanhos. Você pode usar um LLM/SLM ou função sem servidor para encaminhar solicitações, com base na complexidade, aos modelos mais adequados. Isso também ajudará a reduzir os custos e, ao mesmo tempo, garantir o desempenho nas tarefas certas. Por exemplo, encaminhe consultas simples para modelos menores e mais rápidos e use modelos grandes e caros somente para tarefas de raciocínio complexo.

**Armazenando respostas em cache:** Identificar solicitações e tarefas comuns e fornecer as respostas antes que elas passem pelo seu sistema agêntico é uma boa maneira de reduzir o volume de solicitações semelhantes. Você pode até implementar um fluxo para identificar o grau de semelhança de uma solicitação com as solicitações armazenadas em cache, usando modelos de IA mais básicos. Essa estratégia pode reduzir significativamente os custos de perguntas frequentes ou fluxos de trabalho comuns.

## Vamos ver como isso funciona na prática

Para executar o [notebook de avaliação do Foundry](./code_samples/10-python-agent-framework.ipynb), conclua a [configuração do curso](../00-course-setup/README.md#verify-your-setup). O avaliador usa a mesma implantação de modelo e não requer um serviço externo de telemetria.

No [notebook de exemplo desta seção](./code_samples/10-expense_claim-demo.ipynb), veremos exemplos de como podemos usar ferramentas de observabilidade para monitorar e avaliar nosso agente.


### Ainda tem dúvidas sobre agentes de IA em produção?

Participe do [Discord do Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conhecer outros alunos, participar de sessões de atendimento e ter suas dúvidas sobre agentes de IA respondidas.

## Pronto para colocar em produção?

Agora você sabe como observar um agente usando rastreamentos, spans e métricas, e como avaliá-lo offline e online. Essas ideias são desenvolvidas em lições posteriores, incluindo a Lição 16, sobre implantação em escala. Para conhecer um curso independente e completo, de ponta a ponta, que reúne práticas de produção em um único agente, explore:

**[Criando agentes de IA do zero à produção](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** foi desenvolvido para ser seguido em ordem, usando um único exemplo: um agente de **integração de desenvolvedores**. Ele conduz esse agente por todo o ciclo de vida:

- **Projetar**, e depois **criar** com o Microsoft Agent Framework.
- **Avaliar** no Microsoft Foundry, aplicando as ideias de avaliação offline e online desta lição.
- **Implantar** como um agente hospedado e prepará-lo para produção: governança, memória, um conjunto de ferramentas via MCP e A2A.

Embora este curso apresente conceitos de produção em várias lições, Zero To Production os reúne em uma jornada completa, de ponta a ponta, com um único agente.

## Lição anterior

[Padrão de design de metacognição](../09-metacognition/README.md)

## Próxima lição

[Protocolos agênticos](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->