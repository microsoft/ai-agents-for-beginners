# Usando protocolos agênticos (MCP, A2A e NLWeb)

[![Protocolos agênticos](../../../translated_images/pt-BR/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Clique na imagem acima para assistir ao vídeo desta aula)_

À medida que o uso de agentes de IA cresce, também aumenta a necessidade de protocolos que garantam a padronização, a segurança e apoiem a inovação aberta. Nesta aula, abordaremos 3 protocolos que buscam atender a essa necessidade: Model Context Protocol (MCP), Agent to Agent (A2A) e Natural Language Web (NLWeb).

## Introdução

Nesta aula, abordaremos:

• Como o **MCP** permite que agentes de IA acessem ferramentas e dados externos para concluir tarefas dos usuários.

• Como o **A2A** possibilita a comunicação e a colaboração entre diferentes agentes de IA.

• Como o **NLWeb** leva interfaces de linguagem natural a qualquer site, permitindo que agentes de IA descubram e interajam com o conteúdo.

## Objetivos de aprendizagem

• **Identificar** o propósito central e os benefícios do MCP, do A2A e do NLWeb no contexto dos agentes de IA.

• **Explicar** como cada protocolo facilita a comunicação e a interação entre LLMs, ferramentas e outros agentes.

• **Reconhecer** os papéis distintos que cada protocolo desempenha na criação de sistemas agênticos complexos.

## Model Context Protocol

O **Model Context Protocol (MCP)** é um padrão aberto que oferece uma maneira padronizada para que aplicativos forneçam contexto e ferramentas a LLMs. Isso possibilita um “adaptador universal” para diferentes fontes de dados e ferramentas às quais os agentes de IA podem se conectar de maneira consistente.

Vamos analisar os componentes do MCP, seus benefícios em comparação com o uso direto de APIs e um exemplo de como os agentes de IA podem usar um servidor MCP.

### Componentes principais do MCP

O MCP funciona com uma **arquitetura cliente-servidor** e seus principais componentes são:

• **Hosts** são aplicativos de LLM (por exemplo, um editor de código como o VSCode) que iniciam as conexões com um servidor MCP.

• **Clientes** são componentes do aplicativo host que mantêm conexões individuais com os servidores.

• **Servidores** são programas leves que expõem recursos específicos.

O protocolo inclui três primitivas principais, que correspondem aos recursos de um servidor MCP:

• **Ferramentas**: São ações ou funções específicas que um agente de IA pode chamar para executar uma ação. Por exemplo, um serviço meteorológico pode disponibilizar uma ferramenta “consultar clima”, ou um servidor de comércio eletrônico pode disponibilizar uma ferramenta “comprar produto”. Os servidores MCP anunciam o nome, a descrição e o esquema de entrada/e saída de cada ferramenta na lista de recursos.

• **Recursos**: São itens de dados ou documentos somente leitura que um servidor MCP pode fornecer e que os clientes podem recuperar quando necessário. Os exemplos incluem conteúdo de arquivos, registros de banco de dados ou arquivos de log. Os recursos podem ser texto (como código ou JSON) ou binários (como imagens ou PDFs).

• **Prompts**: São modelos predefinidos que fornecem sugestões de prompts e permitem fluxos de trabalho mais complexos.

### Benefícios do MCP

O MCP oferece vantagens significativas para agentes de IA:

• **Descoberta dinâmica de ferramentas**: Os agentes podem receber dinamicamente de um servidor uma lista das ferramentas disponíveis, com descrições do que elas fazem. Isso contrasta com as APIs tradicionais, que muitas vezes exigem codificação estática para integrações, ou seja, qualquer alteração na API requer atualizações no código. O MCP oferece uma abordagem de “integrar uma vez”, proporcionando maior adaptabilidade.

• **Interoperabilidade entre LLMs**: O MCP funciona com diferentes LLMs, oferecendo flexibilidade para trocar os modelos principais e avaliar qual tem melhor desempenho.

• **Segurança padronizada**: O MCP inclui um método de autenticação padrão, facilitando a escalabilidade ao adicionar acesso a outros servidores MCP. Isso é mais simples do que gerenciar diferentes chaves e tipos de autenticação para várias APIs tradicionais.

### Exemplo de MCP

![Diagrama do MCP](../../../translated_images/pt-BR/mcp-diagram.e4ca1cbd551444a1.webp)

Imagine que um usuário queira reservar um voo usando um assistente de IA com tecnologia MCP.

1. **Conexão**: O assistente de IA (o cliente MCP) se conecta a um servidor MCP fornecido por uma companhia aérea.

2. **Descoberta de ferramentas**: O cliente pergunta ao servidor MCP da companhia aérea: “Quais ferramentas estão disponíveis?” O servidor responde com ferramentas como “pesquisar voos” e “reservar voos”.

3. **Chamada de ferramenta**: Em seguida, você pede ao assistente de IA: “Pesquise um voo de Portland para Honolulu, por favor.” O assistente de IA, usando seu LLM, identifica que precisa chamar a ferramenta “pesquisar voos” e passa os parâmetros relevantes (origem, destino) para o servidor MCP.

4. **Execução e resposta**: O servidor MCP, atuando como um wrapper, faz a chamada real à API interna de reservas da companhia aérea. Em seguida, recebe as informações do voo (por exemplo, dados JSON) e as envia de volta ao assistente de IA.

5. **Interação adicional**: O assistente de IA apresenta as opções de voo. Depois que você seleciona um voo, o assistente pode chamar a ferramenta “reservar voo” no mesmo servidor MCP, concluindo a reserva.

## Protocolo de agente para agente (A2A)

Enquanto o MCP se concentra em conectar LLMs a ferramentas, o protocolo **Agent-to-Agent (A2A) vai um passo além** ao possibilitar a comunicação e a colaboração entre diferentes agentes de IA. O A2A conecta agentes de IA entre diferentes organizações, ambientes e pilhas de tecnologia para concluir uma tarefa compartilhada.

Vamos analisar os componentes e os benefícios do A2A, além de um exemplo de como ele poderia ser aplicado em nosso aplicativo de viagens.

O [notebook travel-agent](./code_samples/11-a2a-agent-framework.ipynb) transmite mensagens entre agentes em um único processo Python. Ele usa a [configuração padrão do curso](../00-course-setup/README.md), não um cliente ou servidor A2A.

Para se conectar a um agente A2A remoto, instale os [requisitos opcionais do A2A](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) no mesmo ambiente. Na raiz do repositório, execute `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`. Isso instala o `agent-framework-a2a` adaptador de pré-visualização da Microsoft e a biblioteca de protocolo `a2a-sdk` compatível. Consulte [Conectar-se a um agente A2A](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) para ver um exemplo de cliente.

### Componentes principais do A2A

O A2A se concentra em possibilitar a comunicação entre agentes e em fazer com que trabalhem juntos para concluir uma subtarefa do usuário. Cada componente do protocolo contribui para isso:

#### Cartão do agente

Assim como um servidor MCP compartilha uma lista de ferramentas, um cartão do agente contém:
- O nome do agente.
- Uma **descrição das tarefas gerais** que ele realiza.
- Uma **lista de habilidades específicas** com descrições para ajudar outros agentes (ou até mesmo usuários humanos) a entender quando e por que gostariam de chamar esse agente.
- A **URL do endpoint atual** do agente
- A **versão** e os **recursos** do agente, como respostas em streaming e notificações push.

#### Executor do agente

O executor do agente é responsável por **transmitir o contexto da conversa do usuário ao agente remoto**, O agente remoto precisa disso para entender a tarefa a ser concluída. Em um servidor A2A, um agente usa seu próprio modelo de linguagem grande (LLM) para analisar as solicitações recebidas e executar tarefas usando suas próprias ferramentas internas.

#### Artefato

Quando um agente remoto conclui a tarefa solicitada, o resultado do seu trabalho é criado como um artefato. Um artefato **contém o resultado do trabalho do agente**, uma **descrição do que foi concluído**, e o **contexto textual** transmitido pelo protocolo. Depois que o artefato é enviado, a conexão com o agente remoto é encerrada até que seja necessária novamente.

#### Fila de eventos

Este componente é usado para **gerenciar atualizações e transmitir mensagens**. Ele é particularmente importante em sistemas agênticos de produção, para evitar que a conexão entre agentes seja encerrada antes da conclusão de uma tarefa, especialmente quando ela pode demorar mais.

### Benefícios do A2A

• **Colaboração aprimorada**: Ele permite que agentes de diferentes fornecedores e plataformas interajam, compartilhem contexto e trabalhem juntos, facilitando a automação integrada entre sistemas que tradicionalmente não se conectam.

• **Flexibilidade na seleção de modelos**: Cada agente A2A pode decidir qual LLM usa para atender às solicitações, permitindo modelos otimizados ou ajustados para cada agente, ao contrário de uma única conexão com LLM em alguns cenários de MCP.

• **Autenticação integrada**: A autenticação está integrada diretamente ao protocolo A2A, fornecendo uma estrutura de segurança robusta para as interações entre agentes.

### Exemplo de A2A

![Diagrama do A2A](../../../translated_images/pt-BR/A2A-Diagram.8666928d648acc26.webp)

Vamos expandir nosso cenário de reserva de viagens, mas desta vez usando A2A.

1. **Solicitação do usuário a vários agentes**: Um usuário interage com um cliente A2A “Agente de viagens”/agente, talvez dizendo: “Reserve uma viagem completa para Honolulu na próxima semana, incluindo voos, hotel e carro alugado, por favor.”

2. **Orquestração pelo agente de viagens**: O agente de viagens recebe essa solicitação complexa. Ele usa seu LLM para raciocinar sobre a tarefa e determinar que precisa interagir com outros agentes especializados.

3. **Comunicação entre agentes**: Em seguida, o agente de viagens usa o protocolo A2A para se conectar a agentes subsequentes, como um “Agente de companhia aérea”, um “Agente de hotel” e um “Agente de locadora de veículos”, criados por empresas diferentes.

4. **Execução de tarefas delegadas**: O agente de viagens envia tarefas específicas a esses agentes especializados (por exemplo, “Encontrar voos para Honolulu”, “Reservar um hotel”, “Alugar um carro”). Cada um desses agentes especializados, executando seus próprios LLMs e usando suas próprias ferramentas (que podem ser os próprios servidores MCP), realiza sua parte específica da reserva.

5. **Resposta consolidada**: Quando todos os agentes subsequentes concluem suas tarefas, o agente de viagens reúne os resultados (detalhes do voo, confirmação do hotel, reserva do carro alugado) e envia ao usuário uma resposta abrangente, no estilo de uma conversa.

## Web em linguagem natural (NLWeb)

Há muito tempo, os sites são a principal forma de os usuários acessarem informações e dados na internet.

Vamos analisar os diferentes componentes do NLWeb, seus benefícios e um exemplo de como ele funciona, usando nosso aplicativo de viagens.

### Componentes do NLWeb

- **Aplicativo NLWeb (Código do serviço principal)**: O sistema que processa perguntas em linguagem natural. Ele conecta as diferentes partes da plataforma para criar respostas. Você pode pensar nele como o **mecanismo que alimenta os recursos de linguagem natural** de um site.

- **Protocolo NLWeb**: Este é um **conjunto básico de regras para interação em linguagem natural** com um site. Ele retorna respostas no formato JSON (geralmente usando Schema.org). Seu propósito é criar uma base simples para a “Web de IA”, assim como o HTML tornou possível compartilhar documentos online.

- **Servidor MCP (Endpoint do Model Context Protocol)**: Cada configuração do NLWeb também funciona como um **servidor MCP**. Isso significa que ela pode **compartilhar ferramentas (como um método “perguntar”) e dados** com outros sistemas de IA. Na prática, isso torna o conteúdo e os recursos do site utilizáveis por agentes de IA, permitindo que o site faça parte do “ecossistema agêntico” mais amplo.

- **Modelos de embedding**: Esses modelos são usados para **converter o conteúdo do site em representações numéricas chamadas vetores** (embeddings). Esses vetores capturam o significado de uma forma que os computadores podem comparar e pesquisar. Eles são armazenados em um banco de dados especial, e os usuários podem escolher qual modelo de embedding querem usar.

- **Banco de dados vetorial (Mecanismo de recuperação)**: Esse banco de dados **armazena os embeddings do conteúdo do site**. Quando alguém faz uma pergunta, o NLWeb verifica o banco de dados vetorial para encontrar rapidamente as informações mais relevantes. Ele fornece uma lista rápida de possíveis respostas, ordenadas por similaridade. O NLWeb funciona com diferentes sistemas de armazenamento vetorial, como Qdrant, Snowflake, Milvus, Azure AI Search e Elasticsearch.

### NLWeb na prática

![NLWeb](../../../translated_images/pt-BR/nlweb-diagram.c1e2390b310e5fe4.webp)

Considere novamente nosso site de reservas de viagens, mas desta vez com tecnologia NLWeb.

1. **Ingestão de dados**: Os catálogos de produtos existentes do site de viagens (por exemplo, listas de voos, descrições de hotéis, pacotes turísticos) são formatados usando Schema.org ou carregados por feeds RSS. As ferramentas do NLWeb ingerem esses dados estruturados, criam embeddings e os armazenam em um banco de dados vetorial local ou remoto.

2. **Consulta em linguagem natural (Humano)**: Um usuário acessa o site e, em vez de navegar pelos menus, digita em uma interface de chat: “Encontre um hotel adequado para famílias em Honolulu, com piscina, para a próxima semana.”

3. **Processamento pelo NLWeb**: O aplicativo NLWeb recebe essa consulta. Ele a envia a um LLM para interpretação e, simultaneamente, pesquisa em seu banco de dados vetorial anúncios de hotéis relevantes.

4. **Resultados precisos**: O LLM ajuda a interpretar os resultados da pesquisa no banco de dados, identificar as melhores opções com base nos critérios “adequado para famílias”, “piscina” e “Honolulu” e, em seguida, formular uma resposta em linguagem natural. É importante ressaltar que a resposta se refere a hotéis reais do catálogo do site, evitando informações inventadas.

5. **Interação com agentes de IA**: Como o NLWeb funciona como um servidor MCP, um agente de viagens de IA externo também poderia se conectar à instância do NLWeb deste site. Então, o agente de IA poderia usar o `ask` método MCP para consultar o site diretamente: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. A instância do NLWeb processaria a solicitação usando seu banco de dados de informações sobre restaurantes (se carregado), e retornaria uma resposta estruturada em JSON.

### Tem mais dúvidas sobre MCP/A2A/ou NLWeb?

Participe do [Discord do Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conhecer outros alunos, participar de sessões de atendimento e tirar suas dúvidas sobre agentes de IA.

## Recursos

- [MCP para iniciantes](https://aka.ms/mcp-for-beginners)  
- [Ferramentas MCP do Agent Framework](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Migre para o MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [Repositório NLWeb](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## Lição anterior

[Agentes de IA em produção](../10-ai-agents-production/README.md)

## Próxima lição

[Engenharia de contexto para agentes de IA](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->