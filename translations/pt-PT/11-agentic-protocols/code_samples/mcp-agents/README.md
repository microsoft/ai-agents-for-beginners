# Criar sistemas de comunicação entre agentes com MCP

> Este exemplo utiliza o SDK Python do MCP 2.3.0 para demonstrar HTTP streamable, atualizações de progresso, elicitação humana e um arquivo de eventos em memória. Não mantém sessões de cliente entre reinícios do processo. Não é utilizada amostragem iniciada pelo servidor; ligue diretamente a um fornecedor de modelos quando o servidor precisar de conteúdo gerado por modelos.

O MCP oferece uma forma padrão de os anfitriões se ligarem a ferramentas e dados. Este exemplo centra-se nos padrões atuais do SDK para HTTP streamable, notificações de progresso e elicitação. Para obter orientações atuais sobre a integração com o Agent Framework, consulte o [guia de migração do MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

O cliente autónomo utiliza `ClientSession` para demonstrar diretamente callbacks de progresso e elicitação ao nível do protocolo. Isto é diferente de injetar uma sessão de baixo nível numa ferramenta MCP do Agent Framework; para ferramentas MCP geridas pelo framework, utilize o fluxo de `mcp.Client` ciclo de vida de alto nível descrito no guia de migração.

## O equívoco sobre/agentes e ferramentas

À medida que mais programadores exploram ferramentas com comportamentos agênticos (funcionam durante longos períodos, podem necessitar de informações adicionais a meio da execução, etc.), é comum pensar erradamente que o MCP é inadequado, sobretudo porque os primeiros exemplos da sua primitiva de ferramentas se centravam em padrões simples de pedido e resposta.

As ferramentas MCP podem suportar comportamentos agênticos de longa duração quando o anfitrião e o servidor implementam as funcionalidades relevantes do protocolo:

- **Transmissão em fluxo e resultados parciais**: Atualizações de progresso em tempo real durante a execução
- **Reprodução de eventos**: Um servidor pode disponibilizar um arquivo de eventos para fluxos de reconexão suportados; o arquivo deste exemplo está em memória e não é persistente.
- **Persistência**: Os recursos persistentes podem manter o estado das tarefas entre reinícios do servidor, quando são suportados por armazenamento persistente.
- **Várias interações**: A elicitação permite que um servidor solicite informações a uma pessoa. Para conteúdo gerado por modelos, chame diretamente um fornecedor em vez de iniciar novas integrações de amostragem iniciadas pelo servidor.

Estas funcionalidades podem ser combinadas para permitir aplicações agênticas complexas e multiagente, todas implementadas sobre o protocolo MCP.

Para referência, chamaremos agente a uma «ferramenta» disponibilizada num servidor MCP. Isto pressupõe a existência de uma aplicação anfitriã que implementa um cliente MCP, estabelece uma sessão com o servidor MCP e pode chamar o agente.

## O que torna uma ferramenta MCP «agêntica»?

Antes de avançarmos para a implementação, vamos estabelecer quais as capacidades de infraestrutura necessárias para suportar agentes de longa duração.

> Definiremos um agente como uma entidade capaz de operar autonomamente durante períodos prolongados e de executar tarefas complexas que podem exigir várias interações ou ajustes com base em feedback em tempo real.

### 1. Transmissão em fluxo e resultados parciais

Os padrões tradicionais de pedido e resposta não são adequados a tarefas de longa duração. Os agentes têm de fornecer:

- Atualizações de progresso em tempo real
- Resultados intermédios

**Suporte do MCP**: As notificações de atualização de recursos permitem transmitir resultados parciais, embora seja necessário conceber cuidadosamente a solução para evitar conflitos com o modelo de pedido/resposta 1:1 do JSON-RPC.

| Funcionalidade                    | Caso de utilização                                                                                                                                                                       | Suporte do MCP                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Atualizações de progresso em tempo real | O utilizador pede uma tarefa de migração de uma base de código. O agente transmite o progresso: «10% - A analisar dependências... 25% - A converter ficheiros TypeScript... 50% - A atualizar importações...»          | ✅ Notificações de progresso                                                                  |
| Resultados parciais            | A tarefa «Gerar um livro» transmite resultados parciais, por exemplo: 1) Esboço do arco narrativo, 2) Lista de capítulos, 3) Cada capítulo à medida que fica concluído. O anfitrião pode inspecionar, cancelar ou redirecionar a tarefa em qualquer fase. | ✅ As notificações podem ser «alargadas» para incluir resultados parciais; consulte as propostas nas PR 383 e 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figura 1:</strong> Este diagrama ilustra como um agente MCP transmite atualizações de progresso em tempo real e resultados parciais à aplicação anfitriã durante uma tarefa de longa duração, permitindo ao utilizador acompanhar a execução em tempo real.
</div>

