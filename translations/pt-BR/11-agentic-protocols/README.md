# Usando protocolos agênticos (MCP, A2A e NLWeb)

[![Protocolos agênticos](../../../translated_images/pt-BR/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Clique na imagem acima para assistir ao vídeo desta lição)_

À medida que o uso de agentes de IA cresce, também aumenta a necessidade de protocolos que garantam padronização e segurança, além de apoiar a inovação aberta. Nesta lição, abordaremos 3 protocolos que buscam atender a essa necessidade: Model Context Protocol (MCP), Agent to Agent (A2A) e Natural Language Web (NLWeb).

## Introdução

Nesta lição, abordaremos:

• Como o **MCP** permite que agentes de IA acessem ferramentas e dados externos para concluir tarefas dos usuários.

•  Como o **A2A** possibilita a comunicação e a colaboração entre diferentes agentes de IA.

• Como o **NLWeb** leva interfaces de linguagem natural a qualquer site, permitindo que agentes de IA descubram e interajam com o conteúdo.

## Objetivos de aprendizagem

• **Identificar** o propósito central e os benefícios do MCP, A2A e NLWeb no contexto de agentes de IA.

• **Explicar** como cada protocolo facilita a comunicação e a interação entre LLMs, ferramentas e outros agentes.

• **Reconhecer** os papéis distintos que cada protocolo desempenha na criação de sistemas agênticos complexos.

## Model Context Protocol

O **Model Context Protocol (MCP)** é um padrão aberto que fornece uma maneira padronizada para que aplicações disponibilizem contexto e ferramentas aos LLMs. Isso possibilita um "adaptador universal" para diferentes fontes de dados e ferramentas às quais os agentes de IA podem se conectar de maneira consistente.

Vamos analisar os componentes do MCP, seus benefícios em comparação com o uso direto de APIs e um exemplo de como agentes de IA podem usar um servidor MCP.

### Componentes principais do MCP

O MCP opera em uma **arquitetura cliente-servidor**, e seus componentes principais são:

• **Hosts** são aplicações de LLM (por exemplo, um editor de código como o VSCode) que iniciam as conexões com um servidor MCP.

• **Clientes** são componentes dentro da aplicação host que mantêm conexões individuais com os servidores.

• **Servidores** são programas leves que expõem recursos específicos.

O protocolo inclui três primitivas principais, que são os recursos de um servidor MCP:

• **Ferramentas**: são ações ou funções específicas que um agente de IA pode chamar para executar uma ação. Por exemplo, um serviço meteorológico pode expor uma ferramenta "consultar previsão do tempo", ou um servidor de comércio eletrônico pode expor uma ferramenta "comprar produto". Os servidores MCP anunciam o nome, a descrição e o esquema de entrada/saída de cada ferramenta em sua lista de recursos.

• **Recursos**: são itens de dados ou documentos somente leitura que um servidor MCP pode fornecer, e que os clientes podem recuperar sob demanda. Alguns exemplos incluem conteúdo de arquivos, registros de banco de dados ou arquivos de log. Os recursos podem ser texto (como código ou JSON) ou binários (como imagens ou PDFs).

• **Prompts**: são modelos predefinidos que fornecem sugestões de prompts, permitindo fluxos de trabalho mais complexos.

### Benefícios do MCP

O MCP oferece vantagens significativas para agentes de IA:

• **Descoberta dinâmica de ferramentas**: os agentes podem receber dinamicamente de um servidor uma lista de ferramentas disponíveis, juntamente com descrições do que elas fazem. Isso contrasta com as APIs tradicionais, que geralmente exigem codificação estática para integrações, o que significa que qualquer alteração na API exige atualizações no código. O MCP oferece uma abordagem de "integre uma vez", resultando em maior adaptabilidade.

• **Interoperabilidade entre LLMs**: o MCP funciona com diferentes LLMs, oferecendo flexibilidade para trocar os modelos principais e avaliar qual oferece melhor desempenho.

• **Segurança padronizada**: o MCP inclui um método de autenticação padrão, melhorando a escalabilidade ao adicionar acesso a outros servidores MCP. Isso é mais simples do que gerenciar diferentes chaves e tipos de autenticação para várias APIs tradicionais.

### Exemplo de MCP

![Diagrama do MCP](../../../translated_images/pt-BR/mcp-diagram.e4ca1cbd551444a1.webp)

Imagine que um usuário queira reservar um voo usando um assistente de IA com tecnologia MCP.

1. **Conexão**: o assistente de IA (o cliente MCP) se conecta a um servidor MCP fornecido por uma companhia aérea.

2. **Descoberta de ferramentas**: o cliente pergunta ao servidor MCP da companhia aérea: "Quais ferramentas você tem disponíveis?" O servidor responde com ferramentas como "pesquisar voos" e "reservar voos".

3. **Invocação de ferramenta**: em seguida, você pede ao assistente de IA: "Pesquise um voo de Portland para Honolulu, por favor." O assistente de IA, usando seu LLM, identifica que precisa chamar a ferramenta "pesquisar voos" e envia os parâmetros relevantes (origem, destino) ao servidor MCP.

4. **Execução e resposta**: o servidor MCP, atuando como um wrapper, faz a chamada efetiva à API interna de reservas da companhia aérea. Em seguida, recebe as informações do voo (por exemplo, dados JSON) e as envia de volta ao assistente de IA.

5. **Interação adicional**: o assistente de IA apresenta as opções de voo. Depois que você seleciona um voo, o assistente pode invocar a ferramenta "reservar voo" no mesmo servidor MCP, concluindo a reserva.

## Agent-to-Agent Protocol (A2A)

Enquanto o MCP se concentra em conectar LLMs a ferramentas, o **protocolo Agent-to-Agent (A2A)** vai além, possibilitando a comunicação e a colaboração entre diferentes agentes de IA. O A2A conecta agentes de IA entre diferentes organizações, ambientes e pilhas tecnológicas para concluir uma tarefa compartilhada.

Vamos examinar os componentes e benefícios do A2A, além de um exemplo de como ele poderia ser aplicado em nossa aplicação de viagens.

O [notebook do agente de viagens](./code_samples/11-a2a-agent-framework.ipynb) passa mensagens entre agentes em um único processo Python. Ele usa a [configuração padrão do curso](../00-course-setup/README.md), não um cliente ou servidor A2A.

Para se conectar a um agente A2A remoto, instale os [requisitos opcionais do A2A](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) no mesmo ambiente. Na raiz do repositório, execute `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`. Isso instala o adaptador de prévia da Microsoft `agent-framework-a2a` e a biblioteca de protocolo compatível `a2a-sdk`. Consulte [Conectar-se a um agente A2A](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) para ver um exemplo de cliente.

### Componentes principais do A2A

O A2A se concentra em possibilitar a comunicação entre agentes e em fazê-los trabalhar juntos para concluir uma subtarefa do usuário. Cada componente do protocolo contribui para isso:

#### Cartão do agente

De forma semelhante a como um servidor MCP compartilha uma lista de ferramentas, um cartão do agente contém:
- O nome do agente .
- Uma **descrição das tarefas gerais** que ele realiza.
- Uma **lista de habilidades específicas** com descrições para ajudar outros agentes (ou até mesmo usuários humanos) a entender quando e por que deveriam chamar esse agente.
- O **URL do endpoint atual** do agente
- A **versão** e os **recursos** do agente, como respostas em streaming e notificações push.

#### Executor do agente

O executor do agente é responsável por **passar o contexto da conversa do usuário para o agente remoto**; o agente remoto precisa disso para entender a tarefa que deve ser concluída. Em um servidor A2A, um agente usa seu próprio Large Language Model (LLM) para analisar solicitações recebidas e executar tarefas usando suas próprias ferramentas internas.

#### Artefato

Depois que um agente remoto conclui a tarefa solicitada, seu produto de trabalho é criado como um artefato. Um artefato **contém o resultado do trabalho do agente**, uma **descrição do que foi concluído** e o **contexto de texto** enviado pelo protocolo. Após o envio do artefato, a conexão com o agente remoto é fechada até que seja necessária novamente.

#### Fila de eventos

Esse componente é usado para **gerenciar atualizações e passar mensagens**. Ele é especialmente importante em sistemas agênticos em produção, para evitar que a conexão entre agentes seja fechada antes da conclusão de uma tarefa, sobretudo quando as tarefas podem levar mais tempo para serem concluídas.

### Benefícios do A2A

• **Colaboração aprimorada**: permite que agentes de diferentes fornecedores e plataformas interajam, compartilhem contexto e trabalhem juntos, facilitando a automação contínua entre sistemas que tradicionalmente não eram conectados.

• **Flexibilidade na seleção de modelos**: cada agente A2A pode decidir qual LLM usar para atender às solicitações, permitindo modelos otimizados ou ajustados para cada agente, ao contrário de uma única conexão com LLM em alguns cenários de MCP.

• **Autenticação integrada**: a autenticação está integrada diretamente ao protocolo A2A, fornecendo uma estrutura de segurança robusta para as interações entre agentes.

### Exemplo de A2A

![Diagrama do A2A](../../../translated_images/pt-BR/A2A-Diagram.8666928d648acc26.webp)

Vamos desenvolver nosso cenário de reserva de viagens, mas desta vez usando A2A.

1. **Solicitação do usuário a um sistema multiagente**: um usuário interage com um cliente/agente A2A chamado "Agente de viagens", talvez dizendo: "Reserve uma viagem completa para Honolulu na próxima semana, incluindo voos, hotel e carro alugado".

2. **Orquestração pelo agente de viagens**: o agente de viagens recebe essa solicitação complexa. Ele usa seu LLM para raciocinar sobre a tarefa e determinar que precisa interagir com outros agentes especializados.

3. **Comunicação entre agentes**: em seguida, o agente de viagens usa o protocolo A2A para se conectar a agentes subsequentes, como um "Agente de companhia aérea", um "Agente de hotel" e um "Agente de aluguel de carros", criados por diferentes empresas.

4. **Execução de tarefas delegadas**: o agente de viagens envia tarefas específicas a esses agentes especializados (por exemplo, "Encontrar voos para Honolulu", "Reservar um hotel", "Alugar um carro"). Cada um desses agentes especializados, executando seus próprios LLMs e utilizando suas próprias ferramentas (que podem ser os próprios servidores MCP), realiza sua parte específica da reserva.

5. **Resposta consolidada**: quando todos os agentes subsequentes concluem suas tarefas, o agente de viagens compila os resultados (detalhes do voo, confirmação do hotel, reserva do carro) e envia uma resposta abrangente, em estilo de conversa, de volta ao usuário.

## Natural Language Web (NLWeb)

Há muito tempo, os sites são a principal maneira de os usuários acessarem informações e dados na internet.

Vamos analisar os diferentes componentes do NLWeb, seus benefícios e um exemplo de como o NLWeb funciona em nossa aplicação de viagens.

### Componentes do NLWeb

- **Aplicação NLWeb (código do serviço principal)**: o sistema que processa perguntas em linguagem natural. Ele conecta as diferentes partes da plataforma para criar respostas. Você pode pensar nele como o **mecanismo que fornece os recursos de linguagem natural** de um site.

- **Protocolo NLWeb**: este é um **conjunto básico de regras para interação em linguagem natural** com um site. Ele envia respostas no formato JSON (geralmente usando Schema.org). Seu objetivo é criar uma base simples para a “Web de IA”, assim como o HTML tornou possível compartilhar documentos online.

- **Servidor MCP (endpoint do Model Context Protocol)**: cada configuração do NLWeb também funciona como um **servidor MCP**. Isso significa que ela pode **compartilhar ferramentas (como um método “ask”) e dados** com outros sistemas de IA. Na prática, isso torna o conteúdo e os recursos do site utilizáveis por agentes de IA, permitindo que o site se torne parte do “ecossistema de agentes” mais amplo.

- **Modelos de embedding**: esses modelos são usados para **converter o conteúdo do site em representações numéricas chamadas vetores** (embeddings). Esses vetores capturam o significado de uma maneira que os computadores podem comparar e pesquisar. Eles são armazenados em um banco de dados especial, e os usuários podem escolher qual modelo de embedding desejam usar.

- **Banco de dados vetorial (mecanismo de recuperação)**: esse banco de dados **armazena os embeddings do conteúdo do site**. Quando alguém faz uma pergunta, o NLWeb consulta o banco de dados vetorial para encontrar rapidamente as informações mais relevantes. Ele fornece uma lista rápida de respostas possíveis, classificadas por similaridade. O NLWeb funciona com diferentes sistemas de armazenamento vetorial, como Qdrant, Snowflake, Milvus, Azure AI Search e Elasticsearch.

### NLWeb por exemplo

![NLWeb](../../../translated_images/pt-BR/nlweb-diagram.c1e2390b310e5fe4.webp)

Considere novamente nosso site de reservas de viagens, mas desta vez com tecnologia NLWeb.

1. **Ingestão de dados**: os catálogos de produtos existentes do site de viagens (por exemplo, listas de voos, descrições de hotéis, pacotes turísticos) são formatados usando Schema.org ou carregados por meio de feeds RSS. As ferramentas do NLWeb ingerem esses dados estruturados, criam embeddings e os armazenam em um banco de dados vetorial local ou remoto.

2. **Consulta em linguagem natural (humano)**: um usuário visita o site e, em vez de navegar pelos menus, digita em uma interface de chat: "Encontre um hotel em Honolulu adequado para famílias, com piscina, para a próxima semana".

3. **Processamento do NLWeb**: a aplicação NLWeb recebe essa consulta. Ela envia a consulta a um LLM para compreendê-la e, ao mesmo tempo, pesquisa em seu banco de dados vetorial anúncios de hotéis relevantes.

4. **Resultados precisos**: o LLM ajuda a interpretar os resultados da pesquisa no banco de dados, identificar as melhores correspondências com base nos critérios "adequado para famílias", "piscina" e "Honolulu" e, em seguida, formular uma resposta em linguagem natural. É fundamental que a resposta se refira a hotéis reais do catálogo do site, evitando informações inventadas.

5. **Interação com agente de IA**: como o NLWeb funciona como um servidor MCP, um agente de viagens externo de IA também poderia se conectar à instância do NLWeb deste site. O agente de IA poderia então usar o método MCP `ask` para consultar o site diretamente: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. A instância do NLWeb processaria a consulta, utilizando seu banco de dados de informações sobre restaurantes (se carregado), e retornaria uma resposta JSON estruturada.

### Ainda tem dúvidas sobre MCP/A2A/NLWeb?

Participe do [Discord do Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conhecer outros estudantes, participar de sessões de atendimento e obter respostas às suas dúvidas sobre agentes de IA.

## Recursos

- [MCP para iniciantes](https://aka.ms/mcp-for-beginners)  
- [Ferramentas MCP do Agent Framework](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Migre para o SDK MCP 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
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