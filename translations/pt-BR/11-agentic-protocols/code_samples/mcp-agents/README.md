# Criando sistemas de comunicação agente a agente com MCP

> Este exemplo usa o MCP Python SDK 2.3.0 para demonstrar Streamable HTTP, atualizações de progresso, elicitação humana e um armazenamento de eventos em memória. Ele não persiste sessões do cliente entre reinicializações do processo. Não se usa amostragem iniciada pelo servidor; conecte diretamente um provedor de modelos quando o servidor precisar de conteúdo gerado por modelo.

O MCP oferece uma maneira padrão para que os hosts se conectem a ferramentas e dados. Este exemplo se concentra nos padrões atuais do SDK para Streamable HTTP, notificações de progresso e elicitação. Para obter orientações atuais sobre a integração com o Agent Framework, consulte o [guia de migração do MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

O cliente independente usa `ClientSession` para demonstrar diretamente os callbacks de progresso e elicitação no nível do protocolo. Isso é diferente de injetar uma sessão de baixo nível em uma ferramenta MCP do Agent Framework; para ferramentas MCP gerenciadas pelo framework, use o `mcp.Client` ciclo de vida de alto nível descrito no guia de migração.

## O equívoco sobre agentes/e ferramentas

À medida que mais desenvolvedores exploram ferramentas com comportamentos agênticos (que são executadas por longos períodos, podem exigir informações adicionais durante a execução etc.), é comum pensar equivocadamente que o MCP é inadequado, principalmente porque os primeiros exemplos da primitiva de ferramentas se concentravam em padrões simples de solicitação e resposta.

As ferramentas MCP podem dar suporte a comportamentos agênticos de longa duração quando o host e o servidor implementam os recursos relevantes do protocolo:

- **Transmissão e resultados parciais**: Atualizações de progresso em tempo real durante a execução
- **Reprodução de eventos**: Um servidor pode fornecer um armazenamento de eventos para fluxos de reconexão compatíveis; o armazenamento deste exemplo é em memória e não é durável.
- **Durabilidade**: Recursos persistentes podem manter o estado da tarefa entre reinicializações do servidor quando respaldados por armazenamento durável.
- **Várias interações**: A elicitação permite que um servidor solicite informações a uma pessoa. Para obter conteúdo gerado por modelo, chame um provedor diretamente em vez de iniciar novas integrações de amostragem pelo servidor.

Esses recursos podem ser combinados para viabilizar aplicações agênticas e multiagente complexas, todas implantadas sobre o protocolo MCP.

Para referência, chamaremos de "ferramenta" um agente disponível em um servidor MCP. Isso pressupõe a existência de um aplicativo host que implemente um cliente MCP, estabeleça uma sessão com o servidor MCP e possa chamar o agente.

## O que torna uma ferramenta MCP "agêntica"?

Antes de entrar na implementação, vamos estabelecer quais recursos de infraestrutura são necessários para dar suporte a agentes de longa duração.

> Definiremos um agente como uma entidade capaz de operar de forma autônoma por períodos prolongados e lidar com tarefas complexas que podem exigir várias interações ou ajustes com base em feedback em tempo real.

### 1. Transmissão e resultados parciais

Os padrões tradicionais de solicitação e resposta não funcionam para tarefas de longa duração. Os agentes precisam fornecer:

- Atualizações de progresso em tempo real
- Resultados intermediários

**Suporte do MCP**: As notificações de atualização de recursos permitem transmitir resultados parciais, embora isso exija um projeto cuidadoso para evitar conflitos com o modelo de solicitação 1:1 do JSON-RPC/e resposta.

| Recurso                    | Caso de uso                                                                                                                                                                       | Suporte do MCP                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Atualizações de progresso em tempo real | O usuário solicita uma tarefa de migração de base de código. O agente transmite o progresso: "10% - Analisando dependências... 25% - Convertendo arquivos TypeScript... 50% - Atualizando imports..."          | ✅ Notificações de progresso                                                                  |
| Resultados parciais            | A tarefa "Gerar um livro" transmite resultados parciais, por exemplo, 1) Esboço do arco narrativo, 2) Lista de capítulos, 3) Cada capítulo à medida que é concluído. O host pode inspecionar, cancelar ou redirecionar em qualquer etapa. | ✅ As notificações podem ser "estendidas" para incluir resultados parciais; consulte as propostas nos PRs 383 e 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figura 1:</strong> Este diagrama ilustra como um agente MCP transmite atualizações de progresso em tempo real e resultados parciais ao aplicativo host durante uma tarefa de longa duração, permitindo que o usuário acompanhe a execução em tempo real.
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

### 2. Capacidade de retomada

Os agentes precisam lidar bem com interrupções de rede:

- Reconectar após a (desconexão do) cliente
- Continuar de onde pararam após a (reentrega da mensagem)

**Suporte do MCP**: O Streamable HTTP pode reproduzir eventos armazenados quando o servidor fornece um armazenamento de eventos. O `SimpleEventStore` deste repositório é em memória, portanto seu conteúdo é perdido quando o servidor para. Os exemplos de cliente do SDK 2.x aqui abrangem conexões ativas; eles não persistem IDs de sessão do cliente nem retomam um processo do cliente após uma reinicialização.

