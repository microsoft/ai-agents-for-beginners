# Memória para agentes de IA 
[![Memória do agente](../../../translated_images/pt-PT/lesson-13-thumbnail.959e3bc52d210c64.webp)](https://youtu.be/QrYbHesIxpw?si=qNYW6PL3fb3lTPMk)

Ao falar das vantagens únicas da criação de agentes de IA, abordam-se sobretudo dois aspetos: a capacidade de utilizar ferramentas para concluir tarefas e a capacidade de melhorar ao longo do tempo. A memória é fundamental para criar agentes capazes de se aperfeiçoarem e de proporcionar melhores experiências aos utilizadores.

Nesta lição, veremos o que é a memória para agentes de IA e como a podemos gerir e utilizar em benefício das nossas aplicações.

## Introdução

Esta lição aborda:

• **Compreender a memória dos agentes de IA**: O que é a memória e porque é essencial para os agentes.

• **Implementar e armazenar memória**: Métodos práticos para adicionar capacidades de memória aos agentes de IA, com enfoque na memória de curto e de longo prazo.

• **Criar agentes de IA capazes de se aperfeiçoarem**: Como a memória permite aos agentes aprender com interações anteriores e melhorar ao longo do tempo.

## Implementações disponíveis

Esta lição inclui dois tutoriais abrangentes em blocos de notas:

• **[13-agent-memory.ipynb](./13-agent-memory.ipynb)**: Implementa memória com Mem0 e Azure AI Search através do Microsoft Agent Framework

• **[13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)**: Implementa memória estruturada com Cognee, criando automaticamente um grafo de conhecimento baseado em embeddings, visualizando o grafo e permitindo uma recuperação inteligente

## Objetivos de aprendizagem

Depois de concluir esta lição, saberá como:

• **Distinguir os vários tipos de memória dos agentes de IA**, incluindo memória de trabalho, de curto prazo e de longo prazo, bem como formas especializadas, como a memória de persona e episódica.

• **Implementar e gerir memória de curto e de longo prazo para agentes de IA** utilizando o Microsoft Agent Framework, com ferramentas como Mem0, Cognee e memória Whiteboard, e integrando com o Azure AI Search.

• **Compreender os princípios subjacentes aos agentes de IA capazes de se aperfeiçoarem** e como sistemas robustos de gestão da memória contribuem para a aprendizagem e adaptação contínuas.

## Compreender a memória dos agentes de IA

Na sua essência, **a memória dos agentes de IA refere-se aos mecanismos que lhes permitem reter e recordar informações**. Estas informações podem consistir em detalhes específicos de uma conversa, preferências do utilizador, ações anteriores ou até padrões aprendidos.

Sem memória, as aplicações de IA são muitas vezes sem estado, o que significa que cada interação começa do zero. Isto proporciona uma experiência de utilização repetitiva e frustrante, em que o agente «se esquece» do contexto ou das preferências anteriores.

### Porque é que a memória é importante?

a inteligência de um agente está profundamente ligada à sua capacidade de recordar e utilizar informações anteriores. A memória permite que os agentes sejam:

• **Reflexivos**: Aprendem com ações e resultados anteriores.

• **Interativos**: Mantêm o contexto ao longo de uma conversa.

• **Proativos e reativos**: Antecipam necessidades ou respondem adequadamente com base em dados históricos.

• **Autónomos**: Atuam com maior independência, recorrendo ao conhecimento armazenado.

O objetivo da implementação da memória é tornar os agentes mais **fiáveis e capazes**.

### Tipos de memória

#### Memória de trabalho

Pense nisto como uma folha de rascunho que um agente utiliza durante uma única tarefa ou linha de raciocínio em curso. Contém as informações imediatas necessárias para calcular o passo seguinte.

Nos agentes de IA, a memória de trabalho capta muitas vezes as informações mais relevantes de uma conversa, mesmo que o histórico completo seja longo ou tenha sido truncado. Centra-se na extração de elementos essenciais, como requisitos, propostas, decisões e ações.

**Exemplo de memória de trabalho**

Num agente de reservas de viagens, a memória de trabalho pode registar o pedido atual do utilizador, como «Quero reservar uma viagem a Paris». Este requisito específico fica no contexto imediato do agente para orientar a interação em curso.

#### Memória de curto prazo

Este tipo de memória retém informações durante uma única conversa ou sessão. Corresponde ao contexto da conversa atual, permitindo ao agente consultar turnos anteriores do diálogo.

Nos exemplos do SDK Python do [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) isto corresponde a `AgentSession`, criado com `agent.create_session()`. A sessão é a memória de curto prazo integrada na framework: mantém o contexto da conversa disponível enquanto a mesma sessão for reutilizada, mas esse contexto não é persistido quando a sessão termina ou a aplicação é reiniciada. Utilize a memória de longo prazo para factos e preferências que devam permanecer disponíveis entre sessões, normalmente através de uma base de dados, um índice vetorial ou outro armazenamento persistente.

**Exemplo de memória de curto prazo**

Se um utilizador perguntar «Quanto custaria um voo para Paris?» e depois acrescentar «E o alojamento lá?», a memória de curto prazo garante que o agente sabe que «lá» se refere a «Paris» no contexto da mesma conversa.

#### Memória de longo prazo

São informações que persistem ao longo de várias conversas ou sessões. Permitem aos agentes recordar preferências do utilizador, interações anteriores ou conhecimentos gerais durante períodos prolongados. Isto é importante para a personalização.

**Exemplo de memória de longo prazo**

Uma memória de longo prazo pode guardar que «O Ben gosta de esquiar e de atividades ao ar livre, aprecia café com vista para a montanha e quer evitar pistas de esqui avançadas devido a uma lesão anterior». Estas informações, aprendidas em interações anteriores, influenciam recomendações em futuras sessões de planeamento de viagens, tornando-as altamente personalizadas.

#### Memória de persona

Este tipo especializado de memória ajuda um agente a desenvolver uma «personalidade» ou «persona» consistente. Permite ao agente recordar detalhes sobre si próprio ou sobre o papel que deve desempenhar, tornando as interações mais fluidas e focadas.

**Exemplo de memória de persona**
Se o agente de viagens tiver sido concebido para ser um «especialista em planeamento de viagens de esqui», a memória de persona pode reforçar esse papel e influenciar as respostas para que correspondam ao tom e aos conhecimentos de um especialista.

#### Memória de fluxo de trabalho/Memória episódica

Esta memória regista a sequência de passos que um agente executa durante uma tarefa complexa, incluindo sucessos e falhas. É como recordar «episódios» específicos ou experiências anteriores para aprender com eles.

**Exemplo de memória episódica**

Se o agente tentou reservar um voo específico, mas não conseguiu devido à indisponibilidade, a memória episódica pode registar essa falha, permitindo ao agente tentar voos alternativos ou informar o utilizador sobre o problema de forma mais esclarecida numa tentativa posterior.

#### Memória de entidades

Consiste em extrair e recordar entidades específicas (como pessoas, lugares ou coisas) e eventos de conversas. Permite ao agente construir uma compreensão estruturada dos principais elementos discutidos.

**Exemplo de memória de entidades**

A partir de uma conversa sobre uma viagem anterior, o agente pode extrair «Paris», «Torre Eiffel» e «jantar no restaurante Le Chat Noir» como entidades. Numa interação futura, o agente pode recordar «Le Chat Noir» e propor fazer uma nova reserva nesse restaurante.

#### RAG estruturado (Geração aumentada por recuperação)

Embora o RAG seja uma técnica mais abrangente, o «RAG estruturado» é destacado como uma tecnologia de memória poderosa. Extrai informações densas e estruturadas de várias fontes (como conversas, e-mails e imagens) e utiliza-as para melhorar a precisão, a recuperação e a velocidade das respostas. Ao contrário do RAG clássico, que se baseia apenas na semelhança semântica, o RAG estruturado trabalha com a estrutura inerente das informações.

**Exemplo de RAG estruturado**

Em vez de se limitar a encontrar palavras-chave correspondentes, o RAG estruturado pode analisar os detalhes de um voo (destino, data, hora e companhia aérea) num e-mail e armazená-los de forma estruturada. Isto permite fazer perguntas precisas, como «Que voo reservei para Paris na terça-feira?».

## Implementar e armazenar memória

A implementação da memória para agentes de IA envolve um processo sistemático de **gestão da memória**, que inclui gerar, armazenar, recuperar, integrar, atualizar e até «esquecer» (ou eliminar) informações. A recuperação é um aspeto particularmente crucial.

### Ferramentas especializadas de memória

#### Mem0

Uma forma de armazenar e gerir a memória do agente é utilizar ferramentas especializadas, como o Mem0. O Mem0 funciona como uma camada de memória persistente, permitindo aos agentes recordar interações relevantes, armazenar preferências do utilizador e contexto factual, e aprender com sucessos e falhas ao longo do tempo. A ideia é transformar agentes sem estado em agentes com estado.

Funciona através de um **pipeline de memória em duas fases: extração e atualização**. Em primeiro lugar, as mensagens adicionadas ao tópico de um agente são enviadas para o serviço Mem0, que utiliza um modelo de linguagem de grande dimensão (LLM) para resumir o histórico da conversa e extrair novas memórias. Em seguida, uma fase de atualização baseada num LLM determina se estas memórias devem ser adicionadas, modificadas ou eliminadas, armazenando-as num repositório de dados híbrido que pode incluir bases de dados vetoriais, de grafos e de chave-valor. Este sistema também suporta vários tipos de memória e pode incorporar memória de grafo para gerir as relações entre entidades.

#### Cognee

Outra abordagem poderosa consiste em utilizar o **Cognee**, uma memória semântica de código aberto para agentes de IA que transforma dados estruturados e não estruturados em grafos de conhecimento consultáveis, baseados em embeddings. O Cognee disponibiliza uma **arquitetura de armazenamento duplo** que combina a pesquisa por semelhança vetorial com relações em grafos, permitindo aos agentes compreender não só que informações são semelhantes, mas também como os conceitos se relacionam entre si.

Destaca-se na **recuperação híbrida** que combina semelhança vetorial, estrutura de grafos e raciocínio LLM, desde a pesquisa de blocos de texto em bruto até à resposta a perguntas com conhecimento do grafo. O sistema mantém uma **memória dinâmica** que evolui e cresce, mantendo-se consultável como um único grafo interligado e suportando tanto o contexto de sessão de curto prazo como a memória persistente de longo prazo.

O tutorial em bloco de notas do Cognee ([13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)) demonstra a criação desta camada de memória unificada, com exemplos práticos de ingestão de diversas fontes de dados, visualização do grafo de conhecimento e consulta através de diferentes estratégias de pesquisa adaptadas às necessidades específicas dos agentes.

### Armazenar memória com RAG

Além de ferramentas especializadas de memória, como o Mem0, pode utilizar serviços de pesquisa robustos, como o **Azure AI Search como sistema de armazenamento e recuperação de memórias**, especialmente para RAG estruturado.

Isto permite fundamentar as respostas do agente nos seus próprios dados, garantindo respostas mais relevantes e precisas. O Azure AI Search pode ser utilizado para armazenar memórias de viagem específicas de cada utilizador, catálogos de produtos ou quaisquer outros conhecimentos específicos de um domínio.

O Azure AI Search suporta capacidades como **RAG estruturado**, que se destaca na extração e recuperação de informações densas e estruturadas de grandes conjuntos de dados, como históricos de conversas, e-mails ou até imagens. Isto proporciona uma «precisão e recuperação sobre-humanas» em comparação com as abordagens tradicionais de divisão de texto em blocos e criação de embeddings.

## Criar agentes de IA capazes de se aperfeiçoarem

Um padrão comum para agentes capazes de se aperfeiçoarem consiste em introduzir um **"agente de conhecimento"**. Este agente separado observa a conversa principal entre o utilizador e o agente principal. O seu papel consiste em:

1. **Identificar informações valiosas**: Determinar se vale a pena guardar alguma parte da conversa como conhecimento geral ou como preferência específica do utilizador.

2. **Extrair e resumir**: Resumir a aprendizagem ou preferência essencial resultante da conversa.

3. **Armazenar numa base de conhecimento**: Persistir as informações extraídas, muitas vezes numa base de dados vetorial, para que possam ser recuperadas mais tarde.

4. **Enriquecer consultas futuras**: Quando o utilizador inicia uma nova consulta, o agente de conhecimento recupera informações relevantes armazenadas e acrescenta-as ao pedido do utilizador, fornecendo contexto essencial ao agente principal (de forma semelhante ao RAG).

### Otimizações da memória

• **Gestão da latência**: Para evitar atrasar as interações com o utilizador, pode começar-se por utilizar um modelo mais barato e rápido para verificar rapidamente se vale a pena armazenar ou recuperar uma informação, recorrendo à extração mais complexa/ou ao processo de recuperação apenas quando necessário.

• **Manutenção da base de conhecimento**: Numa base de conhecimento em crescimento, as informações menos utilizadas podem ser transferidas para um «armazenamento a frio» para gerir os custos.

## Tem mais perguntas sobre a memória dos agentes?

Junte-se ao [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) para conhecer outros aprendentes, participar em sessões de esclarecimento e obter respostas às suas perguntas sobre agentes de IA.
## Lição anterior

[Engenharia de contexto para agentes de IA](../12-context-engineering/README.md)

## Lição seguinte

[Explorar o Microsoft Agent Framework](../14-microsoft-agent-framework/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->