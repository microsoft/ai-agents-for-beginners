# Utilizar protocolos agentivos (MCP, A2A e NLWeb)

[![Protocolos agentivos](../../../translated_images/pt-PT/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Clique na imagem acima para ver o vídeo desta lição)_

À medida que aumenta a utilização de agentes de IA, também cresce a necessidade de protocolos que garantam a normalização, a segurança e o apoio à inovação aberta. Nesta lição, abordaremos 3 protocolos que procuram responder a esta necessidade: o Model Context Protocol (MCP), Agent to Agent (A2A) e Natural Language Web (NLWeb).

## Introdução

Nesta lição, iremos abordar:

• Como o **MCP** permite que os agentes de IA acedam a ferramentas e dados externos para concluir tarefas dos utilizadores.

• Como o **A2A** permite a comunicação e a colaboração entre diferentes agentes de IA.

• Como o **NLWeb** disponibiliza interfaces de linguagem natural em qualquer site, permitindo que os agentes de IA descubram e interajam com o conteúdo.

## Objetivos de aprendizagem

• **Identificar** a finalidade principal e as vantagens do MCP, A2A e NLWeb no contexto dos agentes de IA.

• **Explicar** como cada protocolo facilita a comunicação e a interação entre LLMs, ferramentas e outros agentes.

• **Reconhecer** os diferentes papéis que cada protocolo desempenha na criação de sistemas agentivos complexos.

## Model Context Protocol

O **Model Context Protocol (MCP)** é uma norma aberta que proporciona uma forma normalizada para as aplicações disponibilizarem contexto e ferramentas aos LLMs. Isto permite criar um «adaptador universal» para diferentes fontes de dados e ferramentas, às quais os agentes de IA podem ligar-se de forma consistente.

Vejamos os componentes do MCP, as vantagens em relação à utilização direta de APIs e um exemplo de como os agentes de IA poderão utilizar um servidor MCP.

### Componentes principais do MCP

O MCP utiliza uma **arquitetura cliente-servidor** e os componentes principais são:

• **Hosts** são aplicações de LLM (por exemplo, um editor de código como o VSCode) que iniciam as ligações a um servidor MCP.

• **Clientes** são componentes da aplicação anfitriã que mantêm ligações individuais aos servidores.

• **Servidores** são programas leves que disponibilizam capacidades específicas.

O protocolo inclui três primitivas principais, que correspondem às capacidades de um servidor MCP:

• **Ferramentas**: São ações ou funções discretas que um agente de IA pode invocar para executar uma tarefa. Por exemplo, um serviço meteorológico poderá disponibilizar uma ferramenta «obter meteorologia», ou um servidor de comércio eletrónico poderá disponibilizar uma ferramenta «comprar produto». Os servidores MCP anunciam o nome, a descrição e o esquema de entrada/e saída de cada ferramenta na lista das respetivas capacidades.

• **Recursos**: São dados ou documentos só de leitura que um servidor MCP pode disponibilizar e que os clientes podem obter a pedido. Os exemplos incluem conteúdo de ficheiros, registos de bases de dados ou ficheiros de registo. Os recursos podem ser texto (como código ou JSON) ou dados binários (como imagens ou PDFs).

• **Pedidos**: São modelos predefinidos que fornecem sugestões de pedidos e permitem fluxos de trabalho mais complexos.

### Vantagens do MCP

O MCP oferece vantagens significativas para os agentes de IA:

• **Descoberta dinâmica de ferramentas**: Os agentes podem receber dinamicamente de um servidor uma lista das ferramentas disponíveis, juntamente com descrições das respetivas funções. Isto contrasta com as APIs tradicionais, que muitas vezes exigem programação estática para integrações, o que significa que qualquer alteração à API requer atualizações ao código. O MCP oferece uma abordagem de «integrar uma vez», proporcionando maior adaptabilidade.

• **Interoperabilidade entre LLMs**: O MCP funciona com diferentes LLMs, proporcionando flexibilidade para substituir os modelos principais e avaliar qual oferece melhor desempenho.

• **Segurança normalizada**: O MCP inclui um método de autenticação normalizado, melhorando a escalabilidade ao adicionar acesso a outros servidores MCP. É mais simples do que gerir diferentes chaves e tipos de autenticação para várias APIs tradicionais.

### Exemplo de MCP

![Diagrama do MCP](../../../translated_images/pt-PT/mcp-diagram.e4ca1cbd551444a1.webp)

Imagine que um utilizador pretende reservar um voo utilizando um assistente de IA com tecnologia MCP.

1. **Ligação**: O assistente de IA (o cliente MCP) liga-se a um servidor MCP disponibilizado por uma companhia aérea.

2. **Descoberta de ferramentas**: O cliente pergunta ao servidor MCP da companhia aérea: «Que ferramentas tem disponíveis?» O servidor responde com ferramentas como «pesquisar voos» e «reservar voos».

3. **Invocação de ferramentas**: Em seguida, pede ao assistente de IA: «Procura um voo de Portland para Honolulu, por favor.» O assistente de IA, utilizando o seu LLM, identifica que precisa de invocar a ferramenta «pesquisar voos» e transmite os parâmetros relevantes (origem, destino) ao servidor MCP.

4. **Execução e resposta**: O servidor MCP, funcionando como um invólucro, efetua a chamada propriamente dita à API interna de reservas da companhia aérea. Em seguida, recebe as informações do voo (por exemplo, dados JSON) e envia-as de volta ao assistente de IA.

5. **Interação adicional**: O assistente de IA apresenta as opções de voo. Depois de selecionar um voo, o assistente poderá invocar a ferramenta «reservar voo» no mesmo servidor MCP, concluindo a reserva.

## Protocolo Agent-to-Agent (A2A)

Enquanto o MCP se centra na ligação de LLMs a ferramentas, o protocolo **Agent-to-Agent (A2A) vai** mais longe, ao permitir a comunicação e a colaboração entre diferentes agentes de IA. O A2A liga agentes de IA de diferentes organizações, ambientes e conjuntos tecnológicos para concluir uma tarefa partilhada.

Vamos analisar os componentes e as vantagens do A2A, juntamente com um exemplo da sua aplicação na nossa aplicação de viagens.

O [bloco de notas travel-agent](./code_samples/11-a2a-agent-framework.ipynb) transmite mensagens entre agentes num único processo Python. Utiliza a [configuração normal do curso](../00-course-setup/README.md), e não um cliente ou servidor A2A.

Para ligar a um agente A2A remoto, instale os [requisitos A2A opcionais](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) no mesmo ambiente. Na raiz do repositório, execute `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`Isto instala o adaptador de pré-visualização da Microsoft `agent-framework-a2a` e a biblioteca de protocolo compatível. Consulte `a2a-sdk` para ver um exemplo de cliente. [Ligar a um agente A2A](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) para ver um exemplo de cliente.

### Componentes principais do A2A

O A2A centra-se em permitir a comunicação entre agentes e em fazê-los colaborar para concluir uma subtarefa do utilizador. Cada componente do protocolo contribui para isso:

#### Cartão do agente

À semelhança de um servidor MCP que partilha uma lista de ferramentas, um cartão do agente contém:
- O nome do agente.
- Uma **descrição das tarefas gerais** que realiza.
- Uma **lista de competências específicas** com descrições que ajudam outros agentes (ou até utilizadores humanos) a perceber quando e por que motivo poderão querer invocar esse agente.
- O **URL do ponto final atual** do agente
- A **versão** e as **capacidades** do agente, como respostas em fluxo contínuo e notificações push.

#### Executor do agente

O executor do agente é responsável por **transmitir o contexto da conversa do utilizador ao agente remoto**, O agente remoto precisa deste contexto para compreender a tarefa a concluir. Num servidor A2A, um agente utiliza o seu próprio modelo de linguagem de grande dimensão (LLM) para analisar os pedidos recebidos e executar tarefas utilizando as suas próprias ferramentas internas.

#### Artefacto

Quando um agente remoto conclui a tarefa pedida, o resultado do seu trabalho é criado como um artefacto. Um artefacto **contém o resultado do trabalho do agente**, uma **descrição do que foi concluído**, e o **contexto textual** que é transmitido através do protocolo. Depois de o artefacto ser enviado, a ligação ao agente remoto é encerrada até voltar a ser necessária.

#### Fila de eventos

Este componente é utilizado para **gerir atualizações e transmitir mensagens**. É particularmente importante em sistemas agentivos de produção, para evitar que a ligação entre agentes seja encerrada antes da conclusão de uma tarefa, sobretudo quando esta pode demorar muito tempo.

### Vantagens do A2A

• **Colaboração melhorada**: Permite que agentes de diferentes fornecedores e plataformas interajam, partilhem contexto e colaborem, facilitando a automatização fluida entre sistemas que, tradicionalmente, não estão ligados entre si.

• **Flexibilidade na seleção de modelos**: Cada agente A2A pode decidir que LLM utiliza para responder aos pedidos, permitindo otimizar ou ajustar os modelos para cada agente, ao contrário de uma ligação a um único LLM em alguns cenários MCP.

• **Autenticação integrada**: A autenticação está integrada diretamente no protocolo A2A, proporcionando uma estrutura de segurança robusta para as interações entre agentes.

### Exemplo de A2A

![Diagrama do A2A](../../../translated_images/pt-PT/A2A-Diagram.8666928d648acc26.webp)

Vamos desenvolver o nosso cenário de reserva de viagens, desta vez utilizando A2A.

1. **Pedido do utilizador a vários agentes**: Um utilizador interage com um cliente A2A «Travel Agent»/— talvez dizendo: «Reserva uma viagem completa a Honolulu para a próxima semana, incluindo voos, hotel e automóvel de aluguer».

2. **Orquestração pelo Travel Agent**: O Travel Agent recebe este pedido complexo. Utiliza o seu LLM para analisar a tarefa e determinar que precisa de interagir com outros agentes especializados.

3. **Comunicação entre agentes**: Em seguida, o Travel Agent utiliza o protocolo A2A para se ligar a agentes a jusante, como um «Airline Agent», um «Hotel Agent» e um «Car Rental Agent», criados por diferentes empresas.

4. **Execução de tarefas delegadas**: O Travel Agent envia tarefas específicas a estes agentes especializados (por exemplo, «Encontrar voos para Honolulu», «Reservar um hotel», «Alugar um automóvel»). Cada um destes agentes especializados, que executa os seus próprios LLMs e utiliza as suas próprias ferramentas (que poderão ser, elas próprias, servidores MCP), realiza a sua parte específica da reserva.

5. **Resposta consolidada**: Quando todos os agentes a jusante concluem as suas tarefas, o Travel Agent reúne os resultados (detalhes dos voos, confirmação do hotel e reserva do automóvel de aluguer) e envia ao utilizador uma resposta completa, em formato de conversa.

## Web de linguagem natural (NLWeb)

Há muito que os sites são a principal forma de os utilizadores acederem a informações e dados na Internet.

Vamos analisar os diferentes componentes do NLWeb, as vantagens do NLWeb e um exemplo do funcionamento do NLWeb na nossa aplicação de viagens.

### Componentes do NLWeb

- **Aplicação NLWeb (Código do serviço principal)**: O sistema que processa perguntas em linguagem natural. Liga as diferentes partes da plataforma para gerar respostas. Pode ser entendido como o **motor que alimenta as funcionalidades de linguagem natural** de um site.

- **Protocolo NLWeb**: Este é um **conjunto básico de regras para a interação em linguagem natural** com um site. Devolve respostas em formato JSON (muitas vezes utilizando o Schema.org). O seu objetivo é criar uma base simples para a «Web de IA», tal como o HTML tornou possível partilhar documentos online.

- **Servidor MCP (Ponto final do Model Context Protocol)**: Cada implementação do NLWeb também funciona como um **servidor MCP**. Isto significa que pode **partilhar ferramentas (como um método «perguntar») e dados** com outros sistemas de IA. Na prática, isto torna o conteúdo e as funcionalidades do site acessíveis a agentes de IA, permitindo que o site passe a fazer parte do «ecossistema de agentes» mais vasto.

- **Modelos de incorporação**: Estes modelos são utilizados para **converter o conteúdo do site em representações numéricas chamadas vetores** (incorporações). Estes vetores captam o significado de uma forma que os computadores podem comparar e pesquisar. São armazenados numa base de dados especial, e os utilizadores podem escolher o modelo de incorporação que pretendem utilizar.

- **Base de dados vetorial (Mecanismo de recuperação)**: Esta base de dados **armazena as incorporações do conteúdo do site**. Quando alguém faz uma pergunta, o NLWeb consulta a base de dados vetorial para encontrar rapidamente as informações mais relevantes. Apresenta uma lista rápida de respostas possíveis, ordenadas por semelhança. O NLWeb funciona com diferentes sistemas de armazenamento vetorial, como Qdrant, Snowflake, Milvus, Azure AI Search e Elasticsearch.

### NLWeb na prática

![NLWeb](../../../translated_images/pt-PT/nlweb-diagram.c1e2390b310e5fe4.webp)

Consideremos novamente o nosso site de reservas de viagens, desta vez com tecnologia NLWeb.

1. **Ingestão de dados**: Os catálogos de produtos existentes do site de viagens (por exemplo, listagens de voos, descrições de hotéis e pacotes turísticos) são formatados com Schema.org ou carregados através de feeds RSS. As ferramentas do NLWeb ingerem estes dados estruturados, criam incorporações e armazenam-nas numa base de dados vetorial local ou remota.

2. **Consulta em linguagem natural (Pessoa)**: Um utilizador visita o site e, em vez de navegar pelos menus, escreve numa interface de conversação: «Encontra um hotel familiar em Honolulu, com piscina, para a próxima semana».

3. **Processamento pelo NLWeb**: A aplicação NLWeb recebe esta consulta. Envia-a para um LLM para a interpretar e, ao mesmo tempo, pesquisa na sua base de dados vetorial listagens de hotéis relevantes.

4. **Resultados precisos**: O LLM ajuda a interpretar os resultados da pesquisa na base de dados, identificar as melhores correspondências com base nos critérios «familiar», «piscina» e «Honolulu» e, em seguida, formular uma resposta em linguagem natural. É essencial que a resposta se refira a hotéis reais do catálogo do site, evitando informações inventadas.

5. **Interação com agentes de IA**: Uma vez que o NLWeb funciona como um servidor MCP, um agente de viagens externo com IA também poderia ligar-se à instância NLWeb deste site. O agente de IA poderia então utilizar o `ask` método MCP para consultar diretamente o site: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. A instância NLWeb processaria a consulta, utilizando a sua base de dados de informações sobre restaurantes (se estivesse carregada), e devolveria uma resposta JSON estruturada.

### Tem mais perguntas sobre MCP/A2A/ou NLWeb?

Junte-se ao [Discord do Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conhecer outros formandos, participar em sessões de atendimento e obter respostas às suas perguntas sobre agentes de IA.

## Recursos

- [MCP para principiantes](https://aka.ms/mcp-for-beginners)  
- [Ferramentas MCP do Agent Framework](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Migrar para o MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [Repositório do NLWeb](https://github.com/nlweb-ai/NLWeb)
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