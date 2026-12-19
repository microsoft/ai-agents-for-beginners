# Engenharia de contexto para agentes de IA

[![Engenharia de contexto](../../../translated_images/pt-BR/lesson-12-thumbnail.ed19c94463e774d4.webp)](https://youtu.be/F5zqRV7gEag)

> _(Clique na imagem acima para assistir ao vídeo desta lição)_

Entender a complexidade do aplicativo para o qual você está criando um agente de IA é importante para torná-lo confiável. Precisamos criar agentes de IA que gerenciem informações com eficácia para atender a necessidades complexas que vão além da engenharia de prompts.

Nesta lição, veremos o que é engenharia de contexto e qual é seu papel na criação de agentes de IA.

## Introdução

Esta lição abordará:

• **O que é engenharia de contexto** e por que ela é diferente da engenharia de prompts.

• **Estratégias para uma engenharia de contexto eficaz**, incluindo como escrever, selecionar, comprimir e isolar informações.

• **Falhas comuns de contexto** que podem prejudicar seu agente de IA e como corrigi-las.

## Objetivos de aprendizagem

Após concluir esta lição, você saberá e entenderá como:

• **Definir engenharia de contexto** e diferenciá-la da engenharia de prompts.

• **Identificar os principais componentes do contexto** em aplicativos de modelos de linguagem grandes (LLM) .

• **Aplicar estratégias para escrever, selecionar, comprimir e isolar o contexto** para melhorar o desempenho do agente.

• **Reconhecer falhas comuns de contexto** como envenenamento, distração, confusão e conflito, e implementar técnicas de mitigação.

## O que é engenharia de contexto?

Para agentes de IA, o contexto é o que orienta o planejamento das ações de um agente de IA. Engenharia de contexto é a prática de garantir que o agente de IA tenha as informações certas para concluir a próxima etapa da tarefa. A janela de contexto tem tamanho limitado; portanto, como criadores de agentes, precisamos desenvolver sistemas e processos para gerenciar a inclusão, a remoção e a condensação das informações na janela de contexto.

### Engenharia de prompts vs. engenharia de contexto

A engenharia de prompts se concentra em um único conjunto de instruções estáticas para orientar os agentes de IA com eficácia por meio de um conjunto de regras. A engenharia de contexto consiste em gerenciar um conjunto dinâmico de informações, incluindo o prompt inicial, para garantir que o agente de IA tenha o que precisa ao longo do tempo. A ideia principal da engenharia de contexto é tornar esse processo repetível e confiável.

### Tipos de contexto

[![Tipos de contexto](../../../translated_images/pt-BR/context-types.fc10b8927ee43f06.webp)](https://youtu.be/F5zqRV7gEag)

É importante lembrar que o contexto não é apenas uma coisa. As informações de que o agente de IA precisa podem vir de várias fontes diferentes, e cabe a nós garantir que o agente tenha acesso a elas:

Os tipos de contexto que um agente de IA talvez precise gerenciar incluem:

• **Instruções:** São como as “regras” do agente: prompts, mensagens do sistema, exemplos few-shot (que mostram à IA como fazer algo), além de descrições das ferramentas que ela pode usar. É aqui que o foco da engenharia de prompts se combina com a engenharia de contexto.

• **Conhecimento:** Abrange fatos, informações recuperadas de bancos de dados ou memórias de longo prazo acumuladas pelo agente. Isso inclui a integração de um sistema de geração aumentada por recuperação (RAG) caso o agente precise acessar diferentes repositórios de conhecimento e bancos de dados.

• **Ferramentas:** São definições de funções externas, APIs e servidores MCP que o agente pode chamar, além do feedback (dos resultados) que ele obtém ao usá-los.

• **Histórico da conversa:** O diálogo contínuo com um usuário. Com o passar do tempo, essas conversas ficam mais longas e complexas, ocupando espaço na janela de contexto.

• **Preferências do usuário:** Informações aprendidas ao longo do tempo sobre o que o usuário gosta ou não gosta. Elas podem ser armazenadas e consultadas ao tomar decisões importantes para ajudar o usuário.

## Estratégias para uma engenharia de contexto eficaz

### Estratégias de planejamento

[![Práticas recomendadas de engenharia de contexto](../../../translated_images/pt-BR/best-practices.f4170873dc554f58.webp)](https://youtu.be/F5zqRV7gEag)

Uma boa engenharia de contexto começa com um bom planejamento. Veja uma abordagem que ajudará você a começar a pensar em como aplicar o conceito de engenharia de contexto:

1. **Defina resultados claros** - Os resultados das tarefas atribuídas aos agentes de IA devem ser claramente definidos. Responda à pergunta: “Como será o mundo quando o agente de IA terminar a tarefa?”. Em outras palavras, que mudança, informação ou resposta o usuário deverá obter após interagir com o agente de IA?
2. **Mapeie o contexto** - Depois de definir os resultados esperados do agente de IA, você precisa responder à pergunta: “De quais informações o agente de IA precisa para concluir esta tarefa?”. Assim, você pode começar a mapear onde essas informações podem ser encontradas.
3. **Crie pipelines de contexto** - Agora que você sabe onde estão as informações, precisa responder à pergunta: “Como o agente obterá essas informações?”. Isso pode ser feito de várias maneiras, incluindo RAG, uso de servidores MCP e outras ferramentas.

### Estratégias práticas

O planejamento é importante, mas, quando as informações começam a fluir para a janela de contexto do agente, precisamos de estratégias práticas para gerenciá-las:

#### Gerenciamento do contexto

Embora algumas informações sejam adicionadas automaticamente à janela de contexto, a engenharia de contexto envolve assumir um papel mais ativo no gerenciamento dessas informações, o que pode ser feito com algumas estratégias:

 1. **Bloco de rascunho do agente**
 Isso permite que um agente de IA anote informações relevantes sobre as tarefas atuais e as interações com o usuário durante uma única sessão. Esse recurso deve existir fora da janela de contexto, em um arquivo ou objeto de tempo de execução que o agente possa recuperar posteriormente durante a sessão, se necessário.

 2. **Memórias**
 Os blocos de rascunho são úteis para gerenciar informações fora da janela de contexto de uma única sessão. As memórias permitem que os agentes armazenem e recuperem informações relevantes entre várias sessões. Isso pode incluir resumos, preferências do usuário e feedback para melhorias futuras.

 3. **Comprimir o contexto**
  Quando a janela de contexto cresce e se aproxima do limite, podem ser usadas técnicas como resumo e redução. Isso inclui manter apenas as informações mais relevantes ou remover mensagens antigas.
  
 4. **Sistemas multiagentes**
  Desenvolver um sistema multiagente é uma forma de engenharia de contexto, pois cada agente tem sua própria janela de contexto. Como esse contexto é compartilhado e passado para diferentes agentes é outro aspecto a ser planejado na criação desses sistemas.
  
 5. **Ambientes em sandbox**
  Se um agente precisar executar código ou processar grandes quantidades de informações em um documento, isso pode exigir muitos tokens para processar os resultados. Em vez de armazenar tudo isso na janela de contexto, o agente pode usar um ambiente em sandbox capaz de executar esse código e ler apenas os resultados e outras informações relevantes.
  
 6. **Objetos de estado em tempo de execução**
   Isso é feito criando contêineres de informações para gerenciar situações em que o agente precisa acessar determinadas informações. Em uma tarefa complexa, isso permitiria que um agente armazenasse os resultados de cada subtarefa, etapa por etapa, mantendo o contexto vinculado apenas àquela subtarefa específica.

#### Inspecionar o contexto

Depois de aplicar uma dessas estratégias, vale a pena verificar o que a próxima chamada ao modelo realmente recebeu. Uma pergunta útil para depuração é:

> O agente carregou contexto demais, o contexto errado ou deixou de carregar um contexto necessário?

Não é necessário registrar prompts brutos, saídas de ferramentas ou conteúdo de memórias para responder a essa pergunta. Em produção, prefira pequenos registros de inspeção de contexto que capturem contagens, IDs, hashes e rótulos de políticas:

- **Seleção:** Acompanhe quantos blocos candidatos, ferramentas ou memórias foram considerados, quantos foram selecionados e qual regra ou pontuação levou à filtragem dos demais.
- **Compressão:** Registre o intervalo de origem ou o ID de rastreamento, o ID do resumo, uma estimativa da contagem de tokens antes e depois da compressão e se o conteúdo bruto foi excluído da próxima chamada.
- **Isolamento:** Anote qual subtarefa foi executada em um agente, sessão ou sandbox separado, qual resumo delimitado foi retornado e se grandes saídas de ferramentas permaneceram fora do contexto do agente principal.
- **Memória e RAG:** Armazene IDs de documentos recuperados, IDs de memória, pontuações, IDs selecionados e o status de redação, em vez do texto completo recuperado.
- **Segurança e privacidade:** Prefira hashes, IDs, faixas de tokens e rótulos de políticas em vez de textos sensíveis de prompts, argumentos de ferramentas, resultados de ferramentas ou conteúdo de memórias do usuário.

O objetivo não é manter mais contexto. É deixar evidências suficientes para que um desenvolvedor consiga identificar qual estratégia de contexto foi executada e se ela alterou a próxima chamada ao modelo da maneira pretendida.

### Exemplo de engenharia de contexto

Digamos que queremos que um agente de IA **"Reserve uma viagem para Paris para mim."**

• Um agente simples que usa apenas engenharia de prompts talvez responda: **"Certo, quando você gostaria de ir a Paris?**". Ele só processou sua pergunta direta no momento em que o usuário a fez.

• Um agente que usa as estratégias de engenharia de contexto abordadas faria muito mais. Antes mesmo de responder, o sistema poderia:

  ◦ **Verificar sua agenda** para encontrar datas disponíveis (consultando dados em tempo real).

 ◦ **Lembrar suas preferências de viagem anteriores** (da memória de longo prazo) como sua companhia aérea preferida, seu orçamento ou se você prefere voos diretos.

 ◦ **Identificar ferramentas disponíveis** para reservar voos e hotéis.

- Então, um exemplo de resposta poderia ser: “Oi, [Your Name]! vi que você está livre na primeira semana de outubro. Quer que eu procure voos diretos para Paris [Preferred Airline] dentro do seu orçamento habitual de [Budget]?”. Essa resposta mais rica e sensível ao contexto demonstra o poder da engenharia de contexto.

## Falhas comuns de contexto

### Envenenamento do contexto

**O que é:** Quando uma alucinação (informação falsa gerada pelo LLM) ou um erro entra no contexto e é referenciado repetidamente, fazendo com que o agente persiga objetivos impossíveis ou desenvolva estratégias sem sentido.

**O que fazer:** Implemente **validação do contexto** e **quarentena**. Valide as informações antes de adicioná-las à memória de longo prazo. Se um possível envenenamento for detectado, inicie novos tópicos de contexto para impedir que as informações incorretas se espalhem.

**Exemplo de reserva de viagem:** Seu agente alucina um **voo direto de um pequeno aeroporto local para uma cidade internacional distante** que, na verdade, não oferece voos internacionais. Esse detalhe de voo inexistente é salvo no contexto. Mais tarde, quando você pede ao agente que faça a reserva, ele continua tentando encontrar passagens para essa rota impossível, causando erros repetidos.

**Solução:** Implemente uma etapa que **valide a existência dos voos e as rotas usando uma API em tempo real** _antes de_ adicionar os detalhes do voo ao contexto de trabalho do agente. Se a validação falhar, a informação incorreta será “colocada em quarentena” e não será mais usada.

### Distração do contexto

**O que é:** Quando o contexto fica tão grande que o modelo se concentra demais no histórico acumulado, em vez de usar o que aprendeu durante o treinamento, levando a ações repetitivas ou inúteis. Os modelos podem começar a cometer erros mesmo antes de a janela de contexto ficar cheia.

**O que fazer:** Use **resumos do contexto**. Comprima periodicamente as informações acumuladas em resumos mais curtos, mantendo os detalhes importantes e removendo o histórico redundante. Isso ajuda a “redefinir” o foco.

**Exemplo de reserva de viagem:** Vocês vêm conversando há muito tempo sobre vários destinos de viagem dos sonhos, incluindo um relato detalhado da sua viagem de mochila de dois anos atrás. Quando você finalmente pede para **"encontrar um voo barato para** **o mês que vem****,"** o agente se perde nos detalhes antigos e irrelevantes e continua perguntando sobre seu equipamento de viagem ou roteiros anteriores, deixando de lado seu pedido atual.

**Solução:** Depois de um determinado número de turnos ou quando o contexto fica grande demais, o agente deve **resumir as partes mais recentes e relevantes da conversa** — com foco nas datas e no destino da viagem atual — e usar esse resumo condensado na próxima chamada ao LLM, descartando o histórico menos relevante.

### Confusão do contexto

**O que é:** Quando um contexto desnecessário, muitas vezes na forma de ferramentas disponíveis em excesso, faz com que o modelo gere respostas ruins ou chame ferramentas irrelevantes. Modelos menores são especialmente propensos a isso.

**O que fazer:** Implemente **o gerenciamento do conjunto de ferramentas** usando técnicas de RAG. Armazene as descrições das ferramentas em um banco de dados vetorial e selecione _apenas_ as ferramentas mais relevantes para cada tarefa específica. Pesquisas mostram que limitar a seleção a menos de 30 ferramentas é eficaz.

**Exemplo de reserva de viagem:** Seu agente tem acesso a dezenas de ferramentas: `book_flight`, `book_hotel`, `rent_car`, `find_tours`, `currency_converter`, `weather_forecast`, `restaurant_reservations`, etc. Você pergunta: **"Qual é a melhor maneira de se locomover em Paris?"** Devido ao grande número de ferramentas, o agente fica confuso e tenta chamar `book_flight` _dentro de_ Paris, ou `rent_car` mesmo que você prefira o transporte público, porque as descrições das ferramentas podem se sobrepor ou o agente simplesmente não consegue discernir qual é a melhor opção.

**Solução:** Use **RAG nas descrições das ferramentas**. Quando você perguntar sobre como se locomover em Paris, o sistema recuperará dinamicamente _apenas_ as ferramentas mais relevantes, como `rent_car` ou `public_transport_info` com base na sua consulta, apresentando ao LLM um conjunto focado de ferramentas disponíveis.

### Conflito de contexto

**O que é:** Quando há informações conflitantes no contexto, levando a raciocínios inconsistentes ou respostas finais ruins. Isso costuma acontecer quando as informações chegam em etapas e suposições iniciais incorretas permanecem no contexto.

**O que fazer:** Use **a poda do contexto** e **o descarregamento**. A poda consiste em remover informações desatualizadas ou conflitantes à medida que novos detalhes chegam. O descarregamento oferece ao modelo um espaço de trabalho separado, como um “bloco de rascunho”, para processar informações sem sobrecarregar o contexto principal.

**Exemplo de reserva de viagem:** Você inicialmente diz ao seu agente, **"Quero voar na classe econômica."** Mais tarde, durante a conversa, você muda de ideia e diz, **"Na verdade, para esta viagem, vamos de classe executiva."** Se ambas as instruções permanecerem no contexto, o agente poderá receber resultados de pesquisa conflitantes ou ficar confuso sobre qual preferência deve priorizar.

**Solução:** Implemente **poda de contexto**. Quando uma nova instrução contradiz uma antiga, a instrução mais antiga é removida ou explicitamente substituída no contexto. Como alternativa, o agente pode usar um **bloco de rascunho** para conciliar preferências conflitantes antes de decidir, garantindo que apenas a instrução final e coerente oriente suas ações.

## Tem mais dúvidas sobre engenharia de contexto?

Participe do [Discord do Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conhecer outros estudantes, participar de sessões de atendimento e obter respostas às suas perguntas sobre agentes de IA.
## Lição anterior

[Protocolos agênticos](../11-agentic-protocols/README.md)

## Próxima lição

[Memória para agentes de IA](../13-agent-memory/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->