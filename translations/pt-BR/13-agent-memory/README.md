# Memória para agentes de IA 
[![Memória de agentes](../../../translated_images/pt-BR/lesson-13-thumbnail.959e3bc52d210c64.webp)](https://youtu.be/QrYbHesIxpw?si=qNYW6PL3fb3lTPMk)

Ao falar dos benefícios exclusivos da criação de agentes de IA, dois aspectos são discutidos principalmente: a capacidade de chamar ferramentas para concluir tarefas e a capacidade de melhorar com o tempo. A memória é a base para criar agentes que se aperfeiçoam e proporcionam experiências melhores aos nossos usuários.

Nesta lição, veremos o que é memória para agentes de IA, como gerenciá-la e como usá-la em benefício dos nossos aplicativos.

## Introdução

Esta lição abordará:

• **Compreender a memória de agentes de IA**: O que é memória e por que ela é essencial para os agentes.

• **Implementar e armazenar memória**: Métodos práticos para adicionar recursos de memória aos seus agentes de IA, com foco na memória de curto e longo prazo.

• **Criar agentes de IA que se aperfeiçoam**: Como a memória permite que os agentes aprendam com interações anteriores e melhorem com o tempo.

## Implementações disponíveis

Esta lição inclui dois tutoriais abrangentes em notebooks:

• **[13-agent-memory.ipynb](./13-agent-memory.ipynb)**: Implementa memória usando o Mem0 e o Azure AI Search com o Microsoft Agent Framework

• **[13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)**: Implementa memória estruturada usando o Cognee, criando automaticamente um grafo de conhecimento baseado em embeddings, visualizando o grafo e realizando recuperação inteligente

## Objetivos de aprendizagem

Após concluir esta lição, você saberá como:

• **Diferenciar os vários tipos de memória de agentes de IA**, incluindo memória de trabalho, de curto e de longo prazo, além de formas especializadas, como memória de persona e episódica.

• **Implementar e gerenciar memória de curto e longo prazo para agentes de IA** usando o Microsoft Agent Framework, com ferramentas como Mem0, Cognee e memória de quadro branco, além da integração com o Azure AI Search.

• **Compreender os princípios por trás de agentes de IA que se aperfeiçoam** e como sistemas robustos de gerenciamento de memória contribuem para o aprendizado e a adaptação contínuos.

## Compreender a memória de agentes de IA

Em sua essência, **a memória de agentes de IA refere-se aos mecanismos que permitem que eles retenham e recuperem informações**. Essas informações podem ser detalhes específicos de uma conversa, preferências do usuário, ações anteriores ou até mesmo padrões aprendidos.

Sem memória, os aplicativos de IA geralmente não mantêm estado, o que significa que cada interação começa do zero. Isso leva a uma experiência repetitiva e frustrante para o usuário, na qual o agente "esquece" o contexto ou as preferências anteriores.

### Por que a memória é importante?

a inteligência de um agente está profundamente ligada à sua capacidade de recuperar e utilizar informações anteriores. A memória permite que os agentes sejam:

• **Reflexivos**: Aprendam com ações e resultados anteriores.

• **Interativos**: Mantenham o contexto ao longo de uma conversa.

• **Proativos e reativos**: Antecipem necessidades ou respondam adequadamente com base em dados históricos.

• **Autônomos**: Operem com mais independência, recorrendo ao conhecimento armazenado.

O objetivo de implementar memória é tornar os agentes mais **confiáveis e capazes**.

### Tipos de memória

#### Memória de trabalho

Pense nela como um pedaço de papel de rascunho que um agente usa durante uma única tarefa ou linha de raciocínio em andamento. Ela mantém as informações imediatas necessárias para calcular a próxima etapa.

Para agentes de IA, a memória de trabalho costuma capturar as informações mais relevantes de uma conversa, mesmo que todo o histórico do chat seja longo ou tenha sido truncado. Ela se concentra em extrair elementos-chave, como requisitos, propostas, decisões e ações.

**Exemplo de memória de trabalho**

Em um agente de reservas de viagens, a memória de trabalho pode capturar a solicitação atual do usuário, como "Quero reservar uma viagem para Paris". Esse requisito específico é mantido no contexto imediato do agente para orientar a interação atual.

#### Memória de curto prazo

Esse tipo de memória retém informações durante uma única conversa ou sessão. É o contexto do chat atual, que permite ao agente consultar mensagens anteriores do diálogo.

Nos exemplos do SDK do Python do [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) , isso corresponde a `AgentSession`, criado com `agent.create_session()`. A sessão é a memória de curto prazo integrada à estrutura: ela mantém o contexto da conversa disponível enquanto a mesma sessão é reutilizada, mas esse contexto não é persistido quando a sessão termina ou o aplicativo é reiniciado. Use a memória de longo prazo para fatos e preferências que precisam ser mantidos entre sessões, normalmente por meio de um banco de dados, um índice vetorial ou outro armazenamento persistente.

**Exemplo de memória de curto prazo**

Se um usuário perguntar "Quanto custaria uma passagem aérea para Paris?" e depois continuar com "E quanto à hospedagem lá?", a memória de curto prazo garante que o agente saiba que "lá" se refere a "Paris" dentro da mesma conversa.

#### Memória de longo prazo

São informações que persistem ao longo de várias conversas ou sessões. Elas permitem que os agentes se lembrem das preferências dos usuários, de interações anteriores ou de conhecimentos gerais por períodos prolongados. Isso é importante para a personalização.

**Exemplo de memória de longo prazo**

Uma memória de longo prazo pode armazenar que "Ben gosta de esqui e atividades ao ar livre, aprecia café com vista para as montanhas e quer evitar pistas de esqui avançadas por causa de uma lesão anterior". Essas informações, aprendidas em interações anteriores, influenciam recomendações em futuras sessões de planejamento de viagens, tornando-as altamente personalizadas.

#### Memória de persona

Esse tipo especializado de memória ajuda um agente a desenvolver uma "personalidade" ou "persona" consistente. Ele permite que o agente se lembre de detalhes sobre si mesmo ou sobre o papel que deve desempenhar, tornando as interações mais fluidas e focadas.

**Exemplo de memória de persona**
Se o agente de viagens for projetado para ser um "especialista em planejamento de viagens de esqui", a memória de persona poderá reforçar esse papel, influenciando suas respostas para que estejam alinhadas ao tom e ao conhecimento de um especialista.

#### Fluxo de trabalho//Memória episódica

Essa memória armazena a sequência de etapas que um agente executa durante uma tarefa complexa, incluindo sucessos e falhas. É como lembrar "episódios" ou experiências passadas específicas para aprender com eles.

**Exemplo de memória episódica**

Se o agente tentou reservar um voo específico, mas não conseguiu por falta de disponibilidade, a memória episódica poderia registrar essa falha, permitindo que o agente tente outros voos ou informe o usuário sobre o problema de maneira mais esclarecida em uma tentativa posterior.

#### Memória de entidades

Isso envolve extrair e memorizar entidades específicas (como pessoas, lugares ou coisas) e eventos de conversas. Isso permite que o agente construa uma compreensão estruturada dos principais elementos discutidos.

**Exemplo de memória de entidades**

De uma conversa sobre uma viagem passada, o agente poderia extrair "Paris", "Torre Eiffel" e "jantar no restaurante Le Chat Noir" como entidades. Em uma interação futura, o agente poderia se lembrar do "Le Chat Noir" e se oferecer para fazer uma nova reserva lá.

#### RAG estruturado (Geração aumentada por recuperação)

Embora RAG seja uma técnica mais ampla, o "RAG estruturado" é destacado como uma poderosa tecnologia de memória. Ele extrai informações densas e estruturadas de várias fontes, como (conversas, e-mails e imagens,) e as usa para aumentar a precisão, a recuperação e a velocidade das respostas. Diferentemente do RAG clássico, que depende exclusivamente da similaridade semântica, o RAG estruturado trabalha com a estrutura inerente das informações.

**Exemplo de RAG estruturado**

Em vez de apenas corresponder palavras-chave, o RAG estruturado poderia analisar detalhes de voos (destino, data, horário e companhia aérea) em um e-mail e armazená-los de forma estruturada. Isso permite consultas precisas, como "Qual voo reservei para Paris na terça-feira?"

## Implementar e armazenar memória

A implementação de memória para agentes de IA envolve um processo sistemático de **gerenciamento de memória**, que inclui gerar, armazenar, recuperar, integrar, atualizar e até mesmo "esquecer" (ou excluir) informações. A recuperação é um aspecto particularmente crucial.

### Ferramentas especializadas de memória

#### Mem0

Uma maneira de armazenar e gerenciar a memória de agentes é usar ferramentas especializadas, como o Mem0. O Mem0 funciona como uma camada de memória persistente, permitindo que os agentes recuperem interações relevantes, armazenem preferências do usuário e contexto factual, além de aprender com sucessos e falhas ao longo do tempo. A ideia é transformar agentes sem estado em agentes com estado.

Ele funciona por meio de um **pipeline de memória em duas fases: extração e atualização**. Primeiro, as mensagens adicionadas à conversa do agente são enviadas ao serviço Mem0, que usa um modelo de linguagem grande (LLM) para resumir o histórico da conversa e extrair novas memórias. Em seguida, uma fase de atualização conduzida por um LLM determina se essas memórias devem ser adicionadas, modificadas ou excluídas, armazenando-as em um repositório de dados híbrido que pode incluir bancos de dados vetoriais, de grafos e de chave-valor. Esse sistema também oferece suporte a vários tipos de memória e pode incorporar memória de grafo para gerenciar relações entre entidades.

#### Cognee

Outra abordagem poderosa é usar o **Cognee,**, uma memória semântica de código aberto para agentes de IA que transforma dados estruturados e não estruturados em grafos de conhecimento consultáveis, baseados em embeddings. O Cognee oferece uma **arquitetura de armazenamento duplo,** que combina pesquisa por similaridade vetorial com relações em grafos, permitindo que os agentes entendam não apenas quais informações são semelhantes, mas também como os conceitos se relacionam entre si.

Ele se destaca na **recuperação híbrida,** que combina similaridade vetorial, estrutura de grafo e raciocínio de LLM — desde a busca de trechos brutos até respostas a perguntas com consciência do grafo. O sistema mantém uma **memória viva** que evolui e cresce, permanecendo consultável como um único grafo conectado e oferecendo suporte tanto ao contexto de sessão de curto prazo quanto à memória persistente de longo prazo.

O tutorial do notebook do Cognee ([13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)) demonstra como criar essa camada de memória unificada, com exemplos práticos de ingestão de diversas fontes de dados, visualização do grafo de conhecimento e consultas com diferentes estratégias de pesquisa adaptadas às necessidades específicas dos agentes.

### Armazenar memória com RAG

Além de ferramentas especializadas de memória, como o Mem0, você pode aproveitar serviços de pesquisa robustos, como o **Azure AI Search, como back-end para armazenar e recuperar memórias,**, especialmente para RAG estruturado.

Isso permite fundamentar as respostas do agente nos seus próprios dados, garantindo respostas mais relevantes e precisas. O Azure AI Search pode ser usado para armazenar memórias de viagem específicas do usuário, catálogos de produtos ou qualquer outro conhecimento específico de um domínio.

O Azure AI Search oferece suporte a recursos como **RAG estruturado,**, que se destaca na extração e recuperação de informações densas e estruturadas de grandes conjuntos de dados, como históricos de conversas, e-mails ou até imagens. Isso proporciona "precisão e capacidade de recuperação sobre-humanas" em comparação com as abordagens tradicionais de divisão de texto em trechos e criação de embeddings.

## Criar agentes de IA que se aperfeiçoam

Um padrão comum para agentes que se aperfeiçoam envolve introduzir um **"agente de conhecimento"**. Esse agente separado observa a conversa principal entre o usuário e o agente principal. Seu papel é:

1. **Identificar informações valiosas**: Determinar se alguma parte da conversa vale a pena ser salva como conhecimento geral ou como uma preferência específica do usuário.

2. **Extrair e resumir**: Destilar o aprendizado ou a preferência essencial da conversa.

3. **Armazenar em uma base de conhecimento**: Persistir essas informações extraídas, geralmente em um banco de dados vetorial, para que possam ser recuperadas posteriormente.

4. **Aprimorar consultas futuras**: Quando o usuário iniciar uma nova consulta, o agente de conhecimento recuperará informações armazenadas relevantes e as acrescentará ao prompt do usuário, fornecendo contexto crucial ao agente principal (de maneira semelhante ao RAG).

### Otimizações de memória

• **Gerenciamento de latência**: Para evitar lentidão nas interações dos usuários, um modelo mais rápido e barato pode ser usado inicialmente para verificar rapidamente se vale a pena armazenar ou recuperar as informações, invocando o processo de extração mais complexo/de recuperação somente quando necessário.

• **Manutenção da base de conhecimento**: Em uma base de conhecimento crescente, informações usadas com menos frequência podem ser movidas para o "armazenamento frio" para controlar os custos.

## Tem mais dúvidas sobre memória de agentes?

Participe do [Discord do Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conhecer outros estudantes, participar de sessões de atendimento e obter respostas às suas dúvidas sobre agentes de IA.
## Lição anterior

[Engenharia de contexto para agentes de IA](../12-context-engineering/README.md)

## Próxima lição

[Explorando o Microsoft Agent Framework](../14-microsoft-agent-framework/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->