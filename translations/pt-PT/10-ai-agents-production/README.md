# Agentes de IA em produção: observabilidade e avaliação

[![Agentes de IA em produção](../../../translated_images/pt-PT/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

À medida que os agentes de IA passam de protótipos experimentais para aplicações do mundo real, torna-se importante conseguir compreender o seu comportamento, monitorizar o seu desempenho e avaliar sistematicamente os seus resultados.

## Objetivos de aprendizagem

Após concluir esta lição, saberá/compreender:
- Os conceitos fundamentais de observabilidade e avaliação de agentes
- Técnicas para melhorar o desempenho, os custos e a eficácia dos agentes
- O que avaliar nos seus agentes de IA e como o fazer sistematicamente
- Como controlar os custos ao implementar agentes de IA em produção
- Como instrumentar agentes criados com o Microsoft Agent Framework

O objetivo é dotá-lo dos conhecimentos necessários para transformar os seus agentes de «caixa negra» em sistemas transparentes, geríveis e fiáveis.

_**Nota:** É importante implementar agentes de IA que sejam seguros e fiáveis. Consulte também a lição [Criar agentes de IA fiáveis](../06-building-trustworthy-agents/README.md) sobre este tema._

## Traces e spans

As ferramentas de observabilidade, como [Langfuse](https://langfuse.com/) ou [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) representam normalmente as execuções dos agentes como traces e spans.

- **Trace** representa uma tarefa completa do agente, do início ao fim (como tratar uma consulta de um utilizador).
- **Spans** são passos individuais dentro do trace (como chamar um modelo de linguagem ou obter dados).

![Árvore de traces no Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Sem observabilidade, um agente de IA pode parecer uma «caixa negra»: o seu estado interno e o seu raciocínio são opacos, o que dificulta o diagnóstico de problemas ou a otimização do desempenho. Com observabilidade, os agentes tornam-se «caixas de vidro», oferecendo a transparência essencial para criar confiança e garantir que funcionam como previsto. 

## Porque é importante a observabilidade em ambientes de produção

A transição dos agentes de IA para ambientes de produção introduz um novo conjunto de desafios e requisitos. A observabilidade já não é um «extra desejável», mas sim uma capacidade essencial:

*   **Depuração e análise da causa raiz**: Quando um agente falha ou produz um resultado inesperado, as ferramentas de observabilidade fornecem os traces necessários para identificar a origem do erro. Isto é especialmente importante em agentes complexos, que podem envolver várias chamadas a LLMs, interações com ferramentas e lógica condicional.
*   **Gestão da latência e dos custos**: Os agentes de IA dependem frequentemente de LLMs e de outras API externas, cobradas por token ou por chamada. A observabilidade permite acompanhar estas chamadas com precisão, ajudando a identificar operações demasiado lentas ou dispendiosas. Isto permite às equipas otimizar os prompts, selecionar modelos mais eficientes ou reformular os fluxos de trabalho para gerir os custos operacionais e garantir uma boa experiência do utilizador.
*   **Confiança, segurança e conformidade**: Em muitas aplicações, é importante garantir que os agentes se comportam de forma segura e ética. A observabilidade fornece um registo de auditoria das ações e decisões do agente. Este registo pode ser utilizado para detetar e mitigar problemas como a injeção de prompts, a geração de conteúdos prejudiciais ou o tratamento indevido de informações de identificação pessoal (PII). Por exemplo, pode rever os traces para compreender por que motivo um agente deu determinada resposta ou utilizou uma ferramenta específica.
*   **Ciclos de melhoria contínua**: Os dados de observabilidade são a base de um processo de desenvolvimento iterativo. Ao monitorizar o desempenho dos agentes no mundo real, as equipas podem identificar áreas a melhorar, recolher dados para o ajuste fino dos modelos e validar o impacto das alterações. Isto cria um ciclo de feedback em que os conhecimentos obtidos através da avaliação online em produção orientam a experimentação e o aperfeiçoamento offline, conduzindo a melhorias progressivas no desempenho dos agentes.

## Principais métricas a acompanhar

Para monitorizar e compreender o comportamento dos agentes, devem ser acompanhadas várias métricas e sinais. Embora as métricas específicas possam variar consoante a finalidade do agente, algumas são importantes em todos os casos.

Eis algumas das métricas mais comuns monitorizadas pelas ferramentas de observabilidade:

**Latência:** Com que rapidez responde o agente? Tempos de espera longos afetam negativamente a experiência do utilizador. Deve medir a latência das tarefas e dos passos individuais através do rastreio das execuções dos agentes. Por exemplo, um agente que demora 20 segundos a efetuar todas as chamadas ao modelo pode ser acelerado através da utilização de um modelo mais rápido ou da execução das chamadas em paralelo.

**Custos:** Qual é o custo por execução do agente? Os agentes de IA dependem de chamadas a LLMs, cobradas por token, ou de API externas. A utilização frequente de ferramentas ou de vários prompts pode aumentar rapidamente os custos. Por exemplo, se um agente chamar um LLM cinco vezes para obter uma melhoria marginal da qualidade, deve avaliar se o custo se justifica ou se pode reduzir o número de chamadas ou utilizar um modelo mais económico. A monitorização em tempo real também pode ajudar a identificar aumentos inesperados (por exemplo, erros que provocam ciclos excessivos de chamadas à API).

**Erros nos pedidos:** Em quantos pedidos falhou o agente? Isto pode incluir erros de API ou chamadas a ferramentas que falharam. Para tornar o agente mais robusto face a estas situações em produção, pode configurar alternativas ou novas tentativas. Por exemplo, se o fornecedor de LLM A estiver indisponível, pode mudar para o fornecedor de LLM B como alternativa.

**Feedback dos utilizadores:** A recolha de avaliações diretas dos utilizadores fornece informações valiosas. Estas podem incluir classificações explícitas (👍 polegar para cima/👎 polegar para baixo, ⭐ de 1 a 5 estrelas) ou comentários escritos. Um feedback negativo consistente deve alertá-lo, pois é um sinal de que o agente não está a funcionar como esperado. 

**Feedback implícito dos utilizadores:** O comportamento dos utilizadores fornece feedback indireto, mesmo sem avaliações explícitas. Pode incluir reformulações imediatas das perguntas, consultas repetidas ou cliques num botão de nova tentativa. Por exemplo, se observar que os utilizadores fazem repetidamente a mesma pergunta, isso é um sinal de que o agente não está a funcionar como esperado.

**Precisão:** Com que frequência produz o agente resultados corretos ou desejáveis? A definição de precisão varia (por exemplo, correção na resolução de problemas, precisão na obtenção de informações, satisfação dos utilizadores). O primeiro passo é definir o que significa sucesso para o seu agente. Pode acompanhar a precisão através de verificações automatizadas, pontuações de avaliação ou etiquetas de conclusão de tarefas. Por exemplo, pode marcar os traces como «bem-sucedidos» ou «falhados». 

**Métricas de avaliação automatizada:** Também pode configurar avaliações automatizadas. Por exemplo, pode utilizar um LLM para classificar o resultado do agente, nomeadamente para determinar se é útil, preciso ou não. Existem também várias bibliotecas de código aberto que ajudam a avaliar diferentes aspetos do agente. Por exemplo, [RAGAS](https://docs.ragas.io/) para agentes RAG, ou [LLM Guard](https://github.com/protectai/llm-guard) para detetar linguagem prejudicial ou injeção de prompts. 

Na prática, a combinação destas métricas proporciona a melhor cobertura do estado de um agente de IA. Neste capítulo, o [bloco de notas de exemplo](./code_samples/10-expense_claim-demo.ipynb)mostraremos como estas métricas se apresentam em exemplos reais, mas primeiro vamos aprender como é um fluxo de trabalho de avaliação típico.

## Instrumente o seu agente

Para recolher dados de rastreio, terá de instrumentar o seu código. O objetivo é instrumentar o código do agente para emitir traces e métricas que possam ser capturados, processados e visualizados por uma plataforma de observabilidade.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) tornou-se uma norma da indústria para a observabilidade de LLMs. Fornece um conjunto de API, SDK e ferramentas para gerar, recolher e exportar dados de telemetria. 

Existem muitas bibliotecas de instrumentação que envolvem estruturas de agentes existentes e facilitam a exportação de spans do OpenTelemetry para uma ferramenta de observabilidade. O Microsoft Agent Framework integra nativamente o OpenTelemetry. Segue-se um exemplo de instrumentação de um agente MAF:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

O [bloco de notas de exemplo](./code_samples/10-expense_claim-demo.ipynb) deste capítulo demonstrará como instrumentar o seu agente MAF.

**Criação manual de spans:** Embora as bibliotecas de instrumentação forneçam uma boa base, há frequentemente situações em que são necessárias informações mais detalhadas ou personalizadas. Pode criar spans manualmente para acrescentar lógica de aplicação personalizada. Mais importante ainda, estes podem enriquecer spans criados automaticamente ou manualmente com atributos personalizados (também conhecidos como etiquetas ou metadados). Estes atributos podem incluir dados específicos da empresa, cálculos intermédios ou qualquer contexto que possa ser útil para a depuração ou análise, como `user_id`, `session_id`, ou `model_version`.

Exemplo de criação manual de traces e spans com o [SDK de Python do Langfuse](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Avaliação de agentes

A observabilidade fornece-nos métricas, mas a avaliação é o processo de análise desses dados (e de realização de testes) para determinar o desempenho de um agente de IA e como pode ser melhorado. Por outras palavras, depois de obter traces e métricas, como os utiliza para avaliar o agente e tomar decisões? 

A avaliação regular é importante porque os agentes de IA são frequentemente não determinísticos e podem evoluir (através de atualizações ou da alteração do comportamento do modelo) – sem avaliação, não saberia se o seu «agente inteligente» está realmente a cumprir bem a sua função ou se o seu desempenho se degradou.

Existem duas categorias de avaliação de agentes de IA: **avaliação online** e **avaliação offline**. Ambas são valiosas e complementam-se. Normalmente, começamos pela avaliação offline, uma vez que é o passo mínimo necessário antes de implementar qualquer agente.

### Avaliação offline

![Itens do conjunto de dados no Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Esta avaliação do agente é realizada num ambiente controlado, normalmente com conjuntos de dados de teste e não com consultas de utilizadores em tempo real. Utiliza conjuntos de dados selecionados, para os quais conhece o resultado esperado ou o comportamento correto, e executa o agente com esses dados. 

Por exemplo, se criou um agente para resolver problemas matemáticos descritos em texto, poderá ter um [conjunto de dados de teste](https://huggingface.co/datasets/openai/gsm8k) com 100 problemas cujas respostas são conhecidas. A avaliação offline é frequentemente realizada durante o desenvolvimento (e pode fazer parte dos pipelines de CI/CD) para verificar melhorias ou prevenir regressões. A vantagem é ser **repetível e permitir obter métricas de precisão claras, uma vez que dispõe de valores de referência**. Também pode simular consultas de utilizadores e comparar as respostas do agente com respostas ideais, ou utilizar métricas automatizadas, conforme descrito acima. 

O principal desafio da avaliação offline é garantir que o conjunto de dados de teste é abrangente e continua a ser relevante: o agente pode ter um bom desempenho num conjunto de teste fixo, mas encontrar consultas muito diferentes em produção. Por isso, deve manter os conjuntos de teste atualizados com novos casos-limite e exemplos que reflitam situações do mundo real. É útil combinar pequenos casos de «teste rápido» com conjuntos de avaliação maiores: os conjuntos pequenos permitem verificações rápidas e os maiores fornecem métricas de desempenho mais abrangentes.

### Avaliação online 

![Síntese das métricas de observabilidade](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Refere-se à avaliação do agente num ambiente real, ou seja, durante a utilização efetiva em produção. A avaliação online consiste em monitorizar o desempenho do agente nas interações reais com os utilizadores e analisar continuamente os resultados. 

Por exemplo, pode acompanhar as taxas de sucesso, as pontuações de satisfação dos utilizadores ou outras métricas relativas ao tráfego em produção. A vantagem da avaliação online é que **capta aspetos que talvez não previsse num ambiente de laboratório** – pode observar a deriva do modelo ao longo do tempo (se a eficácia do agente diminuir à medida que os padrões de entrada se alteram) e detetar consultas ou situações inesperadas que não estavam incluídas nos dados de teste. Proporciona uma visão real de como o agente se comporta no mundo real. 

A avaliação online envolve frequentemente a recolha de feedback implícito e explícito dos utilizadores, conforme referido, e pode também incluir testes em modo sombra ou testes A/B (em que uma nova versão do agente é executada em paralelo para ser comparada com a versão anterior). O desafio é que pode ser difícil obter etiquetas ou pontuações fiáveis para interações em tempo real: poderá ter de recorrer ao feedback dos utilizadores ou a métricas posteriores (como, por exemplo, se o utilizador clicou no resultado). 

### Combinar as duas

As avaliações online e offline não são mutuamente exclusivas; são altamente complementares. As informações obtidas através da monitorização online (por exemplo, novos tipos de consultas dos utilizadores em que o agente tem um desempenho fraco) podem ser utilizadas para complementar e melhorar os conjuntos de dados de teste offline. Por outro lado, os agentes que têm um bom desempenho nos testes offline podem ser implementados com maior confiança e monitorizados online. 

De facto, muitas equipas adotam um ciclo: 

_avaliar offline -> implementar -> monitorizar online -> recolher novos casos de falha -> adicionar ao conjunto de dados offline -> aperfeiçoar o agente -> repetir_.

## Problemas comuns

Ao implementar agentes de IA em produção, poderá encontrar vários desafios. Seguem-se alguns problemas comuns e as respetivas soluções potenciais:

| **Problema**    | **Solução potencial**   |
| ------------- | ------------------ |
| O agente de IA não executa tarefas de forma consistente | - Aperfeiçoe o prompt fornecido ao agente de IA; defina claramente os objetivos.<br>- Identifique se a divisão das tarefas em subtarefas e a sua execução por vários agentes poderá ser útil. |
| O agente de IA entra em ciclos contínuos  | - Certifique-se de que define claramente as condições de término, para que o agente saiba quando deve parar o processo.<br>- Para tarefas complexas que exigem raciocínio e planeamento, utilize um modelo de maiores dimensões especializado em tarefas de raciocínio. |
| As chamadas às ferramentas do agente de IA não têm um bom desempenho   | - Teste e valide o resultado da ferramenta fora do sistema do agente.<br>- Aperfeiçoe os parâmetros definidos, os prompts e os nomes das ferramentas.  |
| O sistema multiagente não tem um desempenho consistente | - Aperfeiçoe os prompts fornecidos a cada agente, garantindo que são específicos e distintos entre si.<br>- Crie um sistema hierárquico utilizando um agente de «encaminhamento» ou controlador para determinar qual é o agente adequado. |

Muitos destes problemas podem ser identificados mais eficazmente com a observabilidade implementada. Os traces e as métricas que abordámos anteriormente ajudam a identificar exatamente em que ponto do fluxo de trabalho do agente ocorrem os problemas, tornando a depuração e a otimização muito mais eficientes.

## Gestão dos custos

Seguem-se algumas estratégias para gerir os custos da implementação de agentes de IA em produção:

**Utilizar modelos mais pequenos:** Modelos de linguagem pequenos (SLMs) podem ter um bom desempenho em determinados casos de utilização de agentes e reduzir significativamente os custos. Como referido anteriormente, criar um sistema de avaliação para determinar e comparar o desempenho com o de modelos maiores é a melhor forma de compreender o desempenho de um SLM no seu caso de utilização. Considere utilizar SLMs para tarefas mais simples, como a classificação de intenções ou a extração de parâmetros, reservando os modelos maiores para raciocínios complexos.

**Utilizar um modelo de encaminhamento:** Uma estratégia semelhante consiste em utilizar uma diversidade de modelos e tamanhos. Pode utilizar um LLM/SLM ou uma função sem servidor para encaminhar pedidos com base na complexidade para os modelos mais adequados. Isto também ajudará a reduzir os custos e a garantir o desempenho nas tarefas certas. Por exemplo, encaminhe consultas simples para modelos mais pequenos e rápidos e utilize apenas modelos grandes e dispendiosos para tarefas de raciocínio complexas.

**Armazenar respostas em cache:** Identificar pedidos e tarefas comuns e fornecer as respostas antes de passarem pelo seu sistema de agentes é uma boa forma de reduzir o volume de pedidos semelhantes. Pode até implementar um fluxo para identificar o grau de semelhança entre um pedido e os pedidos em cache, utilizando modelos de IA mais básicos. Esta estratégia pode reduzir significativamente os custos associados a perguntas frequentes ou fluxos de trabalho comuns.

## Vejamos como isto funciona na prática

Para executar o [notebook de avaliação do Foundry](./code_samples/10-python-agent-framework.ipynb), conclua a [configuração do curso](../00-course-setup/README.md#verify-your-setup). O avaliador utiliza a mesma implementação de modelo e não necessita de um serviço de telemetria externo.

No [notebook de exemplo desta secção](./code_samples/10-expense_claim-demo.ipynb), veremos exemplos de como podemos utilizar ferramentas de observabilidade para monitorizar e avaliar o nosso agente.


### Ainda tem dúvidas sobre agentes de IA em produção?

Junte-se ao [Discord do Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conhecer outros formandos, participar em sessões de esclarecimento e obter respostas às suas perguntas sobre agentes de IA.

## Pronto para implementar?

Agora já sabe como observar um agente com traces, spans e métricas, e como avaliá-lo offline e online. Estas ideias são desenvolvidas em lições posteriores, incluindo a Lição 16, sobre implementação em grande escala. Para um curso independente e completo, que reúne as práticas de produção num único agente, consulte:

**[Construir agentes de IA do zero até à produção](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** foi concebido para ser seguido por ordem, utilizando um exemplo: um agente de **integração de programadores**. Leva esse agente ao longo de todo o ciclo de vida:

- **Conceção**, e, em seguida, **desenvolvimento** com o Microsoft Agent Framework.
- **Avaliação** no Microsoft Foundry, aplicando as ideias de avaliação offline e online desta lição.
- **Implementação** como agente alojado e prepará-lo para produção: governação, memória, um conjunto de ferramentas através de MCP e A2A.

Embora este curso introduza conceitos de produção em várias lições, Zero To Production reúne-os numa jornada completa com um único agente.

## Lição anterior

[Padrão de conceção de metacognição](../09-metacognition/README.md)

## Lição seguinte

[Protocolos de agentes](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->