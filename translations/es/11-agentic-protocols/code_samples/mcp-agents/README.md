# Construyendo Sistemas de Comunicación Agente a Agente con MCP

> Este ejemplo utiliza el SDK de Python de MCP 2.3.0 para mostrar HTTP Streamable, actualizaciones de progreso, solicitudes de intervención humana y un almacén de eventos en memoria. No conserva las sesiones del cliente tras reiniciar el proceso. No se utiliza el muestreo iniciado por el servidor; conecta directamente un proveedor de modelos cuando el servidor necesite contenido generado por modelos.

MCP proporciona una forma estándar para que los hosts se conecten a herramientas y datos. Este ejemplo se centra en los patrones actuales del SDK para Streamable HTTP, las notificaciones de progreso y la solicitud de información. Para obtener orientación actual sobre la integración con Agent Framework, consulta la [guía de migración de MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

El cliente independiente usa `ClientSession` para demostrar directamente el progreso a nivel de protocolo y las devoluciones de llamada de elicitación. Esto es independiente de inyectar una sesión de bajo nivel en una herramienta MCP de Agent Framework; para las herramientas MCP administradas por el framework, usa el ciclo de vida de alto nivel `mcp.Client` descrito en la guía de migración.

## La Idea Errónea sobre Agente/Herramienta

A medida que más desarrolladores exploran herramientas con comportamientos agenticos (ejecutarse durante largos períodos, puede requerir entrada adicional durante la ejecución, etc.), una idea errónea común es que MCP no es adecuado principalmente porque los ejemplos tempranos de sus herramientas primitivas se centraban en patrones simples de solicitud-respuesta.

Las herramientas MCP pueden admitir comportamientos de agentes de larga duración cuando el host y el servidor implementan las funciones pertinentes del protocolo:

- **Transmisión y resultados parciales**: Actualizaciones del progreso en tiempo real durante la ejecución
- **Reproducción de eventos**: Un servidor puede proporcionar un almacén de eventos para los flujos de reconexión compatibles; el almacén de este ejemplo está en memoria y no es persistente.
- **Persistencia**: Los recursos persistentes pueden conservar el estado de las tareas entre reinicios del servidor cuando cuentan con almacenamiento persistente.
- **Varios turnos**: La solicitud de información permite que un servidor solicite la intervención de una persona. Para el contenido generado por modelos, llama directamente a un proveedor en lugar de iniciar nuevas integraciones de muestreo iniciadas por el servidor.

Estas características pueden combinarse para habilitar aplicaciones agenticas y multi-agente complejas, todas desplegadas sobre el protocolo MCP.

Como referencia, nos referiremos a un agente como una "herramienta" que está disponible en un servidor MCP. Esto implica la existencia de una aplicación anfitriona que implementa un cliente MCP que establece una sesión con el servidor MCP y puede llamar al agente.

## ¿Qué Hace que una Herramienta MCP sea "Agentica"?

Antes de profundizar en la implementación, establezcamos qué capacidades de infraestructura se necesitan para soportar agentes de larga duración.

> Definiremos un agente como una entidad que puede operar autónomamente durante períodos extendidos, capaz de manejar tareas complejas que pueden requerir múltiples interacciones o ajustes basados en retroalimentación en tiempo real.

### 1. Streaming y Resultados Parciales

Los patrones tradicionales de solicitud-respuesta no funcionan para tareas de larga duración. Los agentes necesitan proporcionar:

- Actualizaciones de progreso en tiempo real
- Resultados intermedios

**Soporte MCP**: Las notificaciones de actualización de recursos permiten transmitir resultados parciales en streaming, aunque esto requiere un diseño cuidadoso para evitar conflictos con el modelo 1:1 de solicitud/respuesta de JSON-RPC.

| Característica              | Caso de Uso                                                                                                                                                                    | Soporte MCP                                                                              |
| -------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- |
| Actualizaciones en Tiempo Real | El usuario solicita una tarea de migración de código. El agente transmite el progreso: "10 % - Analizando dependencias... 25 % - Convirtiendo archivos TypeScript... 50 % - Actualizando importaciones..." | ✅ Notificaciones de progreso                                                            |
| Resultados Parciales        | Tarea "Generar un libro" transmite resultados parciales, p. ej., 1) Esquema del arco narrativo, 2) Lista de capítulos, 3) Cada capítulo a medida que se completa. El anfitrión puede inspeccionar, cancelar o redirigir en cualquier etapa. | ✅ Las notificaciones pueden "extenderse" para incluir resultados parciales, ver propuestas en PR 383, 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figura 1:</strong> Este diagrama ilustra cómo un agente MCP transmite actualizaciones de progreso en tiempo real y resultados parciales a la aplicación anfitriona durante una tarea de larga duración, permitiendo al usuario monitorizar la ejecución en tiempo real.
</div>

