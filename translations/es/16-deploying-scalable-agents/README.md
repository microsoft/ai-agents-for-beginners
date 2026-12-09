# Implementación de agentes escalables con Microsoft Foundry

![Implementación de agentes escalables](../../../translated_images/es/lesson-16-thumbnail.d78cace536bc5d50.webp)

Hasta este punto del curso, has creado agentes que se ejecutan en tu portátil, dentro de un cuaderno, impulsados por `az login` y un puñado de variables de entorno. Esa es exactamente la forma correcta de aprender. No es la forma adecuada de ejecutar un agente del que dependen miles de clientes a las 3 de la madrugada.

Esta lección trata sobre la brecha entre «funciona en mi equipo» y «funciona de forma fiable y asequible en producción». Cerramos esa brecha usando **Microsoft Foundry** y **Microsoft Foundry Agent Service**, y lo hacemos creando un agente de atención al cliente real que tiene herramientas, recuperación, memoria, evaluación y supervisión.

## Introducción

En esta lección veremos:

- La diferencia entre un **agente prototipo** y un **agente implementado**, y por qué la transición trata sobre todo de todo lo que *rodea* al modelo.
- **Patrones de implementación** para agentes: alojados en el cliente, alojados en un servicio (Hosted Agents) y orquestados por flujos de trabajo.
- El **ciclo de vida del agente** en Microsoft Foundry: crear, versionar, implementar, evaluar, observar y retirar.
- **Estrategias de escalado**: enrutamiento de modelos, almacenamiento en caché, concurrencia y diseño sin estado.
- **Observabilidad** con OpenTelemetry y el seguimiento de Foundry.
- **Optimización de costes** mediante la selección de modelos, el enrutamiento y las puertas de evaluación.
- **Consideraciones empresariales**: gobernanza, aprobación humana y ejecución segura de servidores MCP en producción.

## Objetivos de aprendizaje

Al completar esta lección, sabrás cómo:

- Elegir el patrón de implementación adecuado para una carga de trabajo de agente determinada.
- Implementar un agente en Microsoft Foundry Agent Service para que tenga versiones, esté gobernado y sea observable.
- Instrumentar un agente para el seguimiento y configurar una canalización de evaluación que se ejecute antes de cada lanzamiento.
- Aplicar enrutamiento de modelos y almacenamiento en caché para mantener la latencia y los costes bajo control a escala.
- Añadir una puerta de aprobación humana para acciones de alto riesgo e integrar un servidor MCP de forma segura para producción.

## Requisitos previos

Esta lección presupone que has completado las lecciones anteriores y que te sientes cómodo con:

