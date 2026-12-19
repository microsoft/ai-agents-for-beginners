[![RAG agêntico](../../../translated_images/pt-BR/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Clique na imagem acima para assistir ao vídeo desta lição)_

# RAG agêntico

Esta lição apresenta uma visão abrangente da geração aumentada por recuperação agêntica (RAG agêntico), um paradigma emergente de IA no qual os grandes modelos de linguagem (LLMs) planejam autonomamente as próximas etapas enquanto buscam informações em fontes externas. Diferentemente dos padrões estáticos de recuperação e leitura, o RAG agêntico envolve chamadas iterativas ao LLM, intercaladas com chamadas de ferramentas ou funções e saídas estruturadas. O sistema avalia os resultados, refina as consultas, invoca ferramentas adicionais quando necessário e continua esse ciclo até alcançar uma solução satisfatória.

## Introdução

Para o [notebook do Python](./code_samples/05-python-agent-framework.ipynb), conclua a [configuração do notebook do Foundry](../00-course-setup/README.md#verify-your-setup). A base de conhecimento está na memória: não é necessário ter um serviço, índice ou chave do Azure AI Search.

Esta lição abordará

- **Entender o RAG agêntico:**  Conhecer o paradigma emergente de IA no qual os grandes modelos de linguagem (LLMs) planejam autonomamente as próximas etapas enquanto buscam informações em fontes de dados externas.
- **Compreender o estilo iterativo criador-verificador:** Entender o ciclo de chamadas iterativas ao LLM, intercaladas com chamadas de ferramentas ou funções e saídas estruturadas, projetado para melhorar a correção e lidar com consultas malformadas.
- **Explorar aplicações práticas:** Identificar situações em que o RAG agêntico se destaca, como ambientes que priorizam a correção, interações complexas com bancos de dados e fluxos de trabalho prolongados.

## Objetivos de aprendizagem

Ao concluir esta lição, você saberá como/entender:

- **Entender o RAG agêntico:** Conhecer o paradigma emergente de IA no qual os grandes modelos de linguagem (LLMs) planejam autonomamente as próximas etapas enquanto buscam informações em fontes de dados externas.
- **Estilo iterativo criador-verificador:** Compreender o conceito de um ciclo de chamadas iterativas ao LLM, intercaladas com chamadas de ferramentas ou funções e saídas estruturadas, projetado para melhorar a correção e lidar com consultas malformadas.
- **Assumir o processo de raciocínio:** Compreender a capacidade do sistema de assumir o próprio processo de raciocínio, tomando decisões sobre como abordar problemas sem depender de caminhos predefinidos.
- **Fluxo de trabalho:** Entender como um modelo agêntico decide de forma independente buscar relatórios de tendências de mercado, identificar dados de concorrentes, correlacionar métricas internas de vendas, sintetizar descobertas e avaliar a estratégia.
- **Ciclos iterativos, integração de ferramentas e memória:** Aprender sobre a dependência do sistema de um padrão de interação em ciclos, mantendo estado e memória ao longo das etapas para evitar ciclos repetitivos e tomar decisões embasadas.
- **Lidar com modos de falha e autocorreção:** Explorar os mecanismos robustos de autocorreção do sistema, incluindo a iteração e a realização de novas consultas, o uso de ferramentas de diagnóstico e o recurso à supervisão humana.
- **Limites da autonomia:** Entender as limitações do RAG agêntico, com foco na autonomia específica do domínio, na dependência da infraestrutura e no respeito às proteções.
- **Casos de uso práticos e valor:** Identificar situações em que o RAG agêntico se destaca, como ambientes que priorizam a correção, interações complexas com bancos de dados e fluxos de trabalho prolongados.
- **Governança, transparência e confiança:** Aprender sobre a importância da governança e da transparência, incluindo raciocínio explicável, controle de vieses e supervisão humana.

## O que é RAG agêntico?

Geração aumentada por recuperação agêntica (RAG agêntico) é um paradigma emergente de IA no qual os grandes modelos de linguagem (LLMs) planejam autonomamente as próximas etapas enquanto buscam informações em fontes externas. Diferentemente dos padrões estáticos de recuperação e leitura, o RAG agêntico envolve chamadas iterativas ao LLM, intercaladas com chamadas de ferramentas ou funções e saídas estruturadas. O sistema avalia os resultados, refina as consultas, invoca ferramentas adicionais quando necessário e continua esse ciclo até alcançar uma solução satisfatória. Esse estilo iterativo de “criador-verificador” melhora a correção, lida com consultas malformadas e garante resultados de alta qualidade.

O sistema assume ativamente o próprio processo de raciocínio, reescrevendo consultas malsucedidas, escolhendo diferentes métodos de recuperação e integrando várias ferramentas — como pesquisa vetorial no Azure AI Search, bancos de dados SQL ou APIs personalizadas — antes de finalizar a resposta. A característica que distingue um sistema agêntico é sua capacidade de assumir o próprio processo de raciocínio. As implementações tradicionais de RAG dependem de caminhos predefinidos, mas um sistema agêntico determina autonomamente a sequência de etapas com base na qualidade das informações encontradas.

## Definição de geração aumentada por recuperação agêntica (RAG agêntico)

Geração aumentada por recuperação agêntica (RAG agêntico) é um paradigma emergente no desenvolvimento de IA, no qual os LLMs não apenas buscam informações em fontes de dados externas, mas também planejam autonomamente as próximas etapas. Diferentemente dos padrões estáticos de recuperação e leitura ou de sequências de prompts cuidadosamente roteirizadas, o RAG agêntico envolve um ciclo de chamadas iterativas ao LLM, intercaladas com chamadas de ferramentas ou funções e saídas estruturadas. A cada etapa, o sistema avalia os resultados obtidos, decide se deve refinar as consultas, invoca ferramentas adicionais quando necessário e continua esse ciclo até alcançar uma solução satisfatória.

Esse estilo iterativo de operação “criador-verificador” foi projetado para melhorar a correção, lidar com consultas malformadas a bancos de dados estruturados (por exemplo, NL2SQL)e garantir resultados equilibrados e de alta qualidade. Em vez de depender exclusivamente de cadeias de prompts cuidadosamente elaboradas, o sistema assume ativamente o próprio processo de raciocínio. Ele pode reescrever consultas que falharam, escolher diferentes métodos de recuperação e integrar várias ferramentas — como pesquisa vetorial no Azure AI Search, bancos de dados SQL ou APIs personalizadas — antes de finalizar a resposta. Isso elimina a necessidade de estruturas de orquestração excessivamente complexas. Em vez disso, um ciclo relativamente simples de “chamada ao LLM → uso de ferramenta → chamada ao LLM → …” pode gerar resultados sofisticados e bem fundamentados.

![Ciclo principal do RAG agêntico](../../../translated_images/pt-BR/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Assumir o processo de raciocínio

A característica que distingue um sistema “agêntico” é sua capacidade de assumir o próprio processo de raciocínio. As implementações tradicionais de RAG muitas vezes dependem de pessoas para predefinir um caminho para o modelo: uma cadeia de raciocínio que especifica o que recuperar e quando.
Mas, quando um sistema é verdadeiramente agêntico, ele decide internamente como abordar o problema. Não está apenas executando um roteiro; está determinando autonomamente a sequência de etapas com base na qualidade das informações que encontra.
Por exemplo, se receber a solicitação de criar uma estratégia de lançamento de produto, ele não dependerá apenas de um prompt que especifique todo o fluxo de trabalho de pesquisa e tomada de decisões. Em vez disso, o modelo agêntico decide de forma independente:

1. Buscar relatórios atuais de tendências de mercado usando o Bing Web Grounding
2. Identificar dados relevantes de concorrentes usando o Azure AI Search.
3.	Correlacionar métricas históricas internas de vendas usando o Azure SQL Database.
4. Sintetizar as descobertas em uma estratégia coesa orquestrada pelo Azure OpenAI Service.
5.	Avaliar a estratégia em busca de lacunas ou inconsistências, iniciando outra rodada de recuperação, se necessário.
Todas essas etapas — refinar consultas, escolher fontes e iterar até ficar “satisfeito” com a resposta — são decididas pelo modelo, não predefinidas por uma pessoa.

## Ciclos iterativos, integração de ferramentas e memória

![Arquitetura de integração de ferramentas](../../../translated_images/pt-BR/tool-integration.0f569710b5c17c10.webp)

Um sistema agêntico depende de um padrão de interação em ciclos:

- **Chamada inicial:** O objetivo do usuário (também chamado de prompt do usuário) é apresentado ao LLM.
- **Invocação de ferramenta:** Se o modelo identificar informações ausentes ou instruções ambíguas, ele selecionará uma ferramenta ou um método de recuperação — como uma consulta a um banco de dados vetorial (por exemplo, pesquisa híbrida do Azure AI Search em dados privados) ou uma chamada SQL estruturada — para reunir mais contexto.
- **Avaliação e refinamento:** Após analisar os dados retornados, o modelo decide se as informações são suficientes. Caso contrário, refina a consulta, tenta outra ferramenta ou ajusta a abordagem.
- **Repetir até estar satisfeito:** Esse ciclo continua até o modelo determinar que tem clareza e evidências suficientes para fornecer uma resposta final bem fundamentada.
- **Memória e estado:** Como o sistema mantém estado e memória ao longo das etapas, ele pode se lembrar de tentativas anteriores e de seus resultados, evitando ciclos repetitivos e tomando decisões mais bem informadas à medida que avança.

Com o tempo, isso cria uma sensação de compreensão crescente, permitindo que o modelo navegue por tarefas complexas e com várias etapas sem exigir que uma pessoa intervenha constantemente ou reformule o prompt.

## Lidar com modos de falha e autocorreção

A autonomia do RAG agêntico também envolve mecanismos robustos de autocorreção. Quando o sistema chega a um impasse — como recuperar documentos irrelevantes ou encontrar consultas malformadas — ele pode:

- **Iterar e fazer novas consultas:** Em vez de retornar respostas de pouco valor, o modelo tenta novas estratégias de pesquisa, reescreve consultas ao banco de dados ou examina conjuntos de dados alternativos.
- **Usar ferramentas de diagnóstico:** O sistema pode invocar funções adicionais projetadas para ajudar a depurar as etapas do raciocínio ou confirmar a correção dos dados recuperados. Ferramentas como o Azure AI Tracing serão importantes para permitir observabilidade e monitoramento robustos.
- **Recorrer à supervisão humana:** Em cenários de alto risco ou com falhas repetidas, o modelo pode sinalizar incerteza e solicitar orientação humana. Depois que a pessoa fornecer feedback corretivo, o modelo poderá incorporar esse aprendizado daqui em diante.

Essa abordagem iterativa e dinâmica permite que o modelo melhore continuamente, garantindo que ele não seja apenas um sistema de tentativa única, mas que aprenda com seus erros durante uma sessão.

![Mecanismo de autocorreção](../../../translated_images/pt-BR/self-correction.da87f3783b7f174b.webp)

## Limites da autonomia

Apesar de sua autonomia dentro de uma tarefa, o RAG agêntico não equivale à inteligência artificial geral. Seus recursos “agênticos” se limitam às ferramentas, fontes de dados e políticas fornecidas por desenvolvedores humanos. Ele não pode inventar as próprias ferramentas nem ultrapassar os limites de domínio estabelecidos. Em vez disso, destaca-se por orquestrar dinamicamente os recursos disponíveis.
As principais diferenças em relação a formas mais avançadas de IA incluem:

1. **Autonomia específica do domínio:** Os sistemas de RAG agêntico se concentram em alcançar objetivos definidos pelo usuário em um domínio conhecido, empregando estratégias como reescrita de consultas ou seleção de ferramentas para melhorar os resultados.
2. **Dependência da infraestrutura:** Os recursos do sistema dependem das ferramentas e dos dados integrados pelos desenvolvedores. Ele não pode ultrapassar esses limites sem intervenção humana.
3. **Respeito às proteções:** Diretrizes éticas, regras de conformidade e políticas empresariais continuam sendo muito importantes. A liberdade do agente é sempre limitada por medidas de segurança e mecanismos de supervisão (pelo menos, esperamos?)

## Casos de uso práticos e valor

O RAG agêntico se destaca em situações que exigem refinamento iterativo e precisão:

1. **Ambientes que priorizam a correção:** Em verificações de conformidade, análises regulatórias ou pesquisas jurídicas, o modelo agêntico pode verificar fatos repetidamente, consultar várias fontes e reescrever consultas até produzir uma resposta rigorosamente validada.
2. **Interações complexas com bancos de dados:** Ao lidar com dados estruturados cujas consultas muitas vezes podem falhar ou precisar de ajustes, o sistema pode refiná-las autonomamente usando o Azure SQL ou o Microsoft Fabric OneLake, garantindo que a recuperação final corresponda à intenção do usuário.
3. **Fluxos de trabalho prolongados:** Sessões mais longas podem evoluir à medida que novas informações surgem. O RAG agêntico pode incorporar continuamente novos dados e mudar de estratégia à medida que aprende mais sobre o problema.

## Governança, transparência e confiança

À medida que esses sistemas se tornam mais autônomos em seu raciocínio, a governança e a transparência são cruciais:

- **Raciocínio explicável:** O modelo pode fornecer um registro de auditoria das consultas realizadas, das fontes consultadas e das etapas de raciocínio seguidas para chegar à conclusão. Ferramentas como o Azure AI Content Safety e o Azure AI Tracing / e o GenAIOps podem ajudar a manter a transparência e mitigar riscos.
- **Controle de vieses e recuperação equilibrada:** Os desenvolvedores podem ajustar as estratégias de recuperação para garantir que sejam consideradas fontes de dados equilibradas e representativas, além de auditar regularmente os resultados para detectar vieses ou padrões distorcidos usando modelos personalizados para organizações avançadas de ciência de dados que utilizam o Azure Machine Learning.
- **Supervisão humana e conformidade:** Em tarefas sensíveis, a revisão humana continua sendo essencial. O RAG agêntico não substitui o julgamento humano em decisões de alto risco: ele o complementa, oferecendo opções mais rigorosamente validadas.

É essencial ter ferramentas que forneçam um registro claro das ações. Sem elas, pode ser muito difícil depurar um processo com várias etapas. Veja o exemplo a seguir da Literal AI (empresa responsável pelo Chainlit) de uma execução de agente:

![Exemplo de AgentRun](../../../translated_images/pt-BR/AgentRunExample.471a94bc40cbdc0c.webp)

## Conclusão

O RAG agêntico representa uma evolução natural na forma como os sistemas de IA lidam com tarefas complexas e intensivas em dados. Ao adotar um padrão de interação em ciclos, selecionar ferramentas autonomamente e refinar consultas até alcançar um resultado de alta qualidade, o sistema vai além do seguimento estático de prompts e se torna um tomador de decisões mais adaptável e atento ao contexto. Embora ainda limitado por infraestruturas definidas por pessoas e diretrizes éticas, esse conjunto de recursos agênticos permite interações de IA mais ricas, dinâmicas e, em última análise, úteis tanto para empresas quanto para usuários finais.

### Tem mais dúvidas sobre RAG agêntico?

Participe do [Discord do Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conhecer outros estudantes, participar de sessões de atendimento e obter respostas às suas dúvidas sobre agentes de IA.

## Recursos adicionais

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Implementar a geração aumentada por recuperação (RAG) com o Azure OpenAI Service: aprenda a usar seus próprios dados com o Azure OpenAI Service. Este módulo do Microsoft Learn oferece um guia abrangente sobre como implementar o RAG</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Avaliação e observabilidade no Microsoft Foundry</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">O que é RAG agêntico | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">RAG agêntico: um guia completo sobre geração aumentada por recuperação baseada em agentes – Notícias sobre geração RAG</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">RAG Agêntico: turbine seu RAG com reformulação de consultas e consulta própria! Cookbook de IA de código aberto do Hugging Face</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Adicionando camadas agênticas ao RAG</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">O futuro dos assistentes de conhecimento: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Como criar sistemas de RAG agêntico</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Usando o Microsoft Foundry Agent Service para escalar seus agentes de IA</a>

### Artigos acadêmicos

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: Refinamento iterativo com autorrevisão</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: Agentes de linguagem com aprendizado por reforço verbal</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: Grandes modelos de linguagem podem se autocorrigir com crítica interativa por meio de ferramentas</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Geração aumentada por recuperação agêntica: uma pesquisa sobre RAG agêntico</a>

## Testando este agente (Opcional)

Depois de aprender a implantar agentes na [Lição 16](../16-deploying-scalable-agents/README.md), você pode fazer um teste de fumaça no agente desta lição `TravelRAGAgent` — verificando se as respostas continuam fundamentadas na base de conhecimento — com [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Consulte [`tests/README.md`](../tests/README.md) para saber como executá-lo.

## Lição anterior

[Padrão de design de uso de ferramentas](../04-tool-use/README.md)

## Próxima lição

[Construindo agentes de IA confiáveis](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->