```mermaid
sequenceDiagram
    participant User
    participant Host as Host App<br/>(MCP Client)
    participant Server as MCP Server<br/>(Agent Tool)

    User->>Host: Start long task
    Host->>Server: Call agent_tool()

    loop Progress Updates
        Server-->>Host: Progress + partial results
        Host-->>User: Stream updates
    end

    Server-->>Host: ✅ Final result
    Host-->>User: Complete
```

### 2. Retoma

Os agentes têm de lidar adequadamente com interrupções de rede:

- Voltar a ligar após (a) desconexão do cliente
- Continuar a partir do ponto em que ficaram (a reentrega de mensagens)

**Suporte do MCP**: O HTTP streamable pode reproduzir eventos armazenados quando o servidor disponibiliza um arquivo de eventos. O `SimpleEventStore` deste repositório está em memória, pelo que o seu conteúdo se perde quando o servidor é encerrado. Os exemplos de cliente do SDK 2.x aqui apresentados abrangem ligações ativas; não mantêm os IDs de sessão do cliente nem retomam um processo de cliente após um reinício.

| Funcionalidade      | Caso de utilização                                                                                                                                                   | Suporte do MCP                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Reprodução de eventos | Um cliente volta a ligar-se enquanto o servidor ainda está em execução e pede os eventos posteriores a um ID de evento armazenado. | ✅ O HTTP streamable pode reproduzir eventos quando está configurado um arquivo de eventos; este exemplo utiliza armazenamento em memória. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figura 2:</strong> Este diagrama mostra o padrão de reprodução de eventos do lado do servidor. O arquivo em memória do exemplo não sobrevive ao reinício do servidor e o cliente não mantém o estado da sessão.
</div>

```mermaid
sequenceDiagram
    participant User
    participant Host as Host App<br/>(MCP Client)
    participant Server as MCP Server<br/>(Agent Tool)
    participant Store as Event Store

    User->>Host: Start task
    Host->>Server: Call tool [session: abc123]
    Server->>Store: Save events

    Note over Host,Server: 💥 Connection lost

    Host->>Server: Reconnect [session: abc123]
    Store-->>Server: Replay events
    Server-->>Host: Catch up + continue
    Host-->>User: ✅ Complete
```

### 3. Persistência

Os agentes de longa duração precisam de estado persistente:

- Os resultados sobrevivem aos reinícios do servidor
- O estado pode ser consultado fora de banda
- Acompanhamento do progresso entre sessões

**Suporte do MCP**: O MCP suporta agora um tipo de retorno de ligação a recurso para chamadas de ferramentas. Atualmente, um padrão possível consiste em conceber uma ferramenta que cria um recurso e devolve imediatamente uma ligação para esse recurso. A ferramenta pode continuar a tratar a tarefa em segundo plano e atualizar o recurso. Por sua vez, o cliente pode optar por consultar o estado deste recurso para obter resultados parciais ou completos (consoante as atualizações de recursos que o servidor fornecer) ou subscrever o recurso para receber notificações de atualização.

