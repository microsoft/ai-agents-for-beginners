# Utilizar protocolos agênticos (MCP, A2A e NLWeb)

[![Protocolos agênticos](../../../translated_images/pt-PT/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Clique na imagem acima para ver o vídeo desta lição)_

À medida que aumenta a utilização de agentes de IA, aumenta também a necessidade de protocolos que garantam a normalização, a segurança e o apoio à inovação aberta. Nesta lição, abordaremos 3 protocolos que procuram dar resposta a esta necessidade: Model Context Protocol (MCP), Agent to Agent (A2A) e Natural Language Web (NLWeb).

## Introdução

Nesta lição, abordaremos:

• Como o **MCP** permite que os agentes de IA acedam a ferramentas e dados externos para concluir tarefas dos utilizadores.

• Como o **A2A** permite a comunicação e a colaboração entre diferentes agentes de IA.

• Como o **NLWeb** leva interfaces de linguagem natural a qualquer site, permitindo que os agentes de IA descubram e interajam com o conteúdo.

## Objetivos de aprendizagem

• **Identificar** o objetivo principal e as vantagens do MCP, A2A e NLWeb no contexto dos agentes de IA.

• **Explicar** como cada protocolo facilita a comunicação e a interação entre LLMs, ferramentas e outros agentes.

• **Reconhecer** os diferentes papéis que cada protocolo desempenha na criação de sistemas agênticos complexos.

## Model Context Protocol

O **Model Context Protocol (MCP)** é uma norma aberta que proporciona uma forma normalizada de as aplicações fornecerem contexto e ferramentas aos LLMs. Isto permite um «adaptador universal» para diferentes origens de dados e ferramentas, às quais os agentes de IA se podem ligar de forma consistente.

Vejamos os componentes do MCP, as vantagens em relação à utilização direta de API e um exemplo de como os agentes de IA poderiam utilizar um servidor MCP.

### Componentes principais do MCP

O MCP funciona com uma **arquitetura cliente-servidor** e os componentes principais são:

• **Anfitriões** são aplicações LLM (por exemplo, um editor de código como o VSCode) que iniciam as ligações a um servidor MCP.

• **Clientes** são componentes da aplicação anfitriã que mantêm ligações individuais com os servidores.

• **Servidores** são programas leves que expõem capacidades específicas.

O protocolo inclui três primitivas principais, que correspondem às capacidades de um servidor MCP:

• **Ferramentas**: São ações discretas ou funções que um agente de IA pode invocar para realizar uma ação. Por exemplo, um serviço meteorológico pode expor uma ferramenta «obter meteorologia», ou um servidor de comércio eletrónico pode expor uma ferramenta «comprar produto». Os servidores MCP anunciam o nome, a descrição e o esquema de entrada/saída de cada ferramenta na lista das suas capacidades.

• **Recursos**: São itens de dados ou documentos só de leitura que um servidor MCP pode fornecer e que os clientes podem obter quando necessário. Os exemplos incluem conteúdos de ficheiros, registos de bases de dados ou ficheiros de registo. Os recursos podem ser texto (como código ou JSON) ou binários (como imagens ou PDFs).

• **Pedidos**: São modelos predefinidos que fornecem sugestões de pedidos, permitindo fluxos de trabalho mais complexos.

### Vantagens do MCP

O MCP oferece vantagens significativas para os agentes de IA:

• **Descoberta dinâmica de ferramentas**: Os agentes podem receber dinamicamente de um servidor uma lista das ferramentas disponíveis, juntamente com descrições do que fazem. Isto contrasta com as API tradicionais, que muitas vezes exigem código estático para as integrações, pelo que qualquer alteração à API implica atualizações do código. O MCP oferece uma abordagem de «integrar uma vez», que proporciona maior adaptabilidade.

• **Interoperabilidade entre LLMs**: O MCP funciona com diferentes LLMs, proporcionando flexibilidade para mudar os modelos principais e avaliar qual oferece melhor desempenho.

• **Segurança normalizada**: O MCP inclui um método de autenticação normalizado, melhorando a escalabilidade ao adicionar acesso a outros servidores MCP. Isto é mais simples do que gerir diferentes chaves e tipos de autenticação para várias API tradicionais.

### Exemplo de MCP

![Diagrama do MCP](../../../translated_images/pt-PT/mcp-diagram.e4ca1cbd551444a1.webp)

Imagine que um utilizador pretende reservar um voo através de um assistente de IA com tecnologia MCP.

1. **Ligação**: O assistente de IA (o cliente MCP) liga-se a um servidor MCP disponibilizado por uma companhia aérea.

2. **Descoberta de ferramentas**: O cliente pergunta ao servidor MCP da companhia aérea: «Que ferramentas tem disponíveis?» O servidor responde com ferramentas como «pesquisar voos» e «reservar voos».

3. **Invocação de ferramentas**: Em seguida, pede ao assistente de IA: «Procura um voo de Portland para Honolulu, por favor.» O assistente de IA, utilizando o seu LLM, identifica que precisa de invocar a ferramenta «pesquisar voos» e transmite os parâmetros relevantes (origem, destino) ao servidor MCP.

4. **Execução e resposta**: O servidor MCP, atuando como intermediário, efetua a chamada propriamente dita à API interna de reservas da companhia aérea. Em seguida, recebe as informações do voo (por exemplo, dados JSON) e envia-as de volta ao assistente de IA.

5. **Interação posterior**: O assistente de IA apresenta as opções de voo. Depois de selecionar um voo, o assistente pode invocar a ferramenta «reservar voo» no mesmo servidor MCP, concluindo a reserva.

## Protocolo Agent-to-Agent (A2A)

Enquanto o MCP se concentra em ligar LLMs a ferramentas, o **protocolo Agent-to-Agent (A2A)** vai mais longe, permitindo a comunicação e a colaboração entre diferentes agentes de IA. O A2A liga agentes de IA de diferentes organizações, ambientes e tecnologias para concluir uma tarefa partilhada.

Vamos analisar os componentes e as vantagens do A2A, bem como um exemplo da sua aplicação na nossa aplicação de viagens.

O [bloco de notas do agente de viagens](./code_samples/11-a2a-agent-framework.ipynb) transmite mensagens entre agentes num único processo Python. Utiliza a [configuração normal do curso](../00-course-setup/README.md), não um cliente ou servidor A2A.

Para se ligar a um agente A2A remoto, instale os [requisitos A2A opcionais](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) no mesmo ambiente. Na raiz do repositório, execute `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`. Isto instala o adaptador de pré-visualização `agent-framework-a2a` da Microsoft e a biblioteca de protocolo compatível `a2a-sdk`. Consulte [Ligar a um agente A2A](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) para ver um exemplo de cliente.

### Componentes principais do A2A

O A2A centra-se em permitir a comunicação entre agentes e em fazê-los trabalhar em conjunto para concluir uma subtarefa do utilizador. Cada componente do protocolo contribui para este objetivo:

#### Cartão do agente

À semelhança da lista de ferramentas que um servidor MCP partilha, um Cartão do agente inclui:
- O nome do agente.
- Uma **descrição das tarefas gerais** que executa.
- Uma **lista de competências específicas**, com descrições que ajudam outros agentes (ou mesmo utilizadores humanos) a perceber quando e por que motivo poderiam querer invocar esse agente.
- O **URL do ponto final atual** do agente
- A **versão** e as **capacidades** do agente, como respostas em fluxo contínuo e notificações push.

#### Executor do agente

O Executor do agente é responsável por **transmitir o contexto da conversa do utilizador ao agente remoto**. O agente remoto precisa deste contexto para compreender a tarefa a concluir. Num servidor A2A, um agente utiliza o seu próprio modelo de linguagem de grande dimensão (LLM) para analisar os pedidos recebidos e executar tarefas com as suas próprias ferramentas internas.

#### Artefacto

Quando um agente remoto conclui a tarefa solicitada, o resultado do seu trabalho é criado como um artefacto. Um artefacto **contém o resultado do trabalho do agente**, uma **descrição do que foi concluído** e o **contexto textual** que é transmitido através do protocolo. Depois de o artefacto ser enviado, a ligação ao agente remoto é fechada até voltar a ser necessária.

#### Fila de eventos

Este componente é utilizado para **gerir atualizações e transmitir mensagens**. É particularmente importante em sistemas agênticos de produção, para impedir que a ligação entre agentes seja fechada antes de uma tarefa estar concluída, sobretudo quando a conclusão das tarefas pode demorar mais tempo.

### Vantagens do A2A

• **Colaboração melhorada**: Permite que agentes de diferentes fornecedores e plataformas interajam, partilhem contexto e trabalhem em conjunto, facilitando a automatização perfeita entre sistemas que tradicionalmente não estão ligados.

• **Flexibilidade na seleção de modelos**: Cada agente A2A pode decidir que LLM utilizar para responder aos pedidos, permitindo a utilização de modelos otimizados ou ajustados para cada agente, ao contrário de uma única ligação a um LLM em alguns cenários MCP.

• **Autenticação integrada**: A autenticação está integrada diretamente no protocolo A2A, proporcionando uma estrutura de segurança robusta para as interações entre agentes.

### Exemplo de A2A

![Diagrama do A2A](../../../translated_images/pt-PT/A2A-Diagram.8666928d648acc26.webp)

Vamos desenvolver o nosso cenário de reserva de viagens, mas desta vez utilizando A2A.

1. **Pedido do utilizador a vários agentes**: Um utilizador interage com um cliente/agente A2A «Agente de viagens», por exemplo, dizendo: «Reserva uma viagem completa para Honolulu na próxima semana, incluindo voos, hotel e aluguer de automóvel».

2. **Orquestração pelo agente de viagens**: O agente de viagens recebe este pedido complexo. Utiliza o seu LLM para analisar a tarefa e determinar que precisa de interagir com outros agentes especializados.

3. **Comunicação entre agentes**: Em seguida, o agente de viagens utiliza o protocolo A2A para se ligar a agentes a jusante, como um «Agente de companhia aérea», um «Agente de hotel» e um «Agente de aluguer de automóveis», criados por empresas diferentes.

4. **Execução de tarefas delegadas**: O agente de viagens envia tarefas específicas a estes agentes especializados (por exemplo, «Encontrar voos para Honolulu», «Reservar um hotel», «Alugar um automóvel»). Cada um destes agentes especializados, que executa os seus próprios LLMs e utiliza as suas próprias ferramentas (que podem ser, por sua vez, servidores MCP), realiza a sua parte específica da reserva.

5. **Resposta consolidada**: Quando todos os agentes a jusante concluem as suas tarefas, o agente de viagens reúne os resultados (detalhes do voo, confirmação do hotel e reserva do automóvel) e envia ao utilizador uma resposta completa, em formato de conversa.

## Natural Language Web (NLWeb)

Há muito que os sites são a principal forma de os utilizadores acederem a informações e dados na Internet.

Vejamos os diferentes componentes do NLWeb, as suas vantagens e um exemplo de funcionamento do NLWeb na nossa aplicação de viagens.

### Componentes do NLWeb

- **Aplicação NLWeb (código do serviço principal)**: O sistema que processa perguntas em linguagem natural. Liga as diferentes partes da plataforma para gerar respostas. Pode pensar nele como o **motor que alimenta as funcionalidades de linguagem natural** de um site.

- **Protocolo NLWeb**: É um **conjunto básico de regras para a interação em linguagem natural** com um site. Devolve respostas em formato JSON (frequentemente com recurso a Schema.org). O seu objetivo é criar uma base simples para a «Web de IA», tal como o HTML tornou possível partilhar documentos online.

- **Servidor MCP (ponto final do Model Context Protocol)**: Cada configuração do NLWeb também funciona como um **servidor MCP**. Isto significa que pode **partilhar ferramentas (como um método «perguntar») e dados** com outros sistemas de IA. Na prática, isto permite que os agentes de IA utilizem o conteúdo e as funcionalidades do site, possibilitando a integração do site no «ecossistema agêntico» mais amplo.

- **Modelos de incorporação**: Estes modelos são utilizados para **converter o conteúdo do site em representações numéricas denominadas vetores** (incorporações). Estes vetores captam o significado de uma forma que os computadores podem comparar e pesquisar. São armazenados numa base de dados especial, e os utilizadores podem escolher o modelo de incorporação que pretendem utilizar.

- **Base de dados vetorial (mecanismo de recuperação)**: Esta base de dados **armazena as incorporações do conteúdo do site**. Quando alguém faz uma pergunta, o NLWeb consulta a base de dados vetorial para encontrar rapidamente as informações mais relevantes. Apresenta uma lista rápida de possíveis respostas, ordenadas por semelhança. O NLWeb funciona com diferentes sistemas de armazenamento vetorial, como Qdrant, Snowflake, Milvus, Azure AI Search e Elasticsearch.

### NLWeb através de um exemplo

![NLWeb](../../../translated_images/pt-PT/nlweb-diagram.c1e2390b310e5fe4.webp)

Consideremos novamente o nosso site de reservas de viagens, mas desta vez com tecnologia NLWeb.

1. **Ingestão de dados**: Os catálogos de produtos existentes do site de viagens (por exemplo, listas de voos, descrições de hotéis, pacotes turísticos) são formatados com Schema.org ou carregados através de feeds RSS. As ferramentas do NLWeb ingerem estes dados estruturados, criam incorporações e armazenam-nas numa base de dados vetorial local ou remota.

2. **Consulta em linguagem natural (humana)**: Um utilizador visita o site e, em vez de navegar pelos menus, escreve numa interface de conversação: «Encontra um hotel familiar em Honolulu com piscina para a próxima semana».

3. **Processamento pelo NLWeb**: A aplicação NLWeb recebe esta consulta. Envia-a para um LLM para interpretação e, em simultâneo, pesquisa na sua base de dados vetorial anúncios de hotéis relevantes.

4. **Resultados precisos**: O LLM ajuda a interpretar os resultados da pesquisa na base de dados, a identificar as melhores correspondências com base nos critérios «familiar», «piscina» e «Honolulu» e, em seguida, a formatar uma resposta em linguagem natural. É essencial que a resposta se refira a hotéis reais do catálogo do site, evitando informações inventadas.

5. **Interação com agentes de IA**: Como o NLWeb funciona como servidor MCP, um agente de viagens de IA externo também pode ligar-se à instância NLWeb deste site. O agente de IA pode então utilizar o método MCP `ask` para consultar diretamente o site: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. A instância NLWeb processa a consulta, utilizando a sua base de dados de informações sobre restaurantes (se estiver carregada), e devolve uma resposta JSON estruturada.

### Tem mais perguntas sobre MCP/A2A/NLWeb?

Junte-se ao [Discord do Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conhecer outros formandos, participar em sessões de esclarecimento e obter respostas às suas perguntas sobre agentes de IA.

## Recursos

- [MCP para principiantes](https://aka.ms/mcp-for-beginners)  
- [Ferramentas MCP do Agent Framework](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Migrar para o MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [Repositório NLWeb](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## Lição anterior

[Agentes de IA em produção](../10-ai-agents-production/README.md)

## Lição seguinte

[Engenharia de contexto para agentes de IA](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->