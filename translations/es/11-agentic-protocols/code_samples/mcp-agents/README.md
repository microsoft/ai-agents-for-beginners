# Crear sistemas de comunicación entre agentes con MCP

> Este ejemplo utiliza MCP Python SDK 2.3.0 para mostrar Streamable HTTP, actualizaciones de progreso, solicitud de información a personas y un almacén de eventos en memoria. No conserva las sesiones del cliente al reiniciar el proceso. No se utiliza muestreo iniciado por el servidor; conecta directamente un proveedor de modelos cuando el servidor necesite contenido generado por modelos.

MCP proporciona una forma estándar para que los hosts se conecten a herramientas y datos. Este ejemplo se centra en los patrones actuales del SDK para Streamable HTTP, las notificaciones de progreso y la solicitud de información. Para obtener orientación actual sobre la integración con Agent Framework, consulta la [guía de migración de MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

El cliente independiente utiliza `ClientSession` para mostrar directamente las devoluciones de llamada de progreso y solicitud de información a nivel de protocolo. Esto es distinto de inyectar una sesión de bajo nivel en una herramienta de MCP de Agent Framework; para las herramientas de MCP gestionadas por el framework, utiliza el ciclo de vida de alto nivel `mcp.Client` descrito en la guía de migración.

## El agente/concepto erróneo sobre las herramientas

A medida que más desarrolladores exploran herramientas con comportamientos agénticos (que se ejecutan durante mucho tiempo, pueden requerir información adicional a mitad de la ejecución, etc.), existe la idea errónea de que MCP no es adecuado principalmente porque los primeros ejemplos de su primitiva de herramientas se centraban en patrones sencillos de solicitud y respuesta.

Las herramientas de MCP pueden admitir comportamientos agénticos de larga duración cuando el host y el servidor implementan las funciones de protocolo pertinentes:

- **Transmisión y resultados parciales**: Actualizaciones de progreso en tiempo real durante la ejecución
- **Reproducción de eventos**: Un servidor puede proporcionar un almacén de eventos para los flujos de reconexión compatibles; el almacén de este ejemplo está en memoria y no es persistente.
- **Persistencia**: Los recursos persistentes pueden conservar el estado de las tareas tras reiniciar el servidor si cuentan con almacenamiento persistente.
- **Varias interacciones**: La solicitud de información permite que un servidor pida datos a una persona. Para generar contenido mediante un modelo, llama directamente a un proveedor en lugar de iniciar nuevas integraciones de muestreo desde el servidor.

Estas funciones se pueden combinar para habilitar aplicaciones agénticas y multiagente complejas, todas implementadas sobre el protocolo MCP.

A efectos de referencia, llamaremos agente a una «herramienta» disponible en un servidor MCP. Esto implica la existencia de una aplicación host que implementa un cliente MCP, establece una sesión con el servidor MCP y puede llamar al agente.

## ¿Qué hace que una herramienta de MCP sea «agéntica»?

Antes de entrar en la implementación, establezcamos qué capacidades de infraestructura se necesitan para admitir agentes de larga duración.

> Definiremos un agente como una entidad capaz de operar de forma autónoma durante períodos prolongados y de abordar tareas complejas que pueden requerir múltiples interacciones o ajustes basados en comentarios en tiempo real.

### 1. Transmisión y resultados parciales

Los patrones tradicionales de solicitud y respuesta no funcionan para tareas de larga duración. Los agentes deben proporcionar:

- Actualizaciones de progreso en tiempo real
- Resultados intermedios

**Compatibilidad con MCP**: Las notificaciones de actualización de recursos permiten transmitir resultados parciales, aunque esto requiere un diseño cuidadoso para evitar conflictos con el modelo 1:1 de solicitud/y respuesta de JSON-RPC.

| Función                    | Caso de uso                                                                                                                                                                       | Compatibilidad con MCP                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Actualizaciones de progreso en tiempo real | El usuario solicita una tarea de migración de una base de código. El agente transmite el progreso: «10 %: analizando dependencias... 25 %: convirtiendo archivos TypeScript... 50 %: actualizando importaciones...»          | ✅ Notificaciones de progreso                                                                  |
| Resultados parciales            | La tarea «Generar un libro» transmite resultados parciales, por ejemplo: 1) Esquema del arco narrativo, 2) Lista de capítulos, 3) Cada capítulo a medida que se completa. El host puede inspeccionar, cancelar o redirigir la tarea en cualquier etapa. | ✅ Las notificaciones se pueden «ampliar» para incluir resultados parciales; consulta las propuestas en PR 383 y 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figura 1:</strong> Este diagrama muestra cómo un agente MCP transmite actualizaciones de progreso en tiempo real y resultados parciales a la aplicación host durante una tarea de larga duración, lo que permite al usuario supervisar la ejecución en tiempo real.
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