```mermaid
sequenceDiagram
    participant User
    participant Host as Aplicación Anfitriona<br/>(Cliente MCP)
    participant Server as Servidor MCP<br/>(Herramienta Agent)

    User->>Host: Iniciar tarea larga
    Host->>Server: Llamar a agent_tool()

    loop Actualizaciones de progreso
        Server-->>Host: Progreso + resultados parciales
        Host-->>User: Transmitir actualizaciones
    end

    Server-->>Host: ✅ Resultado final
    Host-->>User: Completar
```

### 2. Reanudabilidad

Los agentes deben manejar interrupciones de red de forma elegante:

- Reconectarse tras desconexión (cliente)
- Continuar desde donde quedaron (reenvío de mensajes)

**Compatibilidad con MCP**: HTTP transmisible puede reproducir eventos almacenados cuando el servidor proporciona un almacén de eventos. `SimpleEventStore` de este repositorio está en memoria, por lo que su contenido se pierde cuando se detiene el servidor. Los ejemplos de cliente del SDK 2.x aquí cubren conexiones activas; no conservan los ID de sesión del cliente ni reanudan un proceso del cliente después de reiniciarse.

| Característica | Caso de uso                                                                                                                                                   | Soporte MCP                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Reproducción de eventos | Un cliente se vuelve a conectar mientras el servidor sigue en ejecución y solicita eventos posteriores a un ID de evento almacenado. | ✅ Streamable HTTP puede reproducir eventos cuando se configura un almacén de eventos; este ejemplo usa almacenamiento en memoria. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figura 2:</strong> Este diagrama muestra el patrón de reproducción de eventos en el servidor. El almacén en memoria del ejemplo no sobrevive al reinicio del servidor, y su cliente no conserva el estado de la sesión.
</div>

```mermaid
sequenceDiagram
    participant User
    participant Host as Aplicación Host<br/>(Cliente MCP)
    participant Server as Servidor MCP<br/>(Herramienta Agente)
    participant Store as Almacén de Eventos

    User->>Host: Iniciar tarea
    Host->>Server: Llamar herramienta [sesión: abc123]
    Server->>Store: Guardar eventos

    Note over Host,Server: 💥 Conexión perdida

    Host->>Server: Reconectar [sesión: abc123]
    Store-->>Server: Reproducir eventos
    Server-->>Host: Ponerse al día + continuar
    Host-->>User: ✅ Completo
```

### 3. Durabilidad

Los agentes de larga duración necesitan estado persistente:

- Los resultados sobreviven a reinicios del servidor
- El estado puede recuperarse fuera de banda
- Seguimiento de progreso a través de sesiones

**Soporte MCP**: MCP ahora soporta un tipo de retorno de enlace de recurso para llamadas a herramientas. Hoy en día, un patrón posible es diseñar una herramienta que crea un recurso y devuelve inmediatamente un enlace de recurso. La herramienta puede continuar abordando la tarea en segundo plano y actualizar el recurso. A su vez, el cliente puede optar por hacer polling del estado de este recurso para obtener resultados parciales o completos (basados en qué actualizaciones de recurso provee el servidor) o suscribirse al recurso para recibir notificaciones de actualización.