| Recurso      | Caso de uso                                                                                                                                                   | Suporte do MCP                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Reprodução de eventos | Um cliente se reconecta enquanto o servidor ainda está em execução e solicita os eventos posteriores a um ID de evento armazenado. | ✅ O Streamable HTTP pode reproduzir eventos quando um armazenamento de eventos está configurado; este exemplo usa armazenamento em memória. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figura 2:</strong> Este diagrama mostra o padrão de reprodução de eventos no lado do servidor. O armazenamento em memória do exemplo não sobrevive à reinicialização do servidor, e o cliente não persiste o estado da sessão.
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

### 3. Durabilidade

Agentes de longa duração precisam de estado persistente:

- Os resultados sobrevivem a reinicializações do servidor
- O status pode ser recuperado fora de banda
- Acompanhamento do progresso entre sessões

**Suporte do MCP**: Agora o MCP oferece um tipo de retorno de link para recurso em chamadas de ferramentas. Atualmente, um padrão possível é projetar uma ferramenta que crie um recurso e retorne imediatamente um link para ele. A ferramenta pode continuar a tratar a tarefa em segundo plano e atualizar o recurso. Por sua vez, o cliente pode optar por consultar o estado desse recurso para obter resultados parciais ou completos (com base nas atualizações de recurso fornecidas pelo servidor) ou assinar o recurso para receber notificações de atualização.

Uma limitação é que consultar recursos ou assinar atualizações pode consumir recursos, com implicações em escala. Há uma proposta aberta da comunidade (que inclui #992) explorar a possibilidade de incluir webhooks ou acionadores que o servidor possa chamar para notificar o cliente/aplicativo host sobre atualizações.

| Recurso    | Caso de uso                                                                                                                                        | Suporte do MCP                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Durabilidade | O servidor falha durante uma tarefa de migração de dados. Os resultados e o progresso sobrevivem à reinicialização; o cliente pode verificar o status e continuar a partir do recurso persistente. | ✅ Links para recursos com armazenamento persistente e notificações de status |

Atualmente, um padrão comum é projetar uma ferramenta que crie um recurso e retorne imediatamente um link para ele. A ferramenta pode tratar a tarefa em segundo plano, emitir notificações do recurso que funcionam como atualizações de progresso ou incluem resultados parciais e atualizar o conteúdo do recurso conforme necessário.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figura 3:</strong> Este diagrama demonstra como agentes MCP usam recursos persistentes e notificações de status para garantir que tarefas de longa duração sobrevivam a reinicializações do servidor, permitindo que os clientes verifiquem o progresso e recuperem resultados mesmo após falhas.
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

### 4. Interações de várias etapas

Muitas vezes, os agentes precisam de informações adicionais durante a execução:

- Esclarecimento ou aprovação de uma pessoa
- Assistência de IA para decisões complexas
- Ajuste dinâmico de parâmetros

**Suporte do MCP**: A elicitação permite obter informações de uma pessoa. O guia de migração do Agent Framework desaconselha novas integrações de amostragem MCP iniciadas pelo servidor; chame diretamente o provedor de modelos a partir do servidor quando precisar de conteúdo gerado por IA.

| Recurso                 | Caso de uso                                                                                                                                     | Suporte do MCP                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Interações de várias etapas | Um agente de reservas de viagem solicita ao usuário a confirmação do preço antes de concluir a transação da reserva. | ✅ Elicitação para obter informações de uma pessoa |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figura 4:</strong> Este diagrama mostra como um servidor MCP pode solicitar informações de uma pessoa durante a execução; as chamadas de modelo continuam sendo responsabilidade do/provedor do aplicativo.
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

## Implementação de agentes de longa duração no MCP - visão geral do código

Este exemplo usa o MCP Python SDK 2.3.0 com Streamable HTTP. Ele demonstra notificações de progresso e elicitação; o servidor também inclui um armazenamento de eventos em memória para ilustrar a reprodução de eventos. O cliente interativo não persiste IDs de sessão nem retoma a execução após a reinicialização de um processo.

Especificamente, implementamos um servidor com duas ferramentas principais de agente:

- **Agente de viagens** - Simula um serviço de reservas de viagem com confirmação de preço por meio de elicitação
- **Agente de pesquisa** - Simula um fluxo de trabalho de pesquisa e informa que não consulta fontes nem um modelo

As duas ferramentas demonstram atualizações de progresso. A ferramenta de viagens também solicita confirmação humana por meio de elicitação. A ferramenta de pesquisa evita intencionalmente a amostragem iniciada pelo servidor; servidores de produção devem chamar diretamente o provedor de modelos.

### Principais conceitos de implementação

As seções a seguir mostram a implementação do agente no servidor e o tratamento no host do lado do cliente para cada recurso:

#### Transmissão e atualizações de progresso - status da tarefa em tempo real

A transmissão permite que os agentes forneçam atualizações de progresso em tempo real durante tarefas de longa duração, mantendo os usuários informados sobre o status da tarefa e os resultados intermediários.

**Implementação do servidor (o agente envia notificações de progresso):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**Implementação do cliente (o host recebe atualizações de progresso):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### Elicitação - solicitação de informações do usuário

A elicitação permite que os agentes solicitem informações do usuário durante a execução. Isso é essencial para confirmações, esclarecimentos ou aprovações durante tarefas de longa duração.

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

**Implementação do cliente (o host fornece um callback de elicitação):**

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

#### Chamadas de modelo

A ferramenta de pesquisa deste exemplo é uma demonstração do protocolo, não um pesquisador de IA: ela simula o progresso e informa explicitamente que não consultou fontes nem um modelo. Quando um servidor precisa de conteúdo gerado por modelo, deve chamar diretamente o provedor configurado. O guia de migração atual do Agent Framework desaconselha novas integrações de amostragem MCP iniciadas pelo servidor.

#### Reprodução de eventos com um armazenamento de eventos

O servidor passa um `EventStore` para o `MCPServer.streamable_http_app` para que o transporte possa reproduzir os eventos armazenados. `SimpleEventStore` é mantido em memória e dura apenas enquanto o processo do servidor está em execução. Os clientes do SDK 2.x neste exemplo não persistem IDs de sessão nem retomam a execução após a reinicialização de um processo do cliente.

**Implementação do armazenamento de eventos (o servidor mantém o estado da sessão):**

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

O aplicativo host pode se reconectar e solicitar a reprodução quando mantém o estado de transporte necessário. Este exemplo não implementa intencionalmente a persistência de estado no lado do cliente; aplicativos de produção devem usar o ciclo de vida atual do SDK e um armazenamento durável de tarefas, em vez de copiar um padrão legado baseado em arquivo de token.

### Organização do código

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figura 5:</strong> Arquitetura de um sistema de agentes baseado em MCP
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

**Arquivos principais:**

- **`server/server.py`** - Servidor MCP com confirmação de viagem, pesquisa simulada, atualizações de progresso e armazenamento opcional de eventos
- **`client/client.py`** - Cliente interativo do MCP SDK 2.x com APIs atuais de Streamable HTTP, progresso e elicitação
- **`client/long_running_client.py`** - Demonstração não interativa de notificações de progresso
- **`server/event_store.py`** - Implementações de armazenamento de eventos em memória e SQLite

## Ampliando para a comunicação multiagente no MCP

A implementação acima pode ser ampliada para sistemas multiagente, aumentando a inteligência e o escopo do aplicativo host:

- **Decomposição inteligente de tarefas**: O host analisa solicitações complexas dos usuários e as divide em subtarefas para diferentes agentes especializados
- **Coordenação entre vários servidores**: O host mantém conexões com vários servidores MCP, cada um expondo diferentes recursos de agentes
- **Gerenciamento do estado das tarefas**: O host acompanha o progresso de várias tarefas simultâneas dos agentes, gerenciando dependências e sequenciamento
- **Resiliência e novas tentativas**: O host gerencia falhas, implementa lógica de novas tentativas e redireciona tarefas quando agentes ficam indisponíveis
- **Síntese de resultados**: O host combina as saídas de vários agentes em resultados finais coerentes

O host evolui de um cliente simples para um orquestrador inteligente, coordenando recursos distribuídos de agentes e mantendo a mesma base do protocolo MCP.

## Conclusão

As ferramentas MCP podem expor o progresso e solicitar informações do usuário sem assumir as responsabilidades do host em relação ao provedor de modelos. Mantenha explícito o estado do cliente/e do servidor, e use armazenamento durável quando uma tarefa precisar sobreviver à reinicialização de processos.

## Primeiros passos

Pronto para criar seu próprio sistema agente a agente? Siga estas etapas:

### 1. Execute a demonstração

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Comandos disponíveis no modo interativo:**

- `travel_agent` - Reservar viagem com confirmação de preço por meio de elicitação
- `research_agent` - Simular um fluxo de trabalho de pesquisa (nenhuma fonte ou modelo é consultado)
- `list` - Mostrar todas as ferramentas disponíveis
- `help` - Mostrar a ajuda detalhada dos comandos
- `quit` - Sair do cliente

Execute a demonstração curta de progresso em outro terminal com:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

O armazenamento de eventos em memória é perdido quando o servidor para. O exemplo não retoma um cliente após a reinicialização de um processo.

### 2. Explore e amplie

- **Explore os exemplos**: Confira este [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **Participe da comunidade**: Participe das discussões sobre MCP no GitHub
- **Experimente**: Comece com uma ferramenta simples e adicione notificações de progresso, elicitação e coordenação multiagente

Isso demonstra como o MCP possibilita comportamentos inteligentes de agentes, mantendo a simplicidade baseada em ferramentas.

De modo geral, a especificação do protocolo MCP está evoluindo rapidamente; recomenda-se que o leitor consulte o site da documentação oficial para obter as atualizações mais recentes - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->