- La creación de agentes con [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (lección 14).
- [Uso de herramientas](../04-tool-use/README.md) (lección 4) y [RAG agéntico](../05-agentic-rag/README.md) (lección 5).
- [Memoria de agentes](../13-agent-memory/README.md) (lección 13) y [Protocolos agénticos / MCP](../11-agentic-protocols/README.md) (lección 11).
- [Observabilidad y evaluación](../10-ai-agents-production/README.md) (lección 10): esta lección se basa directamente en ella.

También necesitarás:

- Una **suscripción de Azure** y un **proyecto de Microsoft Foundry** con al menos un modelo de chat implementado.
- La **CLI de Azure** con la sesión iniciada en el directorio del proyecto y el rol **Foundry User** en el proyecto. Sigue las [instrucciones de configuración del curso y las comprobaciones de inicio de sesión](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ y los paquetes del repositorio [`requirements.txt`](../../../requirements.txt).

Una implementación y los datos de políticas en memoria bastan para todo el cuaderno. Para probar dos niveles de enrutamiento, asigna `AZURE_AI_SMALL_MODEL` y `AZURE_AI_LARGE_MODEL` a nombres de implementación reales del mismo proyecto. Para usar Azure AI Search de forma opcional, proporciona tanto `AZURE_SEARCH_SERVICE_ENDPOINT` como una clave de consulta de solo lectura en `AZURE_SEARCH_API_KEY`. El índice existente (`contoso-policies` o `AZURE_SEARCH_INDEX_NAME`) debe contener texto de políticas en el que se puedan realizar búsquedas y devolverlo en un campo `content` recuperable. El cuaderno consulta el índice; no lo crea ni lo rellena.

## Del prototipo a producción: qué cambia realmente

Un agente prototipo y uno de producción comparten el mismo bucle central: razonar, llamar a herramientas y responder. Lo que cambia es todo lo que envuelve ese bucle. El modelo representa quizá el 20 % de un agente de producción; el otro 80 % es el esqueleto operativo.

| Aspecto | Prototipo | Producción |
| --- | --- | --- |
| **Alojamiento** | Se ejecuta en tu cuaderno | Se ejecuta como servicio alojado, con versiones y despliegues graduales |
| **Identidad** | Tu token `az login` | Identidad administrada con RBAC de ámbito limitado |
| **Estado** | En memoria, se pierde al reiniciar | Externalizado (almacén de hilos, servicio de memoria) |
| **Errores** | Ves el seguimiento de pila | Reintentos, alternativas, cola de mensajes fallidos y alertas |
| **Coste** | «Cuesta unos céntimos» | Se registra por solicitud, se enruta, se almacena en caché y se presupuesta |
| **Calidad** | Revisas el resultado a ojo | Se evalúa automáticamente antes de cada lanzamiento |
| **Confianza** | Apruebas cada acción | Política + intervención humana para acciones arriesgadas |

Ten presente esta tabla. Cada sección que sigue corresponde a una de estas filas.

## Patrones de implementación de agentes

Hay tres patrones que usarás, a menudo en combinación.

Antes de elegir un entorno de ejecución de producción, compara los [tipos de agentes de Microsoft de un vistazo en la lección 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Elige un agente de indicaciones de Foundry cuando basten el modelo, las instrucciones y las herramientas, o un agente alojado cuando necesites tu propio marco, estado, middleware u orquestación multiagente. Un agente de indicaciones con el entorno de Microsoft Copilot (versión preliminar) añade tareas administradas de varios pasos con archivos, herramientas y aptitudes, pero Microsoft no recomienda esta versión preliminar para cargas de trabajo de producción. El entorno es una opción de ejecución para un agente de indicaciones, no un tipo de agente independiente.

### 1. Agentes alojados en el cliente

El objeto del agente vive dentro del proceso de *tu* aplicación. Tu código llama directamente al proveedor del modelo; el bucle de razonamiento se ejecuta en tu servicio. Esto es lo que hemos hecho en todas las lecciones anteriores.

- **Úsalo cuando** necesites control total sobre el bucle, middleware personalizado o integrar el agente dentro de un backend existente.
- **Compromiso**: tú te encargas del escalado, el estado y la resiliencia.

### 2. Agentes alojados (Foundry Agent Service)

Empaqueta tu propio código y marco de agente en un contenedor. Tu código se encarga del bucle de razonamiento y la orquestación; Foundry ejecuta el contenedor y proporciona el punto de conexión, la identidad, el escalado y la observabilidad. Esto es distinto de un agente de indicaciones, donde Foundry también se encarga de la orquestación.

- **Úsalo cuando** necesites tu propio marco, estado, middleware u orquestación multiagente con alojamiento administrado por Foundry.
- **Compromiso**: sigues manteniendo la lógica y las dependencias de tu agente, aunque Foundry administre el alojamiento.

### 3. Flujos de trabajo de agentes

Se componen varios agentes (y herramientas) en un grafo con un flujo de control explícito: pasos secuenciales, ramificaciones, nodos de aprobación humana y puntos de control duraderos que pueden pausar y reanudar. Esta es la funcionalidad **Workflows** de Microsoft Agent Framework aplicada a escala de implementación.

- **Úsalo cuando** una sola tarea abarque varios agentes especializados o requiera un paso de aprobación intermedio.
- **Compromiso**: hay más elementos en movimiento; se necesita observabilidad a nivel de orquestación.

```mermaid
flowchart TB
    subgraph P1[Client-Hosted]
        A1[Your App Process] --> M1[Model Provider]
    end
    subgraph P2[Hosted Agent]
        A2[Thin Client] --> F2[Foundry Agent Service]
        F2 --> M2[Your Container: Agent Loop + Model and Tool Calls]
    end
    subgraph P3[Agent Workflow]
        A3[Orchestrator] --> S1[Triage Agent]
        S1 --> S2[Resolver Agent]
        S2 --> H[Human Approval Node]
        H --> S3[Action Agent]
    end
```

## El ciclo de vida del agente en Microsoft Foundry

Implementar un agente no es una operación puntual de `push`. Es un ciclo y se parece mucho al ciclo de lanzamiento de software porque eso es exactamente lo que es.

```mermaid
flowchart LR
    Create[Create / Author] --> Version[Version]
    Version --> Evaluate[Evaluate offline]
    Evaluate -->|passes gate| Deploy[Deploy hosted]
    Evaluate -->|fails gate| Create
    Deploy --> Observe[Observe online]
    Observe --> Improve[Collect failures]
    Improve --> Create
    Deploy --> Retire[Retire old version]
```

La idea clave, retomada de la [lección 10](../10-ai-agents-production/README.md): **la evaluación sin conexión es una puerta, no una ocurrencia tardía.** Una nueva versión del agente no se publica a menos que supere los umbrales de evaluación. Luego, la observabilidad en línea retroalimenta el conjunto de pruebas sin conexión con los fallos del mundo real. Ese es todo el ciclo.

## Estrategias de escalado

Escalar un agente es distinto de escalar una API web sin estado, porque cada solicitud puede activar varias llamadas costosas a modelos y herramientas. Cuatro técnicas se encargan de la mayor parte del trabajo.

**Gestión de solicitudes sin estado.** No guardes estado por usuario en la memoria del proceso. Conserva los hilos de conversación en el almacén de hilos de Foundry o en un servicio de memoria para que cualquier instancia pueda gestionar cualquier solicitud. Esto es lo que permite escalar horizontalmente: añade instancias, sin sesiones persistentes en una instancia.

**Enrutamiento de modelos.** No todas las solicitudes necesitan tu modelo más capaz (y más caro). Enruta las solicitudes sencillas —clasificación de intenciones, respuestas fácticas breves— a un modelo pequeño y rápido, y reserva el modelo grande para el razonamiento auténtico. **Model Router** de Foundry puede hacerlo por ti, o puedes implementar tú mismo un clasificador ligero. En el laboratorio crearás la versión propia.

**Almacenamiento de respuestas en caché.** Muchas consultas de soporte son casi idénticas («¿cómo restablezco mi contraseña?»). Guarda en caché las respuestas a preguntas frecuentes y sírvelas sin llamar al modelo. Incluso una tasa de aciertos modesta reduce de manera significativa el coste y la latencia.

**Concurrencia y control de presión.** Los proveedores de modelos tienen límites de velocidad. Limita la concurrencia, usa reintentos con retroceso exponencial y gestiona los fallos de forma controlada (una respuesta en cola como «nos estamos ocupando» es mejor que un error 500).

```mermaid
flowchart LR
    Q[User query] --> C{Cache hit?}
    C -->|yes| R[Return cached answer]
    C -->|no| Router{Complexity?}
    Router -->|simple| SLM[Small model]
    Router -->|complex| LLM[Large model]
    SLM --> Out[Response]
    LLM --> Out
    Out --> Store[Cache + trace]
```

## Observabilidad en producción

No puedes operar lo que no puedes ver. Como se explicó en la lección 10, Microsoft Agent Framework emite trazas de **OpenTelemetry** de forma nativa: cada llamada al modelo, invocación de herramienta y paso de orquestación se convierte en un tramo. En producción, exportas esos tramos a Microsoft Foundry (o a cualquier backend compatible con OTel) para poder:

- Seguir una queja individual de un cliente de principio a fin a través de cada llamada a modelos y herramientas.
- Observar la latencia p50/p95 y el coste por solicitud a lo largo del tiempo.
- Crear alertas ante aumentos repentinos de la tasa de errores y anomalías de costes antes de que tus usuarios (o tu equipo financiero) se den cuenta.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Atributos como `customer.tier` y `routed.model` son los que convierten un muro de trazas en preguntas que se pueden responder («¿se está enrutando a los clientes empresariales al modelo pequeño con demasiada frecuencia?»).

## Optimización de costes

En los agentes de producción, los costes están dominados por los tokens. Tres palancas, ordenadas por impacto:

1. **Elige el tamaño adecuado del modelo.** Un modelo pequeño que supere tu puerta de evaluación casi siempre es más barato que uno grande que también la supere. Usa la evaluación para *demostrar* que el modelo pequeño es lo bastante bueno, en lugar de optar por el modelo más grande por precaución.
2. **Enruta según la complejidad.** Como se indicó antes, paga precios de modelo grande solo por las solicitudes que necesitan el razonamiento de un modelo grande.
3. **Usa la caché de forma intensiva.** La llamada al modelo más barata es la que nunca haces.

Las puertas de evaluación y el control de costes son la misma disciplina vista desde dos ángulos: la evaluación te indica el *umbral mínimo de calidad*, mientras que el enrutamiento y el almacenamiento en caché mantienen los *costes* lo más cerca posible de ese umbral.

## Consideraciones de implementación empresarial

**Gobernanza.** Los agentes alojados heredan el RBAC, la seguridad del contenido y el registro de auditoría de Foundry. Asigna a cada agente una identidad administrada con los privilegios mínimos que necesita: acceso de solo lectura a la base de conocimientos, acceso de ámbito limitado a la API de gestión de incidencias y nada más.

**Intervención humana.** Algunas acciones tienen consecuencias demasiado importantes como para automatizarlas por completo: emitir un reembolso, eliminar una cuenta, escalar un caso a un equipo jurídico. Microsoft Agent Framework admite herramientas **que requieren aprobación**: el agente propone la acción, la ejecución se pausa, una persona la aprueba o la rechaza y el flujo de trabajo se reanuda. Viste este mecanismo en la [lección 6](../06-building-trustworthy-agents/README.md); aquí lo implementas.

**MCP en producción.** [MCP](../11-agentic-protocols/README.md) permite que tu agente consuma herramientas externas mediante una interfaz estándar. En producción, trata cada servidor MCP como un límite no confiable: fija la versión del servidor, ejecútalo con una identidad de ámbito limitado, valida sus resultados y nunca le expongas secretos. Un servidor MCP es una dependencia, y las dependencias se actualizan con parches, se auditan y se limitan en cuanto a la velocidad de solicitudes.

```mermaid
flowchart TB
    subgraph Dev[Development Architecture]
        D1[Notebook] --> D2[Agent Framework]
        D2 --> D3[Model Provider]
        D2 --> D4[Local tools]
    end
    subgraph Deploy[Deployment Architecture]
        E1[CI pipeline] --> E2[Evaluation gate]
        E2 -->|pass| E3[Foundry Agent Service]
        E3 --> E4[Versioned hosted agent]
    end
    subgraph Run[Runtime Architecture]
        F1[Client app] --> F2[Hosted agent]
        F2 --> F3[Model Router]
        F2 --> F4[Azure AI Search RAG]
        F2 --> F5[Memory service]
        F2 --> F6[MCP tools]
        F2 --> F7[OTel -> Foundry tracing]
        F2 --> F8[Human approval]
    end
```

Esos tres diagramas —desarrollo, implementación y ejecución— muestran el mismo agente en tres etapas de su vida. El laboratorio que sigue te guía para crearlo.

## Laboratorio práctico: un agente de atención al cliente listo para producción

Abre [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) y complétalo de principio a fin. Crearás un **agente de atención al cliente de Contoso** con todas las consideraciones de producción integradas:

1. **Llamadas a herramientas**: consultar el estado de los pedidos y abrir tickets de soporte.
2. **RAG**: responder preguntas sobre políticas a partir de una base de conocimientos (Azure AI Search, con una alternativa en memoria para que el cuaderno se ejecute sin un recurso de Search).
3. **Memoria**: recordar al cliente durante los distintos turnos de la conversación.
4. **Enrutamiento de modelos**: un clasificador de complejidad dirige cada solicitud a un modelo pequeño o grande.
5. **Almacenamiento de respuestas en caché**: las preguntas repetidas se responden desde la caché.
6. **Aprobación humana**: los reembolsos que superan un umbral se pausan para obtener la aprobación de una persona.
7. **Canalización de evaluación**: un pequeño conjunto de pruebas sin conexión evalúa al agente y actúa como puerta de lanzamiento.
8. **Observabilidad**: seguimiento de OpenTelemetry en torno a cada solicitud.

### Recorrido guiado

El cuaderno está organizado para que cada consideración de producción sea una sección independiente y ejecutable. Su núcleo es el gestor de solicitudes que combina enrutamiento y almacenamiento en caché:

```python
async def handle_support_request(query: str, customer_id: str) -> str:
    # 1. Serve from cache when we can.
    cached = response_cache.get(normalize(query))
    if cached:
        return cached

    # 2. Route by complexity to control cost.
    model = "gpt-5-nano" if is_simple(query) else "gpt-5-mini"

    # 3. Run the agent inside a trace span for observability.
    with tracer.start_as_current_span("support_request") as span:
        span.set_attribute("routed.model", model)
        span.set_attribute("customer.id", customer_id)
        response = await support_agent.run(query, model=model)

    # 4. Cache and return.
    response_cache.set(normalize(query), response.text)
    return response.text
```

La puerta de evaluación que protege un lanzamiento tiene este aspecto:

```python
async def evaluation_gate(agent, test_cases, threshold: float = 0.8) -> bool:
    passed = 0
    for case in test_cases:
        result = await agent.run(case["input"])
        if score_response(result.text, case["expected"]) >= 0.8:
            passed += 1
    pass_rate = passed / len(test_cases)
    print(f"Evaluation pass rate: {pass_rate:.0%} (gate: {threshold:.0%})")
    return pass_rate >= threshold  # only deploy if the gate passes
```

Lee cada línea: el cuaderno mantiene los mecanismos básicos deliberadamente sencillos para que nada quede oculto tras una llamada al marco.

## Validación de un agente implementado con pruebas de humo

La puerta de evaluación anterior se ejecuta *sin conexión* con tu objeto de agente. Una vez que el agente está implementado como agente alojado, necesitas una comprobación más, aún más económica: **¿realmente responde el punto de conexión implementado?**

Implementar "correctamente" solo demuestra que el plano de control aceptó la definición; no demuestra que el agente responda. Una dependencia faltante, un enrutamiento de modelos incorrecto o una conexión caducada pueden dejar una implementación en verde que no devuelve nada. Una **prueba de humo** lo detecta en segundos, en cada implementación, sin el costo de una evaluación completa.

Este repositorio incluye una canalización de pruebas de humo lista para usar, basada en la acción de GitHub [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test):

- **Catálogo** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) contiene indicaciones y aserciones para el agente de soporte de Contoso (respuestas sobre políticas fundamentadas, consulta de pedidos, mantener el tema y continuidad de conversaciones con varios turnos). Los catálogos para los agentes de otras lecciones se encuentran junto a este; consulta [`tests/README.md`](../tests/README.md).
- **Flujo de trabajo** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) inicia sesión con Azure OIDC y envía un POST con cada indicación al punto de conexión Responses del agente; el trabajo falla si alguna aserción no se cumple.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Ejecútalo desde la pestaña **Actions** una vez implementado tu agente, proporcionando el punto de conexión de tu proyecto de Foundry y el nombre del agente. La identidad federada llama al punto de conexión sin modificar el agente: asígnale **Foundry Agent Consumer** en el agente o en el proyecto para probar varios agentes. Piensa en las capas como una pirámide: las pruebas de humo (¿se puede acceder al agente y responde?) se ejecutan en cada implementación; la evaluación sin conexión (¿tiene la calidad suficiente para publicarse?) se ejecuta antes de la promoción; y la evaluación en línea (¿cómo se está comportando en el entorno real?) se ejecuta continuamente.

## Comprobación de conocimientos

Comprueba lo que sabes antes de pasar a la tarea.

**1. Aproximadamente, ¿qué proporción de un agente de producción corresponde al "modelo" y qué constituye el resto?**

<details>
<summary>Respuesta</summary>

El modelo es una parte minoritaria del sistema; a menudo se cita una proporción cercana al 20 %. El resto es el esqueleto operativo: alojamiento y control de versiones, identidad y RBAC, estado externalizado, manejo de fallos, seguimiento de costos, evaluación y controles con intervención humana. Pasar a producción consiste sobre todo en construir todo lo que está *alrededor* del ciclo de razonamiento.
</details>

**2. ¿En qué caso elegirías un Hosted Agent en lugar de un agente alojado en el cliente?**

<details>
<summary>Respuesta</summary>

Elige un agente alojado cuando quieras conservar tu propio marco de trabajo y ciclo de razonamiento, mientras Foundry administra el alojamiento del contenedor, el punto de conexión, el escalado, la identidad y la observabilidad. Aun así, mantienes tu código y tus dependencias. Elige un agente alojado en el cliente cuando ese código deba permanecer en el proceso de tu propia aplicación; elige un agente de indicaciones cuando también quieras que Foundry se encargue de la orquestación.
</details>

**3. ¿Por qué un agente escalable debe ser sin estado en la memoria de su propio proceso?**

<details>
<summary>Respuesta</summary>

Para que cualquier instancia pueda atender cualquier solicitud, lo que permite el escalado horizontal sin sesiones persistentes. El estado de las conversaciones de cada usuario se externaliza a un almacén de conversaciones o a un servicio de memoria. Si el estado estuviera en la memoria del proceso, lo perderías al reiniciarlo y no podrías distribuir la carga libremente.
</details>

**4. ¿Qué problema resuelve el enrutamiento de modelos y cómo se relaciona con la evaluación?**

<details>
<summary>Respuesta</summary>

El enrutamiento envía las solicitudes simples a un modelo pequeño, económico y rápido, y reserva el modelo grande para el razonamiento real, controlando así tanto la latencia como el costo. Se relaciona con la evaluación porque esta es lo que *demuestra* que el modelo pequeño es lo suficientemente bueno para una clase de solicitudes; enrutar sin evaluar es adivinar.
</details>

**5. ¿Qué es una "barrera de evaluación" y dónde se sitúa en el ciclo de vida?**

<details>
<summary>Respuesta</summary>

Una barrera de evaluación ejecuta un conjunto de pruebas sin conexión contra una nueva versión del agente y bloquea la implementación a menos que la tasa de aprobación supere un umbral. Se sitúa entre "versionar" e "implementar" en el ciclo de vida, haciendo que la calidad sea un requisito previo para la publicación, en lugar de algo que se comprueba después de publicar.
</details>

**6. ¿Por qué se debe tratar un servidor MCP como un límite no confiable en producción?**

<details>
<summary>Respuesta</summary>

Porque es una dependencia externa a la que llama tu agente. Debes fijar su versión, ejecutarlo con una identidad de alcance limitado, validar sus resultados, limitar su tasa de solicitudes y nunca exponerle secretos; es la misma disciplina que aplicas a cualquier dependencia de terceros. Sus resultados se incorporan al razonamiento de tu agente, por lo que confiar en ellos sin validarlos supone un riesgo para la seguridad.
</details>

**7. ¿Qué cambio suele tener el mayor impacto individual en el costo de un agente en producción y por qué?**

<details>
<summary>Respuesta</summary>

Elegir un modelo del tamaño adecuado: usar el modelo más pequeño que siga superando la barrera de evaluación. El costo está dominado por los tokens, y un modelo más pequeño que cumpla el umbral de calidad casi siempre es más barato que uno más grande. El almacenamiento en caché y el enrutamiento reducen aún más el costo, pero elegir el modelo base adecuado tiene el mayor efecto inicial.
</details>

**8. ¿Qué función cumplen atributos de tramo como `customer.tier` y `routed.model` en la observabilidad?**

<details>
<summary>Respuesta</summary>

Convierten los seguimientos sin procesar en preguntas de negocio que se pueden responder. Sin atributos, tienes una pared de tramos; con ellos, puedes preguntar "¿se está enrutando con demasiada frecuencia a los clientes empresariales al modelo pequeño?" o "¿qué modelo atiende nuestras solicitudes más lentas?" Los atributos te permiten segmentar la telemetría según las dimensiones que importan para tus operaciones.
</details>

## Tarea

Toma el agente de atención al cliente del laboratorio y fortalécelo para un escenario específico: **un agente de soporte de facturación de suscripciones para una empresa de SaaS.**

Tu entrega debe:

1. **Reemplazar las herramientas** por herramientas relevantes para la facturación: `get_subscription_status`, `get_invoice` y `issue_credit` (los créditos superiores a $50 requieren aprobación humana).
2. **Añadir tres documentos de RAG** que cubran la política de reembolsos, el ciclo de facturación y la política de cancelación de la empresa.
3. **Ampliar el conjunto de evaluación** a por lo menos ocho casos, incluidos al menos dos que *deberían* activar la ruta de aprobación humana, y confirmar que la barrera de evaluación aprueba o falla correctamente.
4. **Añadir un informe de costos**: después de ejecutar diez consultas variadas a través del agente, mostrar cuántas se enviaron al modelo pequeño, cuántas al modelo grande y cuántas se atendieron desde la caché.

Escribe un párrafo breve (en una celda Markdown) que explique qué regla de enrutamiento de modelos elegiste y cómo la validarías con tráfico real. No hay una única respuesta correcta: se evaluará si los aspectos relacionados con la producción están conectados de forma coherente.

## Resumen

En esta lección, llevaste un agente del prototipo a producción con Microsoft Foundry:

- El salto a producción se centra sobre todo en el **esqueleto operativo** que rodea al modelo: alojamiento, identidad, estado, manejo de fallos, costos, calidad y confianza.
- Aprendiste los tres **patrones de implementación** —alojados en el cliente, Hosted Agents y Agent Workflows— y cuándo conviene cada uno.
- Recorriste el **ciclo de vida del agente**, en el que la **evaluación sin conexión funciona como barrera de publicación** y la observabilidad en línea retroalimenta el conjunto de pruebas con los fallos.
- Aplicaste **estrategias de escalado** —diseño sin estado, enrutamiento de modelos, almacenamiento en caché y concurrencia acotada— y las vinculaste con la **optimización de costos**.
- Incorporaste **controles empresariales**: RBAC, aprobación con intervención humana e integración de MCP segura para producción.
- Creaste un **agente de atención al cliente listo para producción** que integra todos estos aspectos en código ejecutable.

La siguiente lección recorre el camino opuesto: en lugar de escalar agentes hacia la nube, los llevarás a una sola máquina de desarrollo y los ejecutarás completamente de forma local.

## Recursos adicionales

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Documentación de Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Descripción general del servicio Microsoft Foundry Agent</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Enrutador de modelos en Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">Acción de GitHub AI Smoke Test</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Protocolo de contexto de modelo (MCP)</a>

## Lección anterior

[Creación de agentes de uso del ordenador (CUA)](../15-browser-use/README.md)

## Lección siguiente

[Creación de agentes de IA locales](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->