### 2. Reanudación

Los agentes deben gestionar las interrupciones de red sin problemas:

- Reconectarse después de una (desconexión del) cliente
- Continuar desde donde se quedaron (reenvío del mensaje)

**Compatibilidad con MCP**: Streamable HTTP puede reproducir eventos almacenados cuando el servidor proporciona un almacén de eventos. El almacén de este repositorio `SimpleEventStore` está en memoria, por lo que su contenido se pierde cuando se detiene el servidor. Los ejemplos de clientes de SDK 2.x que aparecen aquí cubren las conexiones activas; no conservan los ID de sesión del cliente ni reanudan un proceso de cliente después de reiniciarlo.

| Función      | Caso de uso                                                                                                                                                   | Compatibilidad con MCP                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Reproducción de eventos | Un cliente se vuelve a conectar mientras el servidor sigue en ejecución y solicita eventos posteriores a un ID de evento almacenado. | ✅ Streamable HTTP puede reproducir eventos si se configura un almacén de eventos; este ejemplo utiliza almacenamiento en memoria. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figura 2:</strong> Este diagrama muestra el patrón de reproducción de eventos del lado del servidor. El almacén en memoria del ejemplo no sobrevive al reinicio del servidor, y el cliente no conserva el estado de la sesión.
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

### 3. Persistencia

Los agentes de larga duración necesitan estado persistente:

- Los resultados sobreviven a los reinicios del servidor
- El estado se puede consultar por separado
- Seguimiento del progreso entre sesiones

**Compatibilidad con MCP**: MCP ahora admite un tipo de retorno de enlace a recurso para las llamadas a herramientas. Actualmente, un posible patrón consiste en diseñar una herramienta que cree un recurso y devuelva inmediatamente un enlace a este. La herramienta puede continuar trabajando en la tarea en segundo plano y actualizar el recurso. A su vez, el cliente puede consultar el estado de este recurso para obtener resultados parciales o completos (según las actualizaciones de recursos que proporcione el servidor) o suscribirse al recurso para recibir notificaciones de actualización.

