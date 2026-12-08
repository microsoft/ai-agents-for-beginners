# Agentes de IA em Produção: Observabilidade e Avaliação

[![Agentes de IA em Produção](../../../translated_images/pt-PT/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

À medida que os agentes de IA passam de protótipos experimentais para aplicações do mundo real, torna-se importante compreender o seu comportamento, monitorizar o seu desempenho e avaliar sistematicamente os seus resultados.

## Objetivos de Aprendizagem

Após concluir esta lição, saberá como/compreenderá:
- Conceitos fundamentais de observabilidade e avaliação de agentes
- Técnicas para melhorar o desempenho, os custos e a eficácia dos agentes
- O que avaliar nos seus agentes de IA e como fazê-lo sistematicamente
- Como controlar os custos ao implementar agentes de IA em produção
- Como instrumentar agentes criados com o Microsoft Agent Framework

O objetivo é dotá-lo dos conhecimentos necessários para transformar os seus agentes de «caixa negra» em sistemas transparentes, geríveis e fiáveis.

_**Nota:** É importante implementar agentes de IA seguros e fiáveis. Consulte também a lição [Criar agentes de IA fiáveis](../06-building-trustworthy-agents/README.md)._

## Rastos e spans

As ferramentas de observabilidade, como [Langfuse](https://langfuse.com/) ou [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry), representam geralmente as execuções dos agentes como rastos e spans.

- **Rasto** representa uma tarefa completa do agente, do início ao fim (como processar uma consulta de um utilizador).
- **Spans** são passos individuais dentro do rasto (como chamar um modelo de linguagem ou obter dados).

![Árvore de rastos no Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Sem observabilidade, um agente de IA pode parecer uma «caixa negra» — o seu estado interno e raciocínio são opacos, o que dificulta o diagnóstico de problemas ou a otimização do desempenho. Com observabilidade, os agentes tornam-se «caixas de vidro», oferecendo transparência, essencial para criar confiança e garantir que funcionam como previsto. 

## Porque é que a observabilidade é importante em ambientes de produção

A transição dos agentes de IA para ambientes de produção introduz um novo conjunto de desafios e requisitos. A observabilidade deixou de ser um «extra desejável» para se tornar uma capacidade fundamental:

*   **Depuração e análise da causa-raiz**: Quando um agente falha ou produz um resultado inesperado, as ferramentas de observabilidade fornecem os rastos necessários para identificar a origem do erro. Isto é especialmente importante em agentes complexos, que podem envolver várias chamadas a LLM, interações com ferramentas e lógica condicional.
*   **Gestão da latência e dos custos**: Os agentes de IA dependem frequentemente de LLM e de outras API externas, cuja faturação é feita por token ou por chamada. A observabilidade permite acompanhar estas chamadas com precisão, ajudando a identificar operações demasiado lentas ou dispendiosas. Isto permite às equipas otimizar prompts, selecionar modelos mais eficientes ou redesenhar fluxos de trabalho para gerir os custos operacionais e garantir uma boa experiência do utilizador.
*   **Confiança, segurança e conformidade**: Em muitas aplicações, é importante garantir que os agentes se comportam de forma segura e ética. A observabilidade fornece um registo de auditoria das ações e decisões dos agentes. Este pode ser utilizado para detetar e mitigar problemas como a injeção de prompts, a geração de conteúdo prejudicial ou o tratamento inadequado de informações pessoalmente identificáveis (PII). Por exemplo, pode rever os rastos para compreender por que motivo um agente deu determinada resposta ou utilizou uma ferramenta específica.
*   **Ciclos de melhoria contínua**: Os dados de observabilidade são a base de um processo de desenvolvimento iterativo. Ao monitorizar o desempenho dos agentes no mundo real, as equipas podem identificar áreas a melhorar, recolher dados para o ajuste fino dos modelos e validar o impacto das alterações. Isto cria um ciclo de feedback em que os conhecimentos obtidos na produção através da avaliação em linha informam a experimentação e o aperfeiçoamento fora de linha, conduzindo a um desempenho progressivamente melhor dos agentes.

## Principais métricas a acompanhar

Para monitorizar e compreender o comportamento dos agentes, devem ser acompanhadas várias métricas e sinais. Embora as métricas específicas possam variar consoante a finalidade do agente, algumas são universalmente importantes.

Eis algumas das métricas mais comuns monitorizadas pelas ferramentas de observabilidade:

**Latência:** Com que rapidez responde o agente? Tempos de espera longos afetam negativamente a experiência do utilizador. Deve medir a latência das tarefas e dos passos individuais através do rastreio das execuções dos agentes. Por exemplo, um agente cujas chamadas ao modelo demorem 20 segundos no total poderia ser acelerado através da utilização de um modelo mais rápido ou da execução das chamadas ao modelo em paralelo.

**Custos:** Qual é o custo por execução do agente? Os agentes de IA dependem de chamadas a LLM, faturadas por token, ou de API externas. A utilização frequente de ferramentas ou várias prompts podem aumentar rapidamente os custos. Por exemplo, se um agente chamar um LLM cinco vezes para obter uma melhoria marginal da qualidade, deve avaliar se o custo se justifica ou se poderia reduzir o número de chamadas ou utilizar um modelo mais barato. A monitorização em tempo real também pode ajudar a identificar picos inesperados (por exemplo, erros que causam ciclos excessivos de chamadas à API).

**Erros de pedidos:** Quantos pedidos falharam no agente? Isto pode incluir erros de API ou chamadas a ferramentas que falharam. Para tornar o agente mais robusto face a estes problemas em produção, pode configurar mecanismos alternativos ou novas tentativas. Por exemplo, se o fornecedor A de LLM estiver indisponível, muda para o fornecedor B de LLM como alternativa.

**Feedback dos utilizadores:** A implementação de avaliações diretas dos utilizadores fornece informações valiosas. Estas podem incluir classificações explícitas (👍gosto/👎não gosto, ⭐1-5 estrelas) ou comentários em texto. O feedback negativo consistente deve alertá-lo, pois é um sinal de que o agente não está a funcionar como esperado. 

**Feedback implícito dos utilizadores:** O comportamento dos utilizadores fornece feedback indireto, mesmo sem classificações explícitas. Pode incluir reformulações imediatas de perguntas, consultas repetidas ou cliques num botão para tentar novamente. Por exemplo, se notar que os utilizadores fazem repetidamente a mesma pergunta, é sinal de que o agente não está a funcionar como esperado.

**Precisão:** Com que frequência produz o agente resultados corretos ou desejáveis? As definições de precisão variam (por exemplo, correção na resolução de problemas, precisão na recuperação de informações, satisfação dos utilizadores). O primeiro passo é definir o que significa ter sucesso para o seu agente. Pode acompanhar a precisão através de verificações automatizadas, pontuações de avaliação ou etiquetas de conclusão de tarefas. Por exemplo, marcando os rastos como «bem-sucedidos» ou «falhados». 

**Métricas de avaliação automatizada:** Também pode configurar avaliações automatizadas. Por exemplo, pode utilizar um LLM para classificar o resultado do agente, por exemplo, quanto à sua utilidade, precisão ou falta delas. Existem também várias bibliotecas de código aberto que ajudam a classificar diferentes aspetos do agente. Por exemplo, [RAGAS](https://docs.ragas.io/) para agentes RAG ou [LLM Guard](https://github.com/protectai/llm-guard) para detetar linguagem prejudicial ou injeção de prompts. 

Na prática, uma combinação destas métricas permite avaliar melhor o estado geral de um agente de IA. No [bloco de notas de exemplo](./code_samples/10-expense_claim-demo.ipynb) deste capítulo, mostraremos como estas métricas se apresentam em exemplos reais, mas primeiro aprenderemos como é um fluxo de trabalho de avaliação típico.

## Instrumentar o seu agente

Para recolher dados de rastreio, terá de instrumentar o seu código. O objetivo é instrumentar o código do agente para emitir rastos e métricas que possam ser capturados, processados e visualizados por uma plataforma de observabilidade.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) tornou-se uma norma da indústria para a observabilidade de LLM. Fornece um conjunto de API, SDK e ferramentas para gerar, recolher e exportar dados de telemetria. 

Existem muitas bibliotecas de instrumentação que envolvem estruturas de agentes existentes e facilitam a exportação de spans do OpenTelemetry para uma ferramenta de observabilidade. O Microsoft Agent Framework integra o OpenTelemetry de forma nativa. Segue-se um exemplo de instrumentação de um agente MAF:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

O [bloco de notas de exemplo](./code_samples/10-expense_claim-demo.ipynb) deste capítulo demonstrará como instrumentar o seu agente MAF.

**Criação manual de spans:** Embora as bibliotecas de instrumentação forneçam uma boa base, há frequentemente casos em que são necessárias informações mais detalhadas ou personalizadas. Pode criar spans manualmente para adicionar lógica de aplicação personalizada. Mais importante ainda, estes podem enriquecer os spans criados automaticamente ou manualmente com atributos personalizados (também conhecidos como etiquetas ou metadados). Estes atributos podem incluir dados específicos do negócio, cálculos intermédios ou qualquer contexto que possa ser útil para depuração ou análise, como `user_id`, `session_id` ou `model_version`.

Exemplo de criação manual de rastos e spans com o [SDK de Python do Langfuse](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Avaliação de agentes

A observabilidade fornece-nos métricas, mas a avaliação é o processo de analisar esses dados (e realizar testes) para determinar o desempenho de um agente de IA e como pode ser melhorado. Por outras palavras, quando já dispõe desses rastos e métricas, como os utiliza para avaliar o agente e tomar decisões? 

A avaliação regular é importante porque os agentes de IA são frequentemente não determinísticos e podem evoluir (através de atualizações ou da alteração do comportamento dos modelos) — sem avaliação, não saberia se o seu «agente inteligente» está realmente a fazer bem o seu trabalho ou se o seu desempenho regrediu.

Existem duas categorias de avaliação para agentes de IA: **avaliação em linha** e **avaliação fora de linha**. Ambas são valiosas e complementam-se. Normalmente, começamos pela avaliação fora de linha, uma vez que é o passo mínimo necessário antes de implementar qualquer agente.

### Avaliação fora de linha

![Itens do conjunto de dados no Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Isto implica avaliar o agente num ambiente controlado, normalmente utilizando conjuntos de dados de teste, e não consultas reais de utilizadores. Utiliza conjuntos de dados selecionados nos quais conhece o resultado esperado ou o comportamento correto e, em seguida, executa o agente com esses dados. 

Por exemplo, se criou um agente para problemas matemáticos apresentados em texto, poderá ter um [conjunto de dados de teste](https://huggingface.co/datasets/openai/gsm8k) com 100 problemas cujas respostas são conhecidas. A avaliação fora de linha é muitas vezes realizada durante o desenvolvimento (e pode fazer parte de pipelines de CI/CD) para verificar melhorias ou evitar regressões. A vantagem é que é **repetível e permite obter métricas de precisão claras, uma vez que dispõe de valores de referência**. Também poderá simular consultas de utilizadores e comparar as respostas do agente com respostas ideais ou utilizar métricas automatizadas, conforme descrito acima. 

O principal desafio da avaliação fora de linha é garantir que o conjunto de dados de teste é abrangente e se mantém relevante — o agente pode ter um bom desempenho num conjunto de teste fixo, mas encontrar consultas muito diferentes em produção. Por isso, deve manter os conjuntos de teste atualizados com novos casos-limite e exemplos que reflitam cenários do mundo real​. É útil combinar pequenos casos de «teste rápido» com conjuntos de avaliação maiores: conjuntos pequenos para verificações rápidas e conjuntos maiores para métricas de desempenho mais abrangentes​.

### Avaliação em linha 

![Descrição geral das métricas de observabilidade](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Refere-se à avaliação do agente num ambiente real, ou seja, durante a utilização efetiva em produção. A avaliação em linha implica monitorizar continuamente o desempenho do agente em interações reais com os utilizadores e analisar os resultados. 

Por exemplo, poderá acompanhar as taxas de sucesso, os índices de satisfação dos utilizadores ou outras métricas relativas ao tráfego em produção. A vantagem da avaliação em linha é que **capta aspetos que talvez não previsse num ambiente de laboratório** — pode observar a deriva do modelo ao longo do tempo (se a eficácia do agente diminuir à medida que os padrões de entrada se alteram) e detetar consultas ou situações inesperadas que não constavam dos dados de teste​. Fornece uma imagem fiel do comportamento do agente em situações reais. 

A avaliação em linha envolve frequentemente a recolha de feedback implícito e explícito dos utilizadores, conforme referido, e possivelmente a realização de testes em sombra ou testes A/B (em que uma nova versão do agente é executada em paralelo para comparação com a anterior). O desafio é que pode ser difícil obter etiquetas ou pontuações fiáveis para interações em tempo real — poderá ter de recorrer ao feedback dos utilizadores ou a métricas subsequentes (por exemplo, se o utilizador clicou no resultado). 

### Combinar as duas

As avaliações em linha e fora de linha não se excluem mutuamente; são altamente complementares. Os conhecimentos obtidos através da monitorização em linha (por exemplo, novos tipos de consultas dos utilizadores em que o agente tem um desempenho fraco) podem ser utilizados para ampliar e melhorar os conjuntos de dados de teste fora de linha. Por outro lado, os agentes com bom desempenho nos testes fora de linha podem ser implementados com maior confiança e monitorizados em linha. 

Na verdade, muitas equipas adotam um ciclo: 

_avaliar fora de linha -> implementar -> monitorizar em linha -> recolher novos casos de falha -> adicionar ao conjunto de dados fora de linha -> aperfeiçoar o agente -> repetir_.

## Problemas comuns

Ao implementar agentes de IA em produção, poderá encontrar vários desafios. Seguem-se alguns problemas comuns e as respetivas soluções potenciais:

| **Problema**    | **Solução potencial**   |
| ------------- | ------------------ |
| O agente de IA não executa as tarefas de forma consistente | - Aperfeiçoe o prompt fornecido ao agente de IA; defina claramente os objetivos.<br>- Identifique em que situações a divisão das tarefas em subtarefas e o seu tratamento por vários agentes pode ser útil. |
| O agente de IA entra em ciclos contínuos  | - Certifique-se de que existem condições de terminação claras para que o agente saiba quando deve parar o processo.<br>- Para tarefas complexas que exigem raciocínio e planeamento, utilize um modelo maior, especializado em tarefas de raciocínio. |
| As chamadas às ferramentas do agente de IA não têm um bom desempenho   | - Teste e valide os resultados da ferramenta fora do sistema do agente.<br>- Aperfeiçoe os parâmetros definidos, os prompts e os nomes das ferramentas.  |
| O sistema multiagente não tem um desempenho consistente | - Aperfeiçoe os prompts fornecidos a cada agente para garantir que são específicos e distintos entre si.<br>- Crie um sistema hierárquico utilizando um agente de «encaminhamento» ou controlador para determinar qual é o agente adequado. |

Muitos destes problemas podem ser identificados de forma mais eficaz com a observabilidade implementada. Os rastos e as métricas que abordámos anteriormente ajudam a identificar exatamente em que ponto do fluxo de trabalho do agente ocorrem os problemas, tornando a depuração e a otimização muito mais eficientes.

## Gerir os custos

Seguem-se algumas estratégias para gerir os custos da implementação de agentes de IA em produção:

**Utilizar modelos mais pequenos:** Os modelos de linguagem pequenos (SLMs) podem ter um bom desempenho em determinados casos de utilização com agentes e reduzir significativamente os custos. Como referido anteriormente, criar um sistema de avaliação para determinar e comparar o desempenho com o de modelos maiores é a melhor forma de perceber o desempenho de um SLM no seu caso de utilização. Considere utilizar SLMs para tarefas mais simples, como a classificação de intenções ou a extração de parâmetros, reservando os modelos maiores para o raciocínio complexo.

**Utilizar um modelo de encaminhamento:** Uma estratégia semelhante consiste em utilizar uma diversidade de modelos e tamanhos. Pode utilizar um LLM/SLM ou uma função sem servidor para encaminhar pedidos para os modelos mais adequados, com base na complexidade. Isto também ajudará a reduzir os custos e a garantir o desempenho nas tarefas certas. Por exemplo, encaminhe consultas simples para modelos mais pequenos e rápidos e utilize modelos grandes e dispendiosos apenas para tarefas de raciocínio complexo.

**Colocar respostas em cache:** Identificar pedidos e tarefas comuns e fornecer as respostas antes de estes passarem pelo seu sistema com agentes é uma boa forma de reduzir o volume de pedidos semelhantes. Pode até implementar um fluxo para identificar o grau de semelhança entre um pedido e os pedidos em cache, utilizando modelos de IA mais básicos. Esta estratégia pode reduzir significativamente os custos associados a perguntas frequentes ou fluxos de trabalho comuns.

## Vejamos como isto funciona na prática

Para executar o [bloco de notas de avaliação do Foundry](./code_samples/10-python-agent-framework.ipynb), conclua a [configuração do curso](../00-course-setup/README.md#verify-your-setup). O avaliador utiliza a mesma implementação de modelo e não requer um serviço de telemetria externo.

No [bloco de notas de exemplo desta secção](./code_samples/10-expense_claim-demo.ipynb), veremos exemplos de como podemos utilizar ferramentas de observabilidade para monitorizar e avaliar o nosso agente.


### Tem mais perguntas sobre agentes de IA em produção?

Junte-se ao [Discord do Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conhecer outras pessoas em formação, participar em sessões de esclarecimento e obter respostas às suas perguntas sobre agentes de IA.

## Lição anterior

[Padrão de conceção de metacognição](../09-metacognition/README.md)

## Lição seguinte

[Protocolos agentivos](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->