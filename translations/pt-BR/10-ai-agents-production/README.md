# Agentes de IA em produção: observabilidade e avaliação

[![Agentes de IA em produção](../../../translated_images/pt-BR/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

À medida que os agentes de IA passam de protótipos experimentais para aplicações do mundo real, torna-se importante entender seu comportamento, monitorar seu desempenho e avaliar sistematicamente seus resultados.

## Objetivos de aprendizagem

Depois de concluir esta lição, você saberá como/entenderá:
- Conceitos fundamentais de observabilidade e avaliação de agentes
- Técnicas para melhorar o desempenho, os custos e a eficácia dos agentes
- O que avaliar em seus agentes de IA e como avaliá-los sistematicamente
- Como controlar os custos ao implantar agentes de IA em produção
- Como instrumentar agentes criados com o Microsoft Agent Framework

O objetivo é equipar você com o conhecimento necessário para transformar seus agentes de "caixa-preta" em sistemas transparentes, gerenciáveis e confiáveis.

_**Observação:** É importante implantar agentes de IA seguros e confiáveis. Confira também a lição [Criando agentes de IA confiáveis](../06-building-trustworthy-agents/README.md)._

## Rastreamentos e spans

Ferramentas de observabilidade como [Langfuse](https://langfuse.com/) ou [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) geralmente representam as execuções de agentes como rastreamentos e spans.

- **Rastreamento** representa uma tarefa completa do agente, do início ao fim (como responder a uma consulta do usuário).
- **Spans** são etapas individuais dentro do rastreamento (como chamar um modelo de linguagem ou recuperar dados).

![Árvore de rastreamento no Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- URL da imagem mantida para fins ilustrativos -->

Sem observabilidade, um agente de IA pode parecer uma "caixa-preta" — seu estado interno e raciocínio são opacos, o que dificulta diagnosticar problemas ou otimizar o desempenho. Com observabilidade, os agentes se tornam "caixas de vidro", oferecendo transparência essencial para criar confiança e garantir que funcionem conforme o esperado. 

## Por que a observabilidade é importante em ambientes de produção

A transição de agentes de IA para ambientes de produção introduz um novo conjunto de desafios e requisitos. A observabilidade deixou de ser um "diferencial desejável" e passou a ser um recurso essencial:

*   **Depuração e análise da causa raiz**: Quando um agente falha ou produz um resultado inesperado, as ferramentas de observabilidade fornecem os rastreamentos necessários para identificar a origem do erro. Isso é especialmente importante em agentes complexos que podem envolver várias chamadas a LLMs, interações com ferramentas e lógica condicional.
*   **Gerenciamento de latência e custos**: Os agentes de IA geralmente dependem de LLMs e outras APIs externas que são cobradas por token ou chamada. A observabilidade permite acompanhar essas chamadas com precisão, ajudando a identificar operações excessivamente lentas ou caras. Isso permite que as equipes otimizem prompts, selecionem modelos mais eficientes ou reformulem fluxos de trabalho para gerenciar os custos operacionais e garantir uma boa experiência do usuário.
*   **Confiança, segurança e conformidade**: Em muitos aplicativos, é importante garantir que os agentes se comportem de forma segura e ética. A observabilidade fornece um registro de auditoria das ações e decisões dos agentes. Isso pode ser usado para detectar e mitigar problemas como injeção de prompt, geração de conteúdo prejudicial ou tratamento inadequado de informações de identificação pessoal (PII). Por exemplo, você pode revisar rastreamentos para entender por que um agente forneceu determinada resposta ou usou uma ferramenta específica.
*   **Ciclos de melhoria contínua**: Os dados de observabilidade são a base de um processo de desenvolvimento iterativo. Ao monitorar o desempenho dos agentes no mundo real, as equipes podem identificar áreas para melhoria, coletar dados para ajuste fino de modelos e validar o impacto das mudanças. Isso cria um ciclo de feedback no qual os insights da avaliação online em produção informam a experimentação e o refinamento offline, levando a um desempenho cada vez melhor dos agentes.

## Principais métricas a acompanhar

Para monitorar e entender o comportamento dos agentes, é necessário acompanhar diversas métricas e sinais. Embora as métricas específicas possam variar de acordo com a finalidade do agente, algumas são universalmente importantes.

Estas são algumas das métricas mais comuns monitoradas pelas ferramentas de observabilidade:

**Latência:** Com que rapidez o agente responde? Tempos de espera longos afetam negativamente a experiência do usuário. Você deve medir a latência de tarefas e etapas individuais rastreando as execuções do agente. Por exemplo, um agente que leva 20 segundos em todas as chamadas a modelos pode ser acelerado usando um modelo mais rápido ou executando as chamadas a modelos em paralelo.

**Custos:** Qual é o custo por execução do agente? Os agentes de IA dependem de chamadas a LLMs cobradas por token ou de APIs externas. O uso frequente de ferramentas ou várias solicitações podem aumentar rapidamente os custos. Por exemplo, se um agente chama um LLM cinco vezes para obter uma melhoria marginal na qualidade, você deve avaliar se o custo se justifica ou se poderia reduzir o número de chamadas ou usar um modelo mais barato. O monitoramento em tempo real também pode ajudar a identificar picos inesperados (por exemplo, bugs que causam loops excessivos de chamadas à API).

**Erros de solicitação:** Quantas solicitações o agente não conseguiu processar? Isso pode incluir erros de API ou chamadas a ferramentas que falharam. Para tornar seu agente mais robusto contra esses problemas em produção, você pode configurar mecanismos alternativos ou novas tentativas. Por exemplo, se o provedor de LLM A ficar indisponível, você muda para o provedor de LLM B como alternativa.

**Feedback do usuário:** A implementação de avaliações diretas dos usuários fornece insights valiosos. Isso pode incluir classificações explícitas (👍curtir/👎não curtir, ⭐1-5 estrelas) ou comentários em texto. Feedback negativo consistente deve alertar você, pois é sinal de que o agente não está funcionando como esperado. 

**Feedback implícito do usuário:** O comportamento dos usuários fornece feedback indireto mesmo sem avaliações explícitas. Isso pode incluir reformulação imediata de perguntas, consultas repetidas ou cliques em um botão de tentar novamente. Por exemplo, se você perceber que os usuários fazem repetidamente a mesma pergunta, isso é sinal de que o agente não está funcionando como esperado.

**Precisão:** Com que frequência o agente produz resultados corretos ou desejáveis? As definições de precisão variam (por exemplo, correção na resolução de problemas, precisão na recuperação de informações, satisfação do usuário). O primeiro passo é definir como é o sucesso para o seu agente. Você pode acompanhar a precisão por meio de verificações automatizadas, pontuações de avaliação ou rótulos de conclusão de tarefas. Por exemplo, marcando os rastreamentos como "bem-sucedidos" ou "malsucedidos". 

**Métricas de avaliação automatizada:** Você também pode configurar avaliações automatizadas. Por exemplo, pode usar um LLM para pontuar o resultado do agente, verificando se ele é útil, preciso ou não. Há também várias bibliotecas de código aberto que ajudam a pontuar diferentes aspectos do agente. Por exemplo, [RAGAS](https://docs.ragas.io/) para agentes RAG ou [LLM Guard](https://github.com/protectai/llm-guard) para detectar linguagem prejudicial ou injeção de prompt. 

Na prática, uma combinação dessas métricas oferece a melhor cobertura da saúde de um agente de IA. Neste capítulo, no [notebook de exemplo](./code_samples/10-expense_claim-demo.ipynb), mostraremos como essas métricas aparecem em exemplos reais, mas, primeiro, veremos como é um fluxo de trabalho típico de avaliação.

## Instrumente seu agente

Para coletar dados de rastreamento, você precisará instrumentar seu código. O objetivo é instrumentar o código do agente para emitir rastreamentos e métricas que possam ser capturados, processados e visualizados por uma plataforma de observabilidade.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) tornou-se um padrão do setor para observabilidade de LLMs. Ele fornece um conjunto de APIs, SDKs e ferramentas para gerar, coletar e exportar dados de telemetria. 

Há muitas bibliotecas de instrumentação que envolvem estruturas de agentes existentes e facilitam a exportação de spans do OpenTelemetry para uma ferramenta de observabilidade. O Microsoft Agent Framework integra-se nativamente com o OpenTelemetry. Abaixo está um exemplo de instrumentação de um agente MAF:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

O [notebook de exemplo](./code_samples/10-expense_claim-demo.ipynb) deste capítulo demonstrará como instrumentar seu agente MAF.

**Criação manual de spans:** Embora as bibliotecas de instrumentação forneçam uma boa base, muitas vezes há casos em que são necessárias informações mais detalhadas ou personalizadas. Você pode criar spans manualmente para adicionar lógica de aplicativo personalizada. Mais importante ainda, eles podem enriquecer spans criados automática ou manualmente com atributos personalizados (também conhecidos como tags ou metadados). Esses atributos podem incluir dados específicos do negócio, cálculos intermediários ou qualquer contexto que possa ser útil para depuração ou análise, como `user_id`, `session_id` ou `model_version`.

Exemplo de criação manual de rastreamentos e spans com o [SDK Python do Langfuse](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Avaliação de agentes

A observabilidade nos fornece métricas, mas a avaliação é o processo de analisar esses dados (e realizar testes) para determinar o desempenho de um agente de IA e como ele pode ser aprimorado. Em outras palavras, depois de obter esses rastreamentos e métricas, como usá-los para avaliar o agente e tomar decisões? 

A avaliação regular é importante porque os agentes de IA costumam ser não determinísticos e podem evoluir (por meio de atualizações ou de mudanças no comportamento do modelo) — sem avaliação, você não saberia se seu "agente inteligente" está realmente fazendo bem seu trabalho ou se seu desempenho regrediu.

Há duas categorias de avaliação para agentes de IA: **avaliação online** e **avaliação offline**. Ambas são valiosas e se complementam. Geralmente começamos com a avaliação offline, pois esse é o passo mínimo necessário antes de implantar qualquer agente.

### Avaliação offline

![Itens do conjunto de dados no Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Isso envolve avaliar o agente em um ambiente controlado, geralmente usando conjuntos de dados de teste, e não consultas de usuários ao vivo. Você usa conjuntos de dados selecionados nos quais conhece o resultado esperado ou o comportamento correto e, em seguida, executa o agente neles. 

Por exemplo, se você criou um agente para problemas de matemática em formato de texto, talvez tenha um [conjunto de dados de teste](https://huggingface.co/datasets/openai/gsm8k) com 100 problemas cujas respostas são conhecidas. A avaliação offline costuma ser feita durante o desenvolvimento (e pode fazer parte dos pipelines de CI/CD) para verificar melhorias ou evitar regressões. A vantagem é que ela é **repetível e permite obter métricas claras de precisão, já que você tem as respostas corretas como referência**. Você também pode simular consultas de usuários e comparar as respostas do agente com respostas ideais ou usar métricas automatizadas, conforme descrito acima. 

O principal desafio da avaliação offline é garantir que seu conjunto de dados de teste seja abrangente e continue relevante — o agente pode ter um bom desempenho em um conjunto de teste fixo, mas encontrar consultas muito diferentes em produção. Portanto, você deve manter os conjuntos de teste atualizados com novos casos extremos e exemplos que reflitam situações do mundo real​. Uma combinação de pequenos casos de "teste de fumaça" e conjuntos de avaliação maiores é útil: os conjuntos pequenos servem para verificações rápidas, e os maiores, para métricas de desempenho mais abrangentes​.

### Avaliação online 

![Visão geral das métricas de observabilidade](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Isso se refere à avaliação do agente em um ambiente ativo do mundo real, ou seja, durante o uso real em produção. A avaliação online envolve monitorar o desempenho do agente em interações reais com usuários e analisar continuamente os resultados. 

Por exemplo, você pode acompanhar taxas de sucesso, índices de satisfação do usuário ou outras métricas do tráfego ativo. A vantagem da avaliação online é que ela **captura aspectos que talvez você não previsse em um ambiente de laboratório** — você pode observar a deriva do modelo ao longo do tempo (se a eficácia do agente diminuir à medida que os padrões de entrada mudarem) e identificar consultas ou situações inesperadas que não estavam nos dados de teste​. Ela fornece uma visão real de como o agente se comporta no mundo real. 

A avaliação online geralmente envolve coletar feedback implícito e explícito dos usuários, conforme discutido, e possivelmente executar testes sombra ou testes A/B (nos quais uma nova versão do agente é executada em paralelo para comparação com a versão anterior). O desafio é que pode ser difícil obter rótulos ou pontuações confiáveis para interações ao vivo — talvez seja necessário recorrer ao feedback do usuário ou a métricas posteriores (por exemplo, se o usuário clicou no resultado). 

### Combinando as duas

As avaliações online e offline não são mutuamente exclusivas; elas se complementam muito bem. Os insights do monitoramento online (por exemplo, novos tipos de consultas de usuários nas quais o agente tem um desempenho ruim) podem ser usados para ampliar e melhorar os conjuntos de dados de teste offline. Por outro lado, agentes com bom desempenho nos testes offline podem ser implantados com mais confiança e monitorados online. 

Na verdade, muitas equipes adotam um ciclo: 

_avaliar offline -> implantar -> monitorar online -> coletar novos casos de falha -> adicionar ao conjunto de dados offline -> refinar o agente -> repetir_.

## Problemas comuns

Ao implantar agentes de IA em produção, você pode encontrar vários desafios. Veja alguns problemas comuns e suas possíveis soluções:

| **Problema**    | **Solução possível**   |
| ------------- | ------------------ |
| O agente de IA não executa tarefas de forma consistente | - Refine o prompt fornecido ao agente de IA; seja claro quanto aos objetivos.<br>- Identifique onde dividir as tarefas em subtarefas e delegá-las a vários agentes pode ajudar. |
| O agente de IA entra em loops contínuos  | - Certifique-se de definir claramente as condições de término para que o agente saiba quando interromper o processo.<br>- Para tarefas complexas que exigem raciocínio e planejamento, use um modelo maior, especializado em tarefas de raciocínio. |
| As chamadas de ferramentas do agente de IA não funcionam bem   | - Teste e valide o resultado da ferramenta fora do sistema do agente.<br>- Refine os parâmetros definidos, os prompts e os nomes das ferramentas.  |
| O sistema multiagente não funciona de forma consistente | - Refine os prompts fornecidos a cada agente para garantir que sejam específicos e distintos uns dos outros.<br>- Crie um sistema hierárquico usando um agente de "roteamento" ou controlador para determinar qual agente é o mais adequado. |

Muitos desses problemas podem ser identificados com mais eficiência quando há observabilidade. Os rastreamentos e as métricas discutidos anteriormente ajudam a identificar exatamente em que ponto do fluxo de trabalho do agente ocorrem os problemas, tornando a depuração e a otimização muito mais eficientes.

## Gerenciamento de custos

Estas são algumas estratégias para gerenciar os custos de implantação de agentes de IA em produção:

**Usando modelos menores:** Modelos de Linguagem Pequenos (SLMs) podem ter bom desempenho em determinados casos de uso agênticos e reduzirão significativamente os custos. Como mencionado anteriormente, criar um sistema de avaliação para determinar e comparar o desempenho em relação a modelos maiores é a melhor maneira de entender o desempenho de um SLM no seu caso de uso. Considere usar SLMs para tarefas mais simples, como classificação de intenção ou extração de parâmetros, reservando modelos maiores para raciocínios complexos.

**Usando um modelo roteador:** Uma estratégia semelhante é usar uma diversidade de modelos e tamanhos. Você pode usar um LLM/SLM ou uma função sem servidor para encaminhar solicitações, com base na complexidade, aos modelos mais adequados. Isso também ajudará a reduzir os custos e, ao mesmo tempo, garantir o desempenho nas tarefas certas. Por exemplo, encaminhe consultas simples para modelos menores e mais rápidos e use modelos grandes e caros apenas para tarefas de raciocínio complexo.

**Armazenando respostas em cache:** Identificar solicitações e tarefas comuns e fornecer as respostas antes que elas passem pelo seu sistema agêntico é uma boa maneira de reduzir o volume de solicitações semelhantes. Você pode até implementar um fluxo para identificar o quanto uma solicitação é semelhante às solicitações armazenadas em cache usando modelos de IA mais básicos. Essa estratégia pode reduzir significativamente os custos de perguntas frequentes ou fluxos de trabalho comuns.

## Vamos ver como isso funciona na prática

Para executar o [notebook de avaliação do Foundry](./code_samples/10-python-agent-framework.ipynb), conclua a [configuração do curso](../00-course-setup/README.md#verify-your-setup). O avaliador usa a mesma implantação de modelo e não requer um serviço de telemetria externo.

No [notebook de exemplo desta seção](./code_samples/10-expense_claim-demo.ipynb), veremos exemplos de como podemos usar ferramentas de observabilidade para monitorar e avaliar nosso agente.


### Tem mais perguntas sobre agentes de IA em produção?

Participe do [Discord do Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conhecer outros estudantes, participar de horários de atendimento e obter respostas às suas perguntas sobre agentes de IA.

## Aula anterior

[Padrão de design de metacognição](../09-metacognition/README.md)

## Próxima aula

[Protocolos agênticos](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->