Uma limitação é que a consulta de recursos ou a subscrição de atualizações pode consumir recursos, com implicações à escala. Existe uma proposta da comunidade em aberto (que inclui #992) a exploração da possibilidade de incluir webhooks ou acionadores que o servidor possa chamar para notificar o cliente/aplicação anfitriã das atualizações.

| Funcionalidade    | Caso de utilização                                                                                                                                        | Suporte do MCP                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Persistência | O servidor falha durante uma tarefa de migração de dados. Os resultados e o progresso sobrevivem ao reinício; o cliente pode consultar o estado e continuar a partir do recurso persistente. | ✅ Ligações a recursos com armazenamento persistente e notificações de estado |

Atualmente, um padrão comum consiste em conceber uma ferramenta que cria um recurso e devolve imediatamente uma ligação para esse recurso. A ferramenta pode tratar a tarefa em segundo plano, emitir notificações de recursos que servem como atualizações de progresso ou incluem resultados parciais e atualizar o conteúdo do recurso conforme necessário.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figura 3:</strong> Este diagrama demonstra como os agentes MCP utilizam recursos persistentes e notificações de estado para garantir que as tarefas de longa duração sobrevivem aos reinícios do servidor, permitindo aos clientes consultar o progresso e obter resultados mesmo após falhas.
</div>

```mermaid
sequenceDiagram
    participant User
    participant Host as Host App<br/>(MCP Client)
    participant Server as MCP Server<br/>(Agent Tool)
    participant DB as Persistent Storage

    User->>Host: Start task
    Host->>Server: Call tool
    Server->>DB: Create resource + updates
    Server-->>Host: 🔗 Resource link

    Note over Server: 💥 Server restart

    User->>Host: Check status
    Host->>Server: Get resource
    Server->>DB: Load state
    Server-->>Host: Current progress
    Server->>DB: Complete + notify
    Host-->>User: ✅ Complete
```

### 4. Interações com várias etapas

Os agentes precisam frequentemente de informações adicionais a meio da execução:

- Esclarecimentos ou aprovações de pessoas
- Assistência de IA para decisões complexas
- Ajuste dinâmico de parâmetros

**Suporte do MCP**: A elicitação permite obter informações de pessoas. O guia de migração do Agent Framework desaconselha novas integrações de amostragem MCP iniciadas pelo servidor; quando for necessário conteúdo gerado por IA, chame diretamente o fornecedor de modelos a partir do servidor.

| Funcionalidade                 | Caso de utilização                                                                                                                                     | Suporte do MCP                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Interações com várias etapas | Um agente de reservas de viagens pede ao utilizador que confirme o preço antes de concluir a transação de reserva. | ✅ Elicitação para obter informações de pessoas |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figura 4:</strong> Este diagrama mostra como um servidor MCP pode solicitar informações a uma pessoa a meio da execução; as chamadas a modelos continuam a ser da responsabilidade do/fornecedor da aplicação.
</div>

```mermaid
sequenceDiagram
    participant User
    participant Host as Host App<br/>(MCP Client)
    participant Server as MCP Server<br/>(Agent Tool)

    User->>Host: Book flight
    Host->>Server: Call travel_agent

    Server->>Host: Elicitation: "Confirm $500?"
    Note over Host: Elicitation callback (if available)
    Host->>User: 💰 Confirm price?
    User->>Host: "Yes"
    Host->>Server: Confirmed

    Server->>Host: ✅ Flight booked
```

## Implementação de agentes de longa duração no MCP - descrição geral do código

Este exemplo utiliza o SDK Python do MCP 2.3.0 com HTTP streamable. Demonstra notificações de progresso e elicitação; o servidor também inclui um arquivo de eventos em memória para ilustrar a reprodução de eventos. O cliente interativo não mantém os IDs de sessão nem retoma após o reinício de um processo.

Em concreto, implementamos um servidor com duas ferramentas agênticas principais:

- **Agente de viagens** - Simula um serviço de reservas de viagens com confirmação de preço através de elicitação
- **Agente de investigação** - Simula um fluxo de trabalho de investigação e indica que não consulta fontes nem um modelo

Ambas as ferramentas demonstram atualizações de progresso. A ferramenta de viagens também solicita confirmação humana através de elicitação. A ferramenta de investigação evita intencionalmente a amostragem iniciada pelo servidor; os servidores de produção devem chamar diretamente o seu fornecedor de modelos.

### Conceitos principais da implementação

As secções seguintes mostram a implementação do agente no servidor e o tratamento do anfitrião no cliente para cada capacidade:

#### Transmissão em fluxo e atualizações de progresso - estado da tarefa em tempo real

A transmissão em fluxo permite que os agentes forneçam atualizações de progresso em tempo real durante tarefas de longa duração, mantendo os utilizadores informados sobre o estado da tarefa e os resultados intermédios.

**Implementação do servidor (o agente envia notificações de progresso):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**Implementação do cliente (o anfitrião recebe atualizações de progresso):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### Elicitação - solicitar informações ao utilizador

A elicitação permite que os agentes solicitem informações ao utilizador a meio da execução. É essencial para obter confirmações, esclarecimentos ou aprovações durante tarefas de longa duração.

**Implementação do servidor (o agente solicita confirmação):**

```python
# From server/server.py - Travel agent requesting price confirmation
elicit_result = await ctx.elicit(
    message=f"Please confirm the estimated price of $1200 for your trip to {destination}",
    schema=PriceConfirmationSchema,
)

if elicit_result.action == "accept":
    # Continue with booking
    logger.info("User confirmed price: %s", elicit_result.data)
elif elicit_result.action == "decline":
    # Cancel the booking
    booking_cancelled = True
```

**Implementação do cliente (o anfitrião fornece um callback de elicitação):**

```python
# From client/client.py - Client handling elicitation requests
async def elicitation_callback(context, params):
    console.print(f"💬 Server is asking for confirmation:")
    console.print(f"   {params.message}")

    response = console.input("Do you accept? (y/n): ").strip().lower()

    if response in ['y', 'yes']:
        return types.ElicitResult(
            action="accept",
            content={"confirm": True, "notes": "Confirmed by user"}
        )
    else:
        return types.ElicitResult(action="decline")

# Register the callback when creating the session
async with ClientSession(
    read_stream, write_stream,
    elicitation_callback=elicitation_callback
) as session:
```

#### Chamadas a modelos

A ferramenta de investigação deste exemplo é uma demonstração do protocolo, não um investigador de IA: simula o progresso e indica explicitamente que não consultou fontes nem um modelo. Quando um servidor precisa de conteúdo gerado por modelos, deve chamar diretamente o fornecedor configurado. O guia de migração atual do Agent Framework desaconselha novas integrações de amostragem MCP iniciadas pelo servidor.

#### Reprodução de eventos com um arquivo de eventos

O servidor passa um `EventStore` a `MCPServer.streamable_http_app` para que o transporte possa reproduzir os eventos armazenados. `SimpleEventStore` está em memória e só existe durante o tempo de vida do processo do servidor. Os clientes do SDK 2.x deste exemplo não mantêm os IDs de sessão nem retomam após o reinício de um processo de cliente.

**Implementação do arquivo de eventos (o servidor mantém o estado da sessão):**

```python
# From server/event_store.py - Simple in-memory event store
class SimpleEventStore(EventStore):
    def __init__(self):
        self._events: list[tuple[StreamId, EventId, JSONRPCMessage]] = []
        self._event_id_counter = 0

    async def store_event(self, stream_id: StreamId, message: JSONRPCMessage) -> EventId:
        """Store an event and return its ID."""
        self._event_id_counter += 1
        event_id = str(self._event_id_counter)
        self._events.append((stream_id, event_id, message))
        return event_id

    async def replay_events_after(self, last_event_id: EventId, send_callback: EventCallback) -> StreamId | None:
        """Replay events after the specified ID for resumption."""
        start_index = None
        stream_id = None
        for index, (event_stream_id, event_id, _) in enumerate(self._events):
            if event_id == last_event_id:
                start_index = index + 1
                stream_id = event_stream_id
                break

        if start_index is None:
            return None

        # Replay only later events from the session's original stream.
        for event_stream_id, event_id, message in self._events[start_index:]:
            if event_stream_id != stream_id:
                continue
            await send_callback(EventMessage(message, event_id))

        return stream_id

# From server/server.py - Passing the event store to MCPServer
def create_server_app(event_store: EventStore | None = None) -> Starlette:
    server = ResumableServer()
    return server.streamable_http_app(
        event_store=event_store,
        json_response=False,
        transport_security=security_settings,
    )

# Usage: Initialize with event store
event_store = SimpleEventStore()
app = create_server_app(event_store)
```

A aplicação anfitriã pode voltar a ligar-se e pedir a reprodução se mantiver o estado de transporte necessário. Este exemplo não implementa intencionalmente a persistência do estado no cliente; as aplicações de produção devem utilizar o ciclo de vida atual do SDK e um arquivo de tarefas persistente, em vez de copiarem um padrão antigo de ficheiro de tokens.

### Organização do código

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figura 5:</strong> Arquitetura de um sistema agêntico baseado em MCP
</div>

```mermaid
graph LR
    User([User]) -->|"Task"| Host["Host<br/>(MCP Client)"]
    Host -->|list tools| Server[MCP Server]
    Server -->|Exposes| AgentsTools[Agents as Tools]
    AgentsTools -->|Task| AgentA[Travel Agent]
    AgentsTools -->|Task| AgentB[Research Agent]

    Host -->|Monitors| StateUpdates[Progress & State Updates]
    Server -->|Publishes| StateUpdates

    class User user;
    class AgentA,AgentB agent;
    class Host,Server,StateUpdates core;
```

**Ficheiros principais:**

- **`server/server.py`** - Servidor MCP com confirmação de viagens, investigação simulada, atualizações de progresso e armazenamento opcional de eventos
- **`client/client.py`** - Cliente interativo do MCP SDK 2.x com as APIs atuais de HTTP streamable, progresso e elicitação
- **`client/long_running_client.py`** - Demonstração não interativa de notificações de progresso
- **`server/event_store.py`** - Implementações de arquivos de eventos em memória e SQLite

## Alargar o MCP à comunicação entre vários agentes

A implementação acima pode ser alargada a sistemas multiagente, aumentando a inteligência e o âmbito da aplicação anfitriã:

- **Decomposição inteligente de tarefas**: O anfitrião analisa pedidos complexos dos utilizadores e divide-os em subtarefas para diferentes agentes especializados
- **Coordenação de vários servidores**: O anfitrião mantém ligações a vários servidores MCP, cada um com diferentes capacidades agênticas
- **Gestão do estado das tarefas**: O anfitrião acompanha o progresso de várias tarefas de agentes concorrentes, gerindo dependências e sequências
- **Resiliência e novas tentativas**: O anfitrião gere falhas, implementa lógica de novas tentativas e redireciona tarefas quando os agentes ficam indisponíveis
- **Síntese de resultados**: O anfitrião combina os resultados de vários agentes em resultados finais coerentes

O anfitrião evolui de um cliente simples para um orquestrador inteligente, coordenando capacidades agênticas distribuídas e mantendo os mesmos fundamentos do protocolo MCP.

## Conclusão

As ferramentas MCP podem expor o progresso e solicitar informações ao utilizador sem assumir as responsabilidades do anfitrião relativas ao fornecedor de modelos. Mantenha explícito o estado do cliente/e do servidor e utilize armazenamento persistente quando uma tarefa tiver de sobreviver ao reinício de processos.

## Como começar

Pronto para criar o seu próprio sistema de agente para agente? Siga estes passos:

### 1. Executar a demonstração

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Comandos disponíveis no modo interativo:**

- `travel_agent` - Reservar uma viagem com confirmação do preço através de elicitação
- `research_agent` - Simular um fluxo de trabalho de investigação (não são consultadas fontes nem modelos)
- `list` - Mostrar todas as ferramentas disponíveis
- `help` - Mostrar a ajuda detalhada dos comandos
- `quit` - Sair do cliente

Execute a demonstração curta de progresso noutro terminal com:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

O arquivo de eventos em memória perde-se quando o servidor é encerrado. O exemplo não retoma um cliente após o reinício de um processo.

### 2. Explorar e alargar

- **Explore os exemplos**: Consulte este [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **Junte-se à comunidade**: Participe nas discussões sobre MCP no GitHub
- **Experimente**: Comece com uma ferramenta simples e adicione notificações de progresso, elicitação e coordenação multiagente

Isto demonstra como o MCP permite comportamentos inteligentes dos agentes, mantendo a simplicidade baseada em ferramentas.

De um modo geral, a especificação do protocolo MCP está a evoluir rapidamente; recomenda-se ao leitor que consulte o sítio Web da documentação oficial para obter as atualizações mais recentes - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->