Una limitación aquí es que hacer polling de recursos o suscribirse a actualizaciones puede consumir recursos con implicaciones a escala. Existe una propuesta comunitaria abierta (incluyendo #992) que explora la posibilidad de incluir webhooks o disparadores que el servidor pueda llamar para notificar al cliente/aplicación anfitriona sobre actualizaciones.

| Característica | Caso de Uso                                                                                                                                          | Soporte MCP                                                     |
| ------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------- |
| Durabilidad   | El servidor falla durante una tarea de migración de datos. Los resultados y progreso sobreviven al reinicio, el cliente puede chequear estado y continuar desde recurso persistente. | ✅ Enlaces de recursos con almacenamiento persistente y notificaciones de estado |

Hoy en día, un patrón común es diseñar una herramienta que crea un recurso y devuelve inmediatamente un enlace de recurso. La herramienta puede en segundo plano abordar la tarea, emitir notificaciones de recurso que sirven como actualizaciones de progreso o incluyen resultados parciales, y actualizar el contenido del recurso según sea necesario.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figura 3:</strong> Este diagrama demuestra cómo los agentes MCP usan recursos persistentes y notificaciones de estado para asegurar que las tareas de larga duración sobrevivan a reinicios de servidor, permitiendo a los clientes verificar el progreso y obtener resultados incluso después de fallos.
</div>

```mermaid
sequenceDiagram
    participant User
    participant Host as Aplicación Anfitriona<br/>(Cliente MCP)
    participant Server as Servidor MCP<br/>(Herramienta de Agente)
    participant DB as Almacenamiento Persistente

    User->>Host: Iniciar tarea
    Host->>Server: Llamar a la herramienta
    Server->>DB: Crear recurso + actualizaciones
    Server-->>Host: 🔗 Enlace de recurso

    Note over Server: 💥 Reinicio del servidor

    User->>Host: Comprobar estado
    Host->>Server: Obtener recurso
    Server->>DB: Cargar estado
    Server-->>Host: Progreso actual
    Server->>DB: Completar + notificar
    Host-->>User: ✅ Completar
```

### 4. Interacciones Multi-Turno

Los agentes a menudo necesitan entrada adicional durante la ejecución:

- Clarificación o aprobación humana
- Asistencia AI para decisiones complejas
- Ajuste dinámico de parámetros

**Compatibilidad con MCP**: La elicitación admite entrada humana. La guía de migración de Agent Framework declara obsoletas las nuevas integraciones de muestreo iniciadas por el servidor; llame directamente al proveedor del modelo desde el servidor cuando se necesite contenido generado por IA.

| Función                | Caso de uso                                                                                                                                  | Compatibilidad con MCP                               |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Interacciones de varios turnos | Un agente de reservas de viajes solicita al usuario la confirmación del precio antes de completar la transacción de reserva. | ✅ Recopilación de información humana |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figura 4:</strong> Este diagrama muestra cómo un servidor MCP puede solicitar intervención humana durante la ejecución; las llamadas al modelo siguen siendo responsabilidad de la aplicación o del proveedor.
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

## Implementando Agentes de Larga Duración en MCP - Visión General del Código

Este ejemplo usa MCP Python SDK 2.3.0 con Streamable HTTP. Demuestra las notificaciones de progreso y la elicitación; el servidor también incluye un almacén de eventos en memoria para ilustrar la reproducción de eventos. El cliente interactivo no conserva los ID de sesión ni reanuda la sesión después de reiniciar el proceso.

Específicamente, implementamos un servidor con dos herramientas agentes principales:

- **Agente de viajes** - Simula un servicio de reservas de viajes con confirmación de precios mediante elicitación
- **Agente de investigación** - Simula un flujo de trabajo de investigación e informa que no consulta fuentes ni un modelo

Ambas herramientas muestran actualizaciones del progreso. La herramienta de viajes también solicita confirmación humana mediante elicitación. La herramienta de investigación evita intencionadamente el muestreo iniciado por el servidor; los servidores de producción deberían llamar directamente a su proveedor de modelos.

### Conceptos Clave de la Implementación

Las siguientes secciones muestran la implementación del agente en el lado servidor y la gestión del anfitrión en el lado cliente para cada capacidad:

#### Streaming y Actualizaciones de Progreso - Estado de Tareas en Tiempo Real

El streaming permite a los agentes proporcionar actualizaciones en tiempo real del progreso durante tareas de larga duración, manteniendo a los usuarios informados sobre el estado de la tarea y resultados intermedios.

**Implementación del Servidor (el agente envía notificaciones de progreso):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**Implementación del Cliente (el anfitrión recibe actualizaciones de progreso):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### Elicitación - Solicitar Entrada del Usuario

La elicitación permite a los agentes solicitar entrada del usuario durante la ejecución. Esto es esencial para confirmaciones, clarificaciones o aprobaciones durante tareas de larga duración.

**Implementación del Servidor (el agente solicita confirmación):**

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

**Implementación del Cliente (el anfitrión provee la devolución de llamada para la elicitación):**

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

#### Llamadas al modelo

La herramienta de investigación de este ejemplo es una demostración del protocolo, no un investigador de IA: simula el progreso e informa explícitamente que no consultó fuentes ni un modelo. Cuando un servidor necesite contenido generado por un modelo, llama directamente al proveedor configurado. La guía de migración actual de Agent Framework desaconseja las nuevas integraciones de muestreo MCP iniciadas por el servidor.

#### Reproducción de eventos con un almacén de eventos

El servidor pasa un `EventStore` a `MCPServer.streamable_http_app` para que el transporte pueda reproducir los eventos almacenados. `SimpleEventStore` está en memoria y solo dura mientras exista el proceso del servidor. Los clientes del SDK 2.x de este ejemplo no conservan los ID de sesión ni reanudan la sesión tras reiniciar un proceso cliente.

**Implementación del Event Store (el servidor mantiene el estado de la sesión):**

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

La aplicación principal puede volver a conectarse y solicitar la repetición si conserva el estado de transporte necesario. Este ejemplo no implementa intencionalmente la persistencia de estado en el cliente; las aplicaciones de producción deberían usar el ciclo de vida actual del SDK y un almacén persistente de tareas en lugar de copiar un patrón heredado de archivo de tokens.

### Organización del Código

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Figura 5:</strong> Arquitectura del sistema de agentes basado en MCP
</div>

```mermaid
graph LR
    User([Usuario]) -->|"Tarea"| Host["Host<br/>(Cliente MCP)"]
    Host -->|listar herramientas| Server[Servidor MCP]
    Server -->|Expone| AgentsTools[Agentes como Herramientas]
    AgentsTools -->|Tarea| AgentA[Agente de Viajes]
    AgentsTools -->|Tarea| AgentB[Agente de Investigación]

    Host -->|Supervisa| StateUpdates[Actualizaciones de Progreso y Estado]
    Server -->|Publica| StateUpdates

    class User user;
    class AgentA,AgentB agent;
    class Host,Server,StateUpdates core;
```

**Archivos Clave:**

- **`server/server.py`** - Servidor MCP con confirmación de viajes, investigación simulada, actualizaciones de progreso y almacenamiento opcional de eventos
- **`client/client.py`** - Cliente interactivo del SDK MCP 2.x con las API actuales de HTTP Streamable, progreso y solicitud de información
- **`client/long_running_client.py`** - Demostración no interactiva de notificaciones de progreso
- **`server/event_store.py`** - Implementaciones de almacenes de eventos en memoria y SQLite

## Extensión a Comunicación Multi-Agente en MCP

La implementación anterior puede extenderse a sistemas multi-agente mejorando la inteligencia y alcance de la aplicación anfitriona:

- **Descomposición Inteligente de Tareas**: El anfitrión analiza solicitudes complejas del usuario y las divide en subtareas para diferentes agentes especializados
- **Coordinación Multi-Servidor**: El anfitrión mantiene conexiones a múltiples servidores MCP, cada uno exponiendo diferentes capacidades de agentes
- **Gestión del Estado de Tareas**: El anfitrión sigue el progreso de múltiples tareas concurrentes de agentes, manejando dependencias y secuencias
- **Resiliencia y Reintentos**: El anfitrión gestiona fallos, implementa lógica de reintentos y rerutear tareas cuando agentes no están disponibles
- **Síntesis de Resultados**: El anfitrión combina salidas de múltiples agentes en resultados finales coherentes

El anfitrión evoluciona de un cliente simple a un orquestador inteligente, coordinando capacidades distribuidas de agentes mientras mantiene la misma base del protocolo MCP.

## Conclusión

Las herramientas MCP pueden mostrar el progreso y solicitar información al usuario sin asumir las responsabilidades del host como proveedor del modelo. Mantén explícito el estado del cliente y del servidor, y usa almacenamiento persistente cuando una tarea deba sobrevivir a los reinicios del proceso.

## Primeros Pasos

¿Listo para construir tu propio sistema agent2agent? Sigue estos pasos:

### 1. Ejecutar la Demo

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Comandos disponibles en modo interactivo:**

- `travel_agent` - Reserva viajes con confirmación del precio mediante elicitación
- `research_agent` - Simula un flujo de investigación (no se consultan fuentes ni modelos)
- `list` - Muestra todas las herramientas disponibles
- `help` - Muestra la ayuda detallada de los comandos
- `quit` - Sale del cliente

Ejecuta la breve demostración de progreso en otra terminal con:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

El almacén de eventos en memoria se pierde cuando se detiene el servidor. El ejemplo no reanuda un cliente después de reiniciar el proceso.

### 2. Explorar y ampliar

- **Explora los ejemplos**: Echa un vistazo a [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **Únete a la comunidad**: Participa en los debates sobre MCP en GitHub
- **Experimenta**: Empieza con una herramienta sencilla y añade notificaciones de progreso, solicitudes de información y coordinación entre varios agentes

Esto demuestra cómo MCP permite comportamientos inteligentes de agentes mientras mantiene la simplicidad basada en herramientas.

En general, la especificación del protocolo MCP está evolucionando rápidamente; se recomienda al lector revisar el sitio oficial de documentación para las actualizaciones más recientes - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->