Una limitación es que consultar recursos o suscribirse a actualizaciones puede consumir recursos, lo que tiene consecuencias a escala. Existe una propuesta abierta de la comunidad (que incluye #992) explorar la posibilidad de incluir webhooks o activadores que el servidor pueda invocar para notificar al cliente/host sobre las actualizaciones.

| Función    | Caso de uso                                                                                                                                        | Compatibilidad con MCP                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Persistencia | El servidor se bloquea durante una tarea de migración de datos. Los resultados y el progreso sobreviven al reinicio; el cliente puede consultar el estado y continuar desde el recurso persistente. | ✅ Enlaces a recursos con almacenamiento persistente y notificaciones de estado |

Actualmente, un patrón habitual consiste en diseñar una herramienta que cree un recurso y devuelva inmediatamente un enlace a este. La herramienta puede abordar la tarea en segundo plano, emitir notificaciones del recurso que sirvan como actualizaciones de progreso o incluyan resultados parciales, y actualizar el contenido del recurso según sea necesario.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figura 3:</strong> Este diagrama muestra cómo los agentes MCP utilizan recursos persistentes y notificaciones de estado para garantizar que las tareas de larga duración sobrevivan a los reinicios del servidor, lo que permite a los clientes consultar el progreso y recuperar resultados incluso después de fallos.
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

### 4. Interacciones de varios turnos

A menudo, los agentes necesitan información adicional a mitad de la ejecución:

- Aclaración o aprobación de una persona
- Asistencia de IA para decisiones complejas
- Ajuste dinámico de parámetros

**Compatibilidad con MCP**: La solicitud de información permite obtener datos de una persona. La guía de migración de Agent Framework desaconseja las nuevas integraciones de muestreo iniciado por el servidor; si se necesita contenido generado por IA, llama directamente al proveedor del modelo desde el servidor.

| Función                 | Caso de uso                                                                                                                                     | Compatibilidad con MCP                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Interacciones de varios turnos | Un agente de reservas de viajes solicita al usuario que confirme el precio antes de completar la transacción de reserva. | ✅ Solicitud de información a personas |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figura 4:</strong> Este diagrama muestra cómo un servidor MCP puede solicitar datos a una persona a mitad de la ejecución; las llamadas al modelo siguen siendo responsabilidad del/proveedor de la aplicación.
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

## Implementación de agentes de larga duración en MCP: descripción general del código

Este ejemplo utiliza MCP Python SDK 2.3.0 con Streamable HTTP. Muestra notificaciones de progreso y solicitud de información; el servidor también incluye un almacén de eventos en memoria para ilustrar la reproducción de eventos. El cliente interactivo no conserva los ID de sesión ni reanuda la ejecución tras reiniciar el proceso.

En concreto, implementamos un servidor con dos herramientas de agente principales:

- **Agente de viajes** - Simula un servicio de reservas de viajes con confirmación del precio mediante solicitud de información
- **Agente de investigación** - Simula un flujo de investigación e indica que no consulta fuentes ni modelos

Ambas herramientas muestran actualizaciones de progreso. La herramienta de viajes también solicita confirmación a una persona mediante la función de solicitud de información. La herramienta de investigación evita deliberadamente el muestreo iniciado por el servidor; en producción, los servidores deben llamar directamente a su proveedor de modelos.

### Conceptos clave de implementación

Las secciones siguientes muestran la implementación del agente en el servidor y la gestión en el host del lado del cliente para cada capacidad:

#### Transmisión y actualizaciones de progreso: estado de la tarea en tiempo real

La transmisión permite que los agentes proporcionen actualizaciones de progreso en tiempo real durante tareas de larga duración, manteniendo a los usuarios al tanto del estado de la tarea y de los resultados intermedios.

**Implementación del servidor (el agente envía notificaciones de progreso):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**Implementación del cliente (el host recibe actualizaciones de progreso):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### Solicitud de información: solicitar datos al usuario

La solicitud de información permite que los agentes pidan datos al usuario a mitad de la ejecución. Esto es esencial para obtener confirmaciones, aclaraciones o aprobaciones durante tareas de larga duración.

**Implementación del servidor (el agente solicita confirmación):**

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

**Implementación del cliente (el host proporciona una función de devolución de llamada para la solicitud de información):**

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

#### Llamadas a modelos

La herramienta de investigación de este ejemplo es una demostración del protocolo, no un investigador de IA: simula el progreso e indica explícitamente que no consultó fuentes ni modelos. Cuando un servidor necesita contenido generado por un modelo, debe llamar directamente al proveedor configurado. La guía de migración actual de Agent Framework desaconseja las nuevas integraciones de muestreo de MCP iniciado por el servidor.

#### Reproducción de eventos con un almacén de eventos

El servidor proporciona un `EventStore` a `MCPServer.streamable_http_app` para que el transporte pueda reproducir los eventos almacenados. `SimpleEventStore` está en memoria y solo dura mientras se ejecuta el proceso del servidor. Los clientes de SDK 2.x de este ejemplo no conservan los ID de sesión ni reanudan la ejecución tras reiniciar el proceso del cliente.

**Implementación del almacén de eventos (el servidor conserva el estado de la sesión):**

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

La aplicación host puede volver a conectarse y solicitar la reproducción si conserva el estado de transporte necesario. Este ejemplo no implementa deliberadamente la persistencia del estado en el cliente; las aplicaciones de producción deben utilizar el ciclo de vida actual del SDK y un almacén de tareas persistente, en lugar de copiar un patrón heredado de archivos de tokens.

### Organización del código

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figura 5:</strong> Arquitectura de un sistema de agentes basado en MCP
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

**Archivos clave:**

- **`server/server.py`** - Servidor MCP con confirmación de viajes, investigación simulada, actualizaciones de progreso y almacenamiento de eventos opcional
- **`client/client.py`** - Cliente interactivo de MCP SDK 2.x con las API actuales de Streamable HTTP, progreso y solicitud de información
- **`client/long_running_client.py`** - Demostración no interactiva de notificaciones de progreso
- **`server/event_store.py`** - Implementaciones de almacenes de eventos en memoria y SQLite

## Ampliación a la comunicación multiagente en MCP

La implementación anterior se puede ampliar a sistemas multiagente mejorando la inteligencia y el alcance de la aplicación host:

- **Descomposición inteligente de tareas**: El host analiza solicitudes complejas de los usuarios y las divide en subtareas para distintos agentes especializados
- **Coordinación entre varios servidores**: El host mantiene conexiones con varios servidores MCP, cada uno de los cuales expone distintas capacidades de agentes
- **Gestión del estado de las tareas**: El host realiza un seguimiento del progreso de varias tareas de agentes simultáneas y gestiona las dependencias y la secuencia
- **Resiliencia y reintentos**: El host gestiona los fallos, implementa lógica de reintento y redirige las tareas cuando los agentes dejan de estar disponibles
- **Síntesis de resultados**: El host combina los resultados de varios agentes en resultados finales coherentes

El host evoluciona de un cliente sencillo a un orquestador inteligente que coordina capacidades de agentes distribuidos y mantiene la misma base del protocolo MCP.

## Conclusión

Las herramientas de MCP pueden mostrar el progreso y solicitar datos al usuario sin asumir las responsabilidades del host como proveedor de modelos. Mantén explícito el estado del cliente/y del servidor, y utiliza almacenamiento persistente cuando una tarea deba sobrevivir al reinicio de un proceso.

## Primeros pasos

¿Listo para crear tu propio sistema de agente a agente? Sigue estos pasos:

### 1. Ejecuta la demostración

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Comandos disponibles en el modo interactivo:**

- `travel_agent` - Reserva un viaje con confirmación del precio mediante solicitud de información
- `research_agent` - Simula un flujo de investigación (no se consultan fuentes ni modelos)
- `list` - Muestra todas las herramientas disponibles
- `help` - Muestra la ayuda detallada de los comandos
- `quit` - Sale del cliente

Ejecuta la breve demostración de progreso en otra terminal con:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

El almacén de eventos en memoria se pierde cuando se detiene el servidor. El ejemplo no reanuda un cliente después de reiniciar un proceso.

### 2. Explora y amplía

- **Explora los ejemplos**: Consulta este [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **Únete a la comunidad**: Participa en los debates sobre MCP en GitHub
- **Experimenta**: Empieza con una herramienta sencilla y añade notificaciones de progreso, solicitud de información y coordinación multiagente

Esto demuestra cómo MCP permite comportamientos inteligentes de los agentes, a la vez que mantiene la simplicidad basada en herramientas.

En general, la especificación del protocolo MCP está evolucionando rápidamente; se recomienda al lector consultar el sitio web de documentación oficial para conocer las actualizaciones más recientes - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->