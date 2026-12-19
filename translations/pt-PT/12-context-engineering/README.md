# Engenharia de Contexto para Agentes de IA

[![Engenharia de Contexto](../../../translated_images/pt-PT/lesson-12-thumbnail.ed19c94463e774d4.webp)](https://youtu.be/F5zqRV7gEag)

> _(Clique na imagem acima para ver o vídeo desta lição)_

Compreender a complexidade da aplicação para a qual está a criar um agente de IA é importante para criar um agente fiável. Precisamos de criar agentes de IA que façam uma gestão eficaz da informação para responder a necessidades complexas que vão além da engenharia de prompts.

Nesta lição, veremos o que é a engenharia de contexto e qual o seu papel na criação de agentes de IA.

## Introdução

Esta lição abordará:

• **O que é a engenharia de contexto** e em que difere da engenharia de prompts.

• **Estratégias para uma engenharia de contexto eficaz**, incluindo como escrever, selecionar, comprimir e isolar informação.

• **Falhas comuns de contexto** que podem comprometer o seu agente de IA e como as corrigir.

## Objetivos de aprendizagem

Depois de concluir esta lição, saberá e compreenderá como:

• **Definir a engenharia de contexto** e distingui-la da engenharia de prompts.

• **Identificar os principais componentes do contexto** em aplicações de modelos de linguagem de grande dimensão (LLM) .

• **Aplicar estratégias para escrever, selecionar, comprimir e isolar o contexto** para melhorar o desempenho do agente.

• **Reconhecer falhas comuns de contexto** como envenenamento, distração, confusão e conflito, e implementar técnicas de mitigação.

## O que é a Engenharia de Contexto?

Nos agentes de IA, o contexto é o que orienta o planeamento das ações de um agente de IA. A engenharia de contexto é a prática de garantir que o agente de IA tem a informação certa para concluir a etapa seguinte da tarefa. A janela de contexto tem um tamanho limitado, por isso, enquanto criadores de agentes, precisamos de criar sistemas e processos para gerir a adição, remoção e condensação da informação na janela de contexto.

### Engenharia de Prompts vs. Engenharia de Contexto

A engenharia de prompts centra-se num único conjunto de instruções estáticas para orientar eficazmente os agentes de IA através de um conjunto de regras. A engenharia de contexto consiste em gerir um conjunto dinâmico de informação, incluindo o prompt inicial, para garantir que o agente de IA dispõe do que precisa ao longo do tempo. A ideia principal da engenharia de contexto é tornar este processo repetível e fiável.

### Tipos de contexto

[![Tipos de contexto](../../../translated_images/pt-PT/context-types.fc10b8927ee43f06.webp)](https://youtu.be/F5zqRV7gEag)

É importante lembrar que o contexto não é uma única coisa. A informação de que o agente de IA precisa pode provir de várias fontes diferentes, e cabe-nos garantir que o agente tem acesso a essas fontes:

Os tipos de contexto que um agente de IA poderá ter de gerir incluem:

• **Instruções:** São como as «regras» do agente: prompts, mensagens de sistema, exemplos few-shot (que mostram à IA como fazer algo), e descrições das ferramentas que pode utilizar. É aqui que o foco da engenharia de prompts se combina com a engenharia de contexto.

• **Conhecimento:** Abrange factos, informação obtida de bases de dados ou memórias de longo prazo acumuladas pelo agente. Inclui a integração de um sistema de geração aumentada por recuperação (RAG) caso o agente precise de aceder a diferentes repositórios de conhecimento e bases de dados.

• **Ferramentas:** São as definições de funções externas, APIs e servidores MCP que o agente pode chamar, bem como os comentários (resultados) que obtém ao utilizá-las.

• **Histórico da conversa:** O diálogo em curso com um utilizador. Com o passar do tempo, estas conversas tornam-se mais longas e complexas, ocupando mais espaço na janela de contexto.

• **Preferências do utilizador:** Informação aprendida ao longo do tempo sobre aquilo de que o utilizador gosta ou não gosta. Esta informação pode ser armazenada e consultada ao tomar decisões importantes para ajudar o utilizador.

## Estratégias para uma engenharia de contexto eficaz

### Estratégias de planeamento

[![Boas práticas de engenharia de contexto](../../../translated_images/pt-PT/best-practices.f4170873dc554f58.webp)](https://youtu.be/F5zqRV7gEag)

Uma boa engenharia de contexto começa com um bom planeamento. Eis uma abordagem que o ajudará a começar a pensar em como aplicar o conceito de engenharia de contexto:

1. **Definir resultados claros** - Os resultados das tarefas atribuídas aos agentes de IA devem ser definidos com clareza. Responda à pergunta: «Como será o mundo quando o agente de IA tiver concluído a tarefa?» Por outras palavras, que mudança, informação ou resposta deverá o utilizador obter depois de interagir com o agente de IA?
2. **Mapear o contexto** - Depois de definir os resultados pretendidos para o agente de IA, tem de responder à pergunta: «De que informação precisa o agente de IA para concluir esta tarefa?» Assim, pode começar a mapear onde essa informação poderá ser encontrada.
3. **Criar pipelines de contexto** - Agora que sabe onde está a informação, tem de responder à pergunta: «Como irá o agente obter esta informação?» Isto pode ser feito de várias formas, incluindo através de RAG, da utilização de servidores MCP e de outras ferramentas.

### Estratégias práticas

O planeamento é importante, mas, assim que a informação começa a entrar na janela de contexto do agente, precisamos de estratégias práticas para a gerir:

#### Gerir o contexto

Embora alguma informação seja adicionada automaticamente à janela de contexto, a engenharia de contexto implica assumir um papel mais ativo na gestão dessa informação, o que pode ser feito através de algumas estratégias:

 1. **Bloco de notas do agente**
 Permite que um agente de IA tome notas sobre informação relevante relativa às tarefas em curso e às interações com o utilizador durante uma única sessão. Este bloco deve existir fora da janela de contexto, num ficheiro ou objeto de tempo de execução, que o agente poderá consultar mais tarde durante a sessão, se necessário.

 2. **Memórias**
 Os blocos de notas são úteis para gerir informação fora da janela de contexto de uma única sessão. As memórias permitem aos agentes armazenar e recuperar informação relevante ao longo de várias sessões. Podem incluir resumos, preferências do utilizador e comentários para melhorias futuras.

 3. **Comprimir o contexto**
  Quando a janela de contexto aumenta e se aproxima do limite, podem ser utilizadas técnicas como a sumarização e o corte. Isto inclui manter apenas a informação mais relevante ou remover mensagens mais antigas.
  
 4. **Sistemas multiagente**
  Desenvolver um sistema multiagente é uma forma de engenharia de contexto, pois cada agente tem a sua própria janela de contexto. A forma como esse contexto é partilhado e transmitido a diferentes agentes é outro aspeto a planear ao criar estes sistemas.
  
 5. **Ambientes sandbox**
  Se um agente precisar de executar código ou processar grandes quantidades de informação num documento, o processamento dos resultados pode consumir muitos tokens. Em vez de armazenar tudo isto na janela de contexto, o agente pode utilizar um ambiente sandbox capaz de executar o código, lendo apenas os resultados e outras informações relevantes.
  
 6. **Objetos de estado de tempo de execução**
   Isto faz-se criando contentores de informação para gerir situações em que o agente precisa de aceder a determinada informação. No caso de uma tarefa complexa, isto permitiria ao agente armazenar os resultados de cada etapa da subtarefa, mantendo o contexto ligado apenas a essa subtarefa específica.

#### Inspecionar o contexto

Depois de aplicar uma destas estratégias, vale a pena verificar o que a chamada seguinte ao modelo recebeu realmente. Uma pergunta útil para depuração é:

> O agente carregou demasiado contexto, o contexto errado ou não carregou contexto de que precisava?

Não precisa de registar prompts em bruto, resultados de ferramentas ou conteúdos de memória para responder a essa pergunta. Em produção, prefira pequenos registos de inspeção do contexto que recolham contagens, IDs, hashes e etiquetas de políticas:

- **Seleção:** Registe quantos blocos candidatos, ferramentas ou memórias foram considerados, quantos foram selecionados e que regra ou pontuação fez com que os restantes fossem filtrados.
- **Compressão:** Registe o intervalo de origem ou o ID de rastreio, o ID do resumo, uma estimativa da contagem de tokens antes e depois da compressão e se o conteúdo em bruto foi excluído da chamada seguinte.
- **Isolamento:** Indique que subtarefa foi executada num agente, sessão ou sandbox separado, que resumo limitado foi devolvido e se os resultados volumosos das ferramentas permaneceram fora do contexto do agente principal.
- **Memória e RAG:** Armazene IDs de documentos recuperados, IDs de memórias, pontuações, IDs selecionados e o estado de ocultação de dados, em vez do texto recuperado completo.
- **Segurança e privacidade:** Prefira hashes, IDs, intervalos de tokens e etiquetas de políticas a texto sensível de prompts, argumentos de ferramentas, resultados de ferramentas ou conteúdos de memória do utilizador.

O objetivo não é manter mais contexto. É deixar provas suficientes para que um programador possa perceber que estratégia de contexto foi aplicada e se esta alterou a chamada seguinte ao modelo da forma pretendida.

### Exemplo de engenharia de contexto

Digamos que queremos que um agente de IA **"Me reserve uma viagem a Paris."**

• Um agente simples que utilize apenas engenharia de prompts poderá responder simplesmente: **"Está bem, quando gostaria de ir a Paris?**". Apenas processou a pergunta direta no momento em que o utilizador a fez.

• Um agente que utilize as estratégias de engenharia de contexto abordadas faria muito mais. Antes mesmo de responder, o sistema poderia:

  ◦ **Consultar o seu calendário** para encontrar datas disponíveis (e obter dados em tempo real).

 ◦ **Recordar preferências de viagem anteriores** (da memória de longo prazo) como a companhia aérea preferida, o orçamento ou se prefere voos diretos.

 ◦ **Identificar as ferramentas disponíveis** para reservar voos e hotéis.

- Então, um exemplo de resposta poderia ser: «Olá [Your Name]! Vejo que está livre na primeira semana de outubro. Quer que procure voos diretos para Paris [Preferred Airline] dentro do seu orçamento habitual de [Budget]?». Esta resposta mais rica e contextualizada demonstra o poder da engenharia de contexto.

## Falhas comuns de contexto

### Envenenamento do contexto

**O que é:** Quando uma alucinação (informação falsa gerada pelo LLM) ou um erro entra no contexto e é repetidamente referenciado, levando o agente a perseguir objetivos impossíveis ou a desenvolver estratégias sem sentido.

**O que fazer:** Implementar **validação do contexto** e **quarentena**. Valide a informação antes de a adicionar à memória de longo prazo. Se for detetado um possível envenenamento, inicie novos contextos para impedir que a informação incorreta se propague.

**Exemplo de reserva de viagens:** O seu agente alucina um **voo direto de um pequeno aeroporto local para uma cidade internacional distante** que, na realidade, não tem voos internacionais. Este detalhe sobre um voo inexistente é guardado no contexto. Mais tarde, quando pede ao agente para fazer a reserva, ele continua a tentar encontrar bilhetes para este trajeto impossível, o que dá origem a erros repetidos.

**Solução:** Implemente uma etapa que **valide a existência dos voos e os trajetos através de uma API em tempo real** _antes de_ adicionar o detalhe do voo ao contexto de trabalho do agente. Se a validação falhar, a informação errada é «colocada em quarentena» e deixa de ser utilizada.

### Distração do contexto

**O que é:** Quando o contexto se torna tão extenso que o modelo se concentra demasiado no histórico acumulado, em vez de utilizar aquilo que aprendeu durante o treino, levando a ações repetitivas ou pouco úteis. Os modelos podem começar a cometer erros mesmo antes de a janela de contexto estar cheia.

**O que fazer:** Utilize a **sumarização do contexto**. Comprima periodicamente a informação acumulada em resumos mais curtos, mantendo os detalhes importantes e removendo o histórico redundante. Isto ajuda a «recentrar» a atenção.

**Exemplo de reserva de viagens:** Há muito tempo que tem conversado sobre vários destinos de viagem de sonho, incluindo um relato pormenorizado da sua viagem de mochila às costas, de há dois anos. Quando finalmente pede para **"encontrar um voo barato para** **o próximo mês****,"** o agente fica atolado nos detalhes antigos e irrelevantes e continua a perguntar sobre o equipamento de campismo ou os itinerários anteriores, ignorando o seu pedido atual.

**Solução:** Após um determinado número de interações ou quando o contexto se torna demasiado extenso, o agente deve **resumir as partes mais recentes e relevantes da conversa** — centrando-se nas datas e no destino da viagem atuais — e utilizar esse resumo condensado na chamada seguinte ao LLM, descartando o histórico de conversa menos relevante.

### Confusão do contexto

**O que é:** Quando contexto desnecessário, muitas vezes sob a forma de demasiadas ferramentas disponíveis, leva o modelo a gerar respostas erradas ou a chamar ferramentas irrelevantes. Os modelos mais pequenos são especialmente suscetíveis a este problema.

**O que fazer:** Implemente uma **gestão do conjunto de ferramentas** utilizando técnicas de RAG. Armazene as descrições das ferramentas numa base de dados vetorial e selecione _apenas_ as ferramentas mais relevantes para cada tarefa específica. A investigação mostra que se deve limitar a seleção a menos de 30 ferramentas.

**Exemplo de reserva de viagens:** O seu agente tem acesso a dezenas de ferramentas: `book_flight`, `book_hotel`, `rent_car`, `find_tours`, `currency_converter`, `weather_forecast`, `restaurant_reservations`, etc. Pergunta: **"Qual é a melhor forma de me deslocar em Paris?"** Devido ao grande número de ferramentas, o agente fica confuso e tenta chamar `book_flight` _dentro de_ , ou `rent_car` apesar de preferir os transportes públicos, porque as descrições das ferramentas podem sobrepor-se ou o agente simplesmente não consegue identificar a melhor opção.

**Solução:** Utilize **RAG nas descrições das ferramentas**. Quando pergunta como se deslocar em Paris, o sistema recupera dinamicamente _apenas_ as ferramentas mais relevantes, como `rent_car` ou `public_transport_info` com base na sua pergunta, apresentando ao LLM um conjunto de ferramentas específico e concentrado.

### Conflito de contexto

**O que é:** Quando existe informação contraditória no contexto, levando a raciocínios inconsistentes ou a respostas finais incorretas. Isto acontece muitas vezes quando a informação chega por etapas e as suposições iniciais incorretas permanecem no contexto.

**O que fazer:** Utilize a **poda do contexto** e o **descarregamento**. A poda consiste em remover informação desatualizada ou contraditória à medida que chegam novos detalhes. O descarregamento dá ao modelo um espaço de trabalho separado, um «bloco de notas», para processar informação sem sobrecarregar o contexto principal.

**Exemplo de reserva de viagem:** Inicialmente, diz ao teu agente: **"Quero viajar em classe económica."** Mais tarde, durante a conversa, mudas de ideias e dizes: **"Na verdade, nesta viagem, vamos em classe executiva."** Se ambas as instruções permanecerem no contexto, o agente poderá receber resultados de pesquisa contraditórios ou ficar confuso sobre qual preferência deve priorizar.

**Solução:** Implemente a **poda do contexto**. Quando uma nova instrução contradiz uma anterior, a instrução mais antiga é removida ou explicitamente substituída no contexto. Em alternativa, o agente pode utilizar um **bloco de notas** para reconciliar preferências contraditórias antes de decidir, garantindo que apenas a instrução final e coerente orienta as suas ações.

## Tem mais perguntas sobre engenharia de contexto?

Junte-se ao [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) para conhecer outros formandos, participar em sessões de atendimento e obter respostas às suas perguntas sobre agentes de IA.
## Lição anterior

[Protocolos agênticos](../11-agentic-protocols/README.md)

## Lição seguinte

[Memória para agentes de IA](../13-agent-memory/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->