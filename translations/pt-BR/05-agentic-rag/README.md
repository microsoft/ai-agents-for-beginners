[![Agentic RAG](../../../translated_images/pt-BR/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Clique na imagem acima para assistir ao vídeo desta lição)_

# Agentic RAG

Esta lição oferece uma visão geral abrangente da geração aumentada por recuperação agentiva (Agentic RAG), um paradigma emergente de IA em que grandes modelos de linguagem (LLMs) planejam autonomamente suas próximas etapas enquanto buscam informações em fontes externas. Diferentemente dos padrões estáticos de recuperação e leitura, o Agentic RAG envolve chamadas iterativas ao LLM, intercaladas com chamadas de ferramentas ou funções e saídas estruturadas. O sistema avalia os resultados, refina as consultas, invoca ferramentas adicionais se necessário e continua esse ciclo até alcançar uma solução satisfatória.

## Introdução

Para o [notebook Python](./code_samples/05-python-agent-framework.ipynb), conclua a [configuração do notebook do Foundry](../00-course-setup/README.md#verify-your-setup). Sua base de conhecimento está na memória: não é necessário ter um serviço, índice ou chave do Azure AI Search.

Esta lição abordará

- **Entenda o Agentic RAG:** Saiba mais sobre o paradigma emergente de IA em que grandes modelos de linguagem (LLMs) planejam autonomamente suas próximas etapas enquanto buscam informações em fontes de dados externas.
- **Compreenda o estilo iterativo criador-verificador:** Entenda o ciclo de chamadas iterativas ao LLM, intercaladas com chamadas de ferramentas ou funções e saídas estruturadas, projetado para melhorar a correção e lidar com consultas malformadas.
- **Explore aplicações práticas:** Identifique cenários em que o Agentic RAG se destaca, como ambientes que priorizam a correção, interações complexas com bancos de dados e fluxos de trabalho prolongados.

## Objetivos de aprendizagem

Após concluir esta lição, você saberá como/entenderá:

- **Compreender o Agentic RAG:** Saiba mais sobre o paradigma emergente de IA em que grandes modelos de linguagem (LLMs) planejam autonomamente suas próximas etapas enquanto buscam informações em fontes de dados externas.
- **Estilo iterativo criador-verificador:** Compreenda o conceito de um ciclo de chamadas iterativas ao LLM, intercaladas com chamadas de ferramentas ou funções e saídas estruturadas, projetado para melhorar a correção e lidar com consultas malformadas.
- **Assumir o processo de raciocínio:** Compreenda a capacidade do sistema de assumir seu processo de raciocínio, tomando decisões sobre como abordar os problemas sem depender de caminhos predefinidos.
- **Fluxo de trabalho:** Entenda como um modelo agentivo decide de forma independente buscar relatórios de tendências de mercado, identificar dados sobre concorrentes, correlacionar métricas internas de vendas, sintetizar descobertas e avaliar a estratégia.
- **Loops iterativos, integração de ferramentas e memória:** Saiba mais sobre a dependência do sistema de um padrão de interação em loop, mantendo estado e memória entre as etapas para evitar loops repetitivos e tomar decisões bem fundamentadas.
- **Como lidar com modos de falha e autocorreção:** Explore os mecanismos robustos de autocorreção do sistema, incluindo iteração e novas consultas, uso de ferramentas de diagnóstico e recurso à supervisão humana.
- **Limites da agência:** Entenda as limitações do Agentic RAG, com foco na autonomia específica do domínio, na dependência da infraestrutura e no respeito às barreiras de segurança.
- **Casos de uso práticos e valor:** Identifique cenários em que o Agentic RAG se destaca, como ambientes que priorizam a correção, interações complexas com bancos de dados e fluxos de trabalho prolongados.
- **Governança, transparência e confiança:** Saiba mais sobre a importância da governança e da transparência, incluindo raciocínio explicável, controle de vieses e supervisão humana.

## O que é Agentic RAG?

A geração aumentada por recuperação agentiva (Agentic RAG) é um paradigma emergente de IA em que grandes modelos de linguagem (LLMs) planejam autonomamente suas próximas etapas enquanto buscam informações em fontes externas. Diferentemente dos padrões estáticos de recuperação e leitura, o Agentic RAG envolve chamadas iterativas ao LLM, intercaladas com chamadas de ferramentas ou funções e saídas estruturadas. O sistema avalia os resultados, refina as consultas, invoca ferramentas adicionais se necessário e continua esse ciclo até alcançar uma solução satisfatória. Esse estilo iterativo de “criador-verificador” melhora a correção, lida com consultas malformadas e garante resultados de alta qualidade.

O sistema assume ativamente seu processo de raciocínio, reescrevendo consultas que falharam, escolhendo métodos de recuperação diferentes e integrando várias ferramentas — como busca vetorial no Azure AI Search, bancos de dados SQL ou APIs personalizadas — antes de finalizar sua resposta. A característica que distingue um sistema agentivo é sua capacidade de assumir seu processo de raciocínio. As implementações tradicionais de RAG dependem de caminhos predefinidos, mas um sistema agentivo determina autonomamente a sequência de etapas com base na qualidade das informações encontradas.

## Definindo a geração aumentada por recuperação agentiva (Agentic RAG)

A geração aumentada por recuperação agentiva (Agentic RAG) é um paradigma emergente no desenvolvimento de IA em que os LLMs não apenas buscam informações em fontes de dados externas, mas também planejam autonomamente suas próximas etapas. Diferentemente dos padrões estáticos de recuperação e leitura ou de sequências de prompts cuidadosamente roteirizadas, o Agentic RAG envolve um ciclo de chamadas iterativas ao LLM, intercaladas com chamadas de ferramentas ou funções e saídas estruturadas. A cada turno, o sistema avalia os resultados obtidos, decide se deve refinar suas consultas, invoca ferramentas adicionais se necessário e continua esse ciclo até alcançar uma solução satisfatória.

Esse estilo iterativo de operação, “criador-verificador”, foi projetado para melhorar a correção, lidar com consultas malformadas a bancos de dados estruturados (por exemplo, NL2SQL) e garantir resultados equilibrados e de alta qualidade. Em vez de depender apenas de cadeias de prompts cuidadosamente elaboradas, o sistema assume ativamente seu processo de raciocínio. Ele pode reescrever consultas que falharam, escolher métodos de recuperação diferentes e integrar várias ferramentas — como busca vetorial no Azure AI Search, bancos de dados SQL ou APIs personalizadas — antes de finalizar sua resposta. Isso elimina a necessidade de estruturas de orquestração excessivamente complexas. Em vez disso, um loop relativamente simples de “chamada ao LLM → uso de ferramenta → chamada ao LLM → …” pode gerar resultados sofisticados e bem fundamentados.

![Loop principal do Agentic RAG](../../../translated_images/pt-BR/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Assumir o processo de raciocínio

A característica que distingue um sistema “agentivo” é sua capacidade de assumir seu processo de raciocínio. As implementações tradicionais de RAG geralmente dependem de humanos para predefinir um caminho para o modelo: uma cadeia de pensamento que descreve o que recuperar e quando.
Mas, quando um sistema é verdadeiramente agentivo, ele decide internamente como abordar o problema. Ele não está apenas executando um script; está determinando autonomamente a sequência de etapas com base na qualidade das informações encontradas.
Por exemplo, se receber a tarefa de criar uma estratégia de lançamento de produto, ele não dependerá apenas de um prompt que descreva todo o fluxo de trabalho de pesquisa e tomada de decisão. Em vez disso, o modelo agentivo decide de forma independente:

1. Buscar relatórios atuais de tendências de mercado usando o Bing Web Grounding
2. Identificar dados relevantes sobre concorrentes usando o Azure AI Search.
3.	Correlacionar métricas históricas internas de vendas usando o Azure SQL Database.
4. Sintetizar as descobertas em uma estratégia coesa orquestrada pelo Azure OpenAI Service.
5.	Avaliar a estratégia em busca de lacunas ou inconsistências, solicitando outra rodada de recuperação, se necessário.
Todas essas etapas — refinar consultas, escolher fontes, iterar até estar “satisfeito” com a resposta — são decididas pelo modelo, não predefinidas por uma pessoa.

## Loops iterativos, integração de ferramentas e memória

![Arquitetura de integração de ferramentas](../../../translated_images/pt-BR/tool-integration.0f569710b5c17c10.webp)

Um sistema agentivo depende de um padrão de interação em loop:

- **Chamada inicial:** A meta do usuário (ou seja, o prompt do usuário) é apresentada ao LLM.
- **Invocação de ferramenta:** Se o modelo identificar informações ausentes ou instruções ambíguas, ele seleciona uma ferramenta ou método de recuperação — como uma consulta a um banco de dados vetorial (por exemplo, a busca híbrida do Azure AI Search em dados privados) ou uma chamada SQL estruturada — para reunir mais contexto.
- **Avaliação e refinamento:** Após analisar os dados retornados, o modelo decide se as informações são suficientes. Caso contrário, refina a consulta, tenta uma ferramenta diferente ou ajusta sua abordagem.
- **Repetir até estar satisfeito:** Esse ciclo continua até o modelo determinar que tem clareza e evidências suficientes para fornecer uma resposta final bem fundamentada.
- **Memória e estado:** Como o sistema mantém estado e memória entre as etapas, ele pode se lembrar de tentativas anteriores e de seus resultados, evitando loops repetitivos e tomando decisões mais bem fundamentadas à medida que avança.

Com o tempo, isso cria uma sensação de compreensão em evolução, permitindo que o modelo navegue por tarefas complexas de várias etapas sem exigir que uma pessoa intervenha constantemente ou reformule o prompt.

## Como lidar com modos de falha e autocorreção

A autonomia do Agentic RAG também envolve mecanismos robustos de autocorreção. Quando o sistema chega a um impasse — como recuperar documentos irrelevantes ou encontrar consultas malformadas — ele pode:

- **Iterar e fazer novas consultas:** Em vez de retornar respostas de pouco valor, o modelo tenta novas estratégias de busca, reescreve consultas ao banco de dados ou analisa conjuntos de dados alternativos.
- **Usar ferramentas de diagnóstico:** O sistema pode invocar funções adicionais projetadas para ajudar a depurar suas etapas de raciocínio ou confirmar a correção dos dados recuperados. Ferramentas como o Azure AI Tracing serão importantes para permitir observabilidade e monitoramento robustos.
- **Recorrer à supervisão humana:** Em situações de alto risco ou de falhas repetidas, o modelo pode sinalizar incerteza e solicitar orientação humana. Quando a pessoa fornecer feedback corretivo, o modelo poderá incorporar esse aprendizado dali em diante.

Essa abordagem iterativa e dinâmica permite que o modelo melhore continuamente, garantindo que ele não seja apenas um sistema de tentativa única, mas que aprenda com seus erros durante uma determinada sessão.

![Mecanismo de autocorreção](../../../translated_images/pt-BR/self-correction.da87f3783b7f174b.webp)

## Limites da agência

Apesar de sua autonomia dentro de uma tarefa, o Agentic RAG não é equivalente à Inteligência Artificial Geral. Suas capacidades “agentivas” estão limitadas às ferramentas, fontes de dados e políticas fornecidas pelos desenvolvedores humanos. Ele não pode inventar suas próprias ferramentas nem ultrapassar os limites de domínio definidos. Em vez disso, destaca-se por orquestrar dinamicamente os recursos disponíveis.
As principais diferenças em relação a formas mais avançadas de IA incluem:

1. **Autonomia específica do domínio:** Os sistemas Agentic RAG se concentram em alcançar objetivos definidos pelo usuário dentro de um domínio conhecido, usando estratégias como reescrita de consultas ou seleção de ferramentas para melhorar os resultados.
2. **Dependência da infraestrutura:** As capacidades do sistema dependem das ferramentas e dos dados integrados pelos desenvolvedores. Ele não pode ultrapassar esses limites sem intervenção humana.
3. **Respeito às barreiras de segurança:** Diretrizes éticas, regras de conformidade e políticas empresariais continuam sendo muito importantes. A liberdade do agente é sempre restringida por medidas de segurança e mecanismos de supervisão (esperamos?)

## Casos de uso práticos e valor

O Agentic RAG se destaca em cenários que exigem refinamento iterativo e precisão:

1. **Ambientes que priorizam a correção:** Em verificações de conformidade, análises regulatórias ou pesquisas jurídicas, o modelo agentivo pode verificar fatos repetidamente, consultar várias fontes e reescrever consultas até produzir uma resposta minuciosamente verificada.
2. **Interações complexas com bancos de dados:** Ao lidar com dados estruturados cujas consultas podem falhar com frequência ou precisar de ajustes, o sistema pode refinar autonomamente suas consultas usando o Azure SQL ou o Microsoft Fabric OneLake, garantindo que a recuperação final esteja alinhada à intenção do usuário.
3. **Fluxos de trabalho prolongados:** Sessões mais longas podem evoluir à medida que novas informações surgem. O Agentic RAG pode incorporar continuamente novos dados, ajustando as estratégias conforme aprende mais sobre o problema.

## Governança, transparência e confiança

À medida que esses sistemas se tornam mais autônomos em seu raciocínio, a governança e a transparência são cruciais:

- **Raciocínio explicável:** O modelo pode fornecer um registro de auditoria das consultas feitas, das fontes consultadas e das etapas de raciocínio que seguiu para chegar à conclusão. Ferramentas como o Azure AI Content Safety e o Azure AI Tracing / GenAIOps podem ajudar a manter a transparência e mitigar riscos.
- **Controle de vieses e recuperação equilibrada:** Os desenvolvedores podem ajustar as estratégias de recuperação para garantir que fontes de dados equilibradas e representativas sejam consideradas e auditar regularmente os resultados para detectar vieses ou padrões distorcidos usando modelos personalizados para organizações avançadas de ciência de dados que usam o Azure Machine Learning.
- **Supervisão humana e conformidade:** Em tarefas sensíveis, a revisão humana continua sendo essencial. O Agentic RAG não substitui o julgamento humano em decisões de alto risco — ele o complementa, oferecendo opções verificadas de forma mais minuciosa.

É essencial ter ferramentas que forneçam um registro claro das ações. Sem elas, depurar um processo de várias etapas pode ser muito difícil. Veja o exemplo a seguir de uma execução de agente no Literal AI (empresa por trás do Chainlit):

![Exemplo de execução de agente](../../../translated_images/pt-BR/AgentRunExample.471a94bc40cbdc0c.webp)

## Conclusão

O Agentic RAG representa uma evolução natural na forma como os sistemas de IA lidam com tarefas complexas e com uso intensivo de dados. Ao adotar um padrão de interação em loop, selecionar ferramentas autonomamente e refinar consultas até alcançar um resultado de alta qualidade, o sistema vai além de seguir prompts estáticos e se torna um tomador de decisões mais adaptável e ciente do contexto. Embora ainda esteja limitado por infraestruturas definidas por humanos e diretrizes éticas, esses recursos agentivos possibilitam interações com IA mais ricas, dinâmicas e, em última análise, mais úteis para empresas e usuários finais.

### Tem mais dúvidas sobre o Agentic RAG?

Participe do [Discord do Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conhecer outros alunos, participar de horários de atendimento e tirar suas dúvidas sobre agentes de IA.

## Recursos adicionais

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Implemente a geração aumentada por recuperação (RAG) com o Azure OpenAI Service: saiba como usar seus próprios dados com o Azure OpenAI Service. Este módulo do Microsoft Learn oferece um guia abrangente sobre como implementar RAG</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Avaliação e observabilidade no Microsoft Foundry</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">O que é Agentic RAG | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentic RAG: um guia completo sobre geração aumentada por recuperação baseada em agentes – Notícias sobre geração RAG</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">RAG Agêntico: turbina seu RAG com reformulação de consultas e autoquery! Livro de receitas de IA de código aberto da Hugging Face</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Adicionando camadas agênticas ao RAG</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">O futuro dos assistentes de conhecimento: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Como criar sistemas de RAG agêntico</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Usando o Microsoft Foundry Agent Service para escalar seus agentes de IA</a>

### Artigos acadêmicos

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: Refinamento iterativo com feedback próprio</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: Agentes de linguagem com aprendizado por reforço verbal</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: modelos de linguagem grandes podem se autocorrigir com crítica interativa por ferramentas</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Geração aumentada por recuperação agêntica: uma pesquisa sobre RAG agêntico</a>

## Teste rápido deste agente (opcional)

Depois de aprender a implantar agentes na [Lição 16](../16-deploying-scalable-agents/README.md), você pode testar rapidamente o `TravelRAGAgent` desta lição — verificando se as respostas permanecem fundamentadas na base de conhecimento — com [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Consulte [`tests/README.md`](../tests/README.md) para saber como executá-lo.

## Lição anterior

[Padrão de design de uso de ferramentas](../04-tool-use/README.md)

## Próxima lição

[Criando agentes de IA confiáveis](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->