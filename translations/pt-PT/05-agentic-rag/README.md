[![RAG Agêntico](../../../translated_images/pt-PT/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Clique na imagem acima para ver o vídeo desta lição)_

# RAG Agêntico

Esta lição apresenta uma visão geral abrangente da Geração Aumentada por Recuperação Agêntica (RAG Agêntico), um paradigma emergente de IA em que os grandes modelos de linguagem (LLMs) planeiam autonomamente os passos seguintes enquanto obtêm informações de fontes externas. Ao contrário dos padrões estáticos de recuperação e leitura, o RAG Agêntico envolve chamadas iterativas ao LLM, intercaladas com chamadas a ferramentas ou funções e resultados estruturados. O sistema avalia os resultados, aperfeiçoa as consultas, invoca ferramentas adicionais, se necessário, e continua este ciclo até alcançar uma solução satisfatória.

## Introdução

Para o [bloco de notas Python](./code_samples/05-python-agent-framework.ipynb), conclua a [configuração do bloco de notas do Foundry](../00-course-setup/README.md#verify-your-setup). A base de conhecimento está na memória: não é necessário um serviço, índice ou chave do Azure AI Search.

Esta lição aborda

- **Compreender o RAG Agêntico:**  Conheça o paradigma emergente de IA em que os grandes modelos de linguagem (LLMs) planeiam autonomamente os passos seguintes enquanto obtêm informações de fontes de dados externas.
- **Compreender o estilo iterativo de criador-verificador:** Compreenda o ciclo de chamadas iterativas ao LLM, intercaladas com chamadas a ferramentas ou funções e resultados estruturados, concebido para melhorar a correção e lidar com consultas malformadas.
- **Explorar aplicações práticas:** Identifique cenários em que o RAG Agêntico se destaca, como ambientes em que a correção é prioritária, interações complexas com bases de dados e fluxos de trabalho prolongados.

## Objetivos de aprendizagem

Depois de concluir esta lição, saberá como/compreenderá:

- **Compreender o RAG Agêntico:** Conheça o paradigma emergente de IA em que os grandes modelos de linguagem (LLMs) planeiam autonomamente os passos seguintes enquanto obtêm informações de fontes de dados externas.
- **Estilo iterativo de criador-verificador:** Compreenda o conceito de um ciclo de chamadas iterativas ao LLM, intercaladas com chamadas a ferramentas ou funções e resultados estruturados, concebido para melhorar a correção e lidar com consultas malformadas.
- **Assumir o processo de raciocínio:** Compreenda a capacidade do sistema para assumir o seu processo de raciocínio, tomando decisões sobre como abordar os problemas sem depender de caminhos predefinidos.
- **Fluxo de trabalho:** Compreenda como um modelo agêntico decide, de forma independente, obter relatórios sobre tendências do mercado, identificar dados de concorrentes, correlacionar métricas internas de vendas, sintetizar resultados e avaliar a estratégia.
- **Ciclos iterativos, integração de ferramentas e memória:** Conheça a dependência do sistema de um padrão de interação cíclico, mantendo o estado e a memória ao longo dos passos para evitar ciclos repetitivos e tomar decisões informadas.
- **Lidar com modos de falha e autocorreção:** Explore os mecanismos robustos de autocorreção do sistema, incluindo a iteração e a repetição de consultas, a utilização de ferramentas de diagnóstico e o recurso à supervisão humana.
- **Limites da agência:** Compreenda as limitações do RAG Agêntico, com foco na autonomia específica do domínio, na dependência da infraestrutura e no respeito pelas salvaguardas.
- **Casos de utilização práticos e valor:** Identifique cenários em que o RAG Agêntico se destaca, como ambientes em que a correção é prioritária, interações complexas com bases de dados e fluxos de trabalho prolongados.
- **Governação, transparência e confiança:** Conheça a importância da governação e da transparência, incluindo o raciocínio explicável, o controlo de enviesamentos e a supervisão humana.

## O que é o RAG Agêntico?

A Geração Aumentada por Recuperação Agêntica (RAG Agêntico) é um paradigma emergente de IA em que os grandes modelos de linguagem (LLMs) planeiam autonomamente os passos seguintes enquanto obtêm informações de fontes externas. Ao contrário dos padrões estáticos de recuperação e leitura, o RAG Agêntico envolve chamadas iterativas ao LLM, intercaladas com chamadas a ferramentas ou funções e resultados estruturados. O sistema avalia os resultados, aperfeiçoa as consultas, invoca ferramentas adicionais, se necessário, e continua este ciclo até alcançar uma solução satisfatória. Este estilo iterativo de «criador-verificador» melhora a correção, lida com consultas malformadas e garante resultados de elevada qualidade.

O sistema assume ativamente o seu processo de raciocínio, reescrevendo consultas sem sucesso, escolhendo diferentes métodos de recuperação e integrando várias ferramentas — como a pesquisa vetorial no Azure AI Search, bases de dados SQL ou APIs personalizadas — antes de finalizar a resposta. A característica que distingue um sistema agêntico é a sua capacidade de assumir o próprio processo de raciocínio. As implementações tradicionais de RAG dependem de caminhos predefinidos, mas um sistema agêntico determina autonomamente a sequência de passos com base na qualidade das informações encontradas.

## Definir a Geração Aumentada por Recuperação Agêntica (RAG Agêntico)

A Geração Aumentada por Recuperação Agêntica (RAG Agêntico) é um paradigma emergente no desenvolvimento de IA em que os LLMs não se limitam a obter informações de fontes de dados externas, mas também planeiam autonomamente os passos seguintes. Ao contrário dos padrões estáticos de recuperação e leitura ou de sequências de instruções cuidadosamente definidas, o RAG Agêntico envolve um ciclo de chamadas iterativas ao LLM, intercaladas com chamadas a ferramentas ou funções e resultados estruturados. Em cada interação, o sistema avalia os resultados obtidos, decide se deve aperfeiçoar as consultas, invoca ferramentas adicionais, se necessário, e continua este ciclo até alcançar uma solução satisfatória.

Este estilo iterativo de «criador-verificador» foi concebido para melhorar a correção, lidar com consultas malformadas a bases de dados estruturadas (por exemplo, NL2SQL) e garantir resultados equilibrados e de elevada qualidade. Em vez de depender exclusivamente de cadeias de instruções cuidadosamente concebidas, o sistema assume ativamente o seu processo de raciocínio. Pode reescrever consultas que falham, escolher diferentes métodos de recuperação e integrar várias ferramentas — como a pesquisa vetorial no Azure AI Search, bases de dados SQL ou APIs personalizadas — antes de finalizar a resposta. Isto elimina a necessidade de estruturas de orquestração excessivamente complexas. Em vez disso, um ciclo relativamente simples de «chamada ao LLM → utilização de ferramenta → chamada ao LLM → …» pode produzir resultados sofisticados e bem fundamentados.

![Ciclo principal do RAG Agêntico](../../../translated_images/pt-PT/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Assumir o processo de raciocínio

A característica que distingue um sistema e o torna «agêntico» é a sua capacidade para assumir o próprio processo de raciocínio. As implementações tradicionais de RAG dependem frequentemente de os humanos definirem previamente um caminho para o modelo: uma cadeia de raciocínio que indica o que deve recuperar e quando.
Mas, quando um sistema é verdadeiramente agêntico, decide internamente como abordar o problema. Não se limita a executar um guião; determina autonomamente a sequência de passos com base na qualidade das informações encontradas.
Por exemplo, se lhe for pedido que crie uma estratégia de lançamento de um produto, não depende exclusivamente de uma instrução que especifique todo o fluxo de trabalho de investigação e tomada de decisões. Em vez disso, o modelo agêntico decide, de forma independente:

1. Obter relatórios atuais sobre tendências do mercado através do Bing Web Grounding
2. Identificar dados relevantes sobre concorrentes através do Azure AI Search.
3.	Correlacionar métricas históricas internas de vendas através do Azure SQL Database.
4. Sintetizar os resultados numa estratégia coesa, orquestrada através do Azure OpenAI Service.
5.	Avaliar a estratégia para detetar lacunas ou inconsistências e, se necessário, iniciar outra ronda de recuperação.
Todos estes passos — aperfeiçoar consultas, escolher fontes e iterar até ficar «satisfeito» com a resposta — são decididos pelo modelo, não definidos previamente por um ser humano.

## Ciclos iterativos, integração de ferramentas e memória

![Arquitetura de integração de ferramentas](../../../translated_images/pt-PT/tool-integration.0f569710b5c17c10.webp)

Um sistema agêntico depende de um padrão de interação cíclico:

- **Chamada inicial:** O objetivo do utilizador (ou seja, a instrução do utilizador) é apresentado ao LLM.
- **Invocação de ferramentas:** Se o modelo identificar informações em falta ou instruções ambíguas, seleciona uma ferramenta ou método de recuperação — como uma consulta a uma base de dados vetorial (por exemplo, uma pesquisa híbrida do Azure AI Search sobre dados privados) ou uma chamada SQL estruturada — para recolher mais contexto.
- **Avaliação e aperfeiçoamento:** Depois de analisar os dados devolvidos, o modelo decide se as informações são suficientes. Caso contrário, aperfeiçoa a consulta, experimenta outra ferramenta ou ajusta a abordagem.
- **Repetir até estar satisfeito:** Este ciclo continua até o modelo determinar que dispõe de clareza e evidências suficientes para fornecer uma resposta final bem fundamentada.
- **Memória e estado:** Como o sistema mantém o estado e a memória ao longo dos passos, pode recordar tentativas anteriores e respetivos resultados, evitando ciclos repetitivos e tomando decisões mais informadas à medida que avança.

Com o tempo, isto cria uma sensação de compreensão progressiva, permitindo ao modelo realizar tarefas complexas com várias etapas sem exigir que uma pessoa intervenha constantemente ou reformule a instrução.

## Lidar com modos de falha e autocorreção

A autonomia do RAG Agêntico também envolve mecanismos robustos de autocorreção. Quando o sistema chega a um impasse — por exemplo, ao recuperar documentos irrelevantes ou ao encontrar consultas malformadas — pode:

- **Iterar e repetir a consulta:** Em vez de devolver respostas de pouco valor, o modelo experimenta novas estratégias de pesquisa, reescreve consultas à base de dados ou analisa conjuntos de dados alternativos.
- **Utilizar ferramentas de diagnóstico:** O sistema pode invocar funções adicionais concebidas para o ajudar a depurar os passos do raciocínio ou a confirmar a correção dos dados recuperados. Ferramentas como o Azure AI Tracing serão importantes para permitir uma observabilidade e monitorização robustas.
- **Recorrer à supervisão humana:** Em cenários de alto risco ou de falhas repetidas, o modelo poderá assinalar a incerteza e pedir orientação humana. Depois de receber feedback corretivo da pessoa, o modelo poderá incorporar essa aprendizagem no futuro.

Esta abordagem iterativa e dinâmica permite ao modelo melhorar continuamente, garantindo que não se trata apenas de um sistema que responde numa única tentativa, mas de um sistema que aprende com os erros cometidos durante uma sessão.

![Mecanismo de autocorreção](../../../translated_images/pt-PT/self-correction.da87f3783b7f174b.webp)

## Limites da agência

Apesar da sua autonomia no âmbito de uma tarefa, o RAG Agêntico não é comparável à Inteligência Artificial Geral. As suas capacidades «agênticas» estão limitadas às ferramentas, fontes de dados e políticas disponibilizadas pelos programadores humanos. Não pode inventar as próprias ferramentas nem ultrapassar os limites do domínio definidos. Em vez disso, destaca-se por orquestrar dinamicamente os recursos disponíveis.
As principais diferenças em relação a formas de IA mais avançadas incluem:

1. **Autonomia específica do domínio:** Os sistemas de RAG Agêntico concentram-se em alcançar objetivos definidos pelo utilizador num domínio conhecido, recorrendo a estratégias como a reescrita de consultas ou a seleção de ferramentas para melhorar os resultados.
2. **Dependência da infraestrutura:** As capacidades do sistema dependem das ferramentas e dos dados integrados pelos programadores. Não pode ultrapassar estes limites sem intervenção humana.
3. **Respeito pelas salvaguardas:** As diretrizes éticas, as regras de conformidade e as políticas empresariais continuam a ser muito importantes. A liberdade do agente está sempre limitada por medidas de segurança e mecanismos de supervisão (esperemos?)

## Casos de utilização práticos e valor

O RAG Agêntico destaca-se em cenários que exigem aperfeiçoamento iterativo e precisão:

1. **Ambientes em que a correção é prioritária:** Em verificações de conformidade, análises regulamentares ou investigação jurídica, o modelo agêntico pode verificar repetidamente os factos, consultar várias fontes e reescrever consultas até produzir uma resposta exaustivamente validada.
2. **Interações complexas com bases de dados:** Ao lidar com dados estruturados cujas consultas podem falhar frequentemente ou necessitar de ajustes, o sistema pode aperfeiçoá-las autonomamente através do Azure SQL ou do Microsoft Fabric OneLake, garantindo que a recuperação final corresponde à intenção do utilizador.
3. **Fluxos de trabalho prolongados:** As sessões mais longas podem evoluir à medida que surgem novas informações. O RAG Agêntico pode incorporar continuamente novos dados e alterar as estratégias à medida que aprende mais sobre o problema.

## Governação, transparência e confiança

À medida que estes sistemas se tornam mais autónomos no seu raciocínio, a governação e a transparência são cruciais:

- **Raciocínio explicável:** O modelo pode fornecer um registo de auditoria das consultas efetuadas, das fontes consultadas e dos passos de raciocínio seguidos para chegar à conclusão. Ferramentas como o Azure AI Content Safety e o Azure AI Tracing / GenAIOps podem ajudar a manter a transparência e a mitigar riscos.
- **Controlo de enviesamentos e recuperação equilibrada:** Os programadores podem ajustar as estratégias de recuperação para garantir que são consideradas fontes de dados equilibradas e representativas, e auditar regularmente os resultados para detetar enviesamentos ou padrões distorcidos, utilizando modelos personalizados destinados a organizações avançadas na área da ciência de dados que utilizam o Azure Machine Learning.
- **Supervisão humana e conformidade:** Nas tarefas sensíveis, a revisão humana continua a ser essencial. O RAG Agêntico não substitui o discernimento humano em decisões de alto risco — complementa-o, disponibilizando opções mais exaustivamente validadas.

É essencial dispor de ferramentas que forneçam um registo claro das ações. Sem elas, pode ser muito difícil depurar um processo com várias etapas. Veja o exemplo seguinte de uma execução de agente da Literal AI (empresa responsável pelo Chainlit):

![Exemplo de execução de agente](../../../translated_images/pt-PT/AgentRunExample.471a94bc40cbdc0c.webp)

## Conclusão

O RAG Agêntico representa uma evolução natural na forma como os sistemas de IA lidam com tarefas complexas e intensivas em dados. Ao adotar um padrão de interação cíclico, selecionar ferramentas autonomamente e aperfeiçoar consultas até alcançar um resultado de elevada qualidade, o sistema vai além do seguimento estático de instruções e torna-se um decisor mais adaptável e consciente do contexto. Embora continue limitado pelas infraestruturas definidas por humanos e pelas diretrizes éticas, estas capacidades agênticas permitem interações de IA mais ricas, dinâmicas e, em última análise, úteis, tanto para empresas como para utilizadores finais.

### Tem mais perguntas sobre o RAG Agêntico?

Junte-se ao [Discord do Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conhecer outros formandos, participar em sessões de esclarecimento e obter respostas às suas perguntas sobre agentes de IA.

## Recursos adicionais

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Implementar a Geração Aumentada por Recuperação (RAG) com o Azure OpenAI Service: saiba como utilizar os seus próprios dados com o Azure OpenAI Service. Este módulo do Microsoft Learn fornece um guia abrangente sobre a implementação de RAG</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Avaliação e observabilidade no Microsoft Foundry</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">O que é o RAG Agêntico | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">RAG Agêntico: um guia completo sobre geração aumentada por recuperação baseada em agentes – Notícias da geração RAG</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">RAG agêntico: potencie o seu RAG com reformulação de consultas e auto-consulta! Livro de receitas de IA de código aberto da Hugging Face</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Adicionar camadas agênticas ao RAG</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">O futuro dos assistentes de conhecimento: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Como criar sistemas de RAG agêntico</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Utilizar o Microsoft Foundry Agent Service para dimensionar os seus agentes de IA</a>

### Artigos académicos

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: Aperfeiçoamento iterativo com feedback próprio</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: Agentes linguísticos com aprendizagem por reforço verbal</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: Os grandes modelos de linguagem podem autocorrigir-se com crítica interativa com ferramentas</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Geração aumentada por recuperação agêntica: uma análise do RAG agêntico</a>

## Testar este agente (opcional)

Depois de aprender a implementar agentes na [Lição 16](../16-deploying-scalable-agents/README.md), pode testar rapidamente o `TravelRAGAgent` desta lição — verificando se as respostas continuam fundamentadas na base de conhecimento — com [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Consulte [`tests/README.md`](../tests/README.md) para saber como o executar.

## Lição anterior

[Padrão de conceção de utilização de ferramentas](../04-tool-use/README.md)

## Lição seguinte

[Criar agentes de IA fiáveis](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->