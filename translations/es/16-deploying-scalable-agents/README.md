# Implementación de agentes escalables con Microsoft Foundry

![Implementación de agentes escalables](../../../translated_images/es/lesson-16-thumbnail.d78cace536bc5d50.webp)

Hasta este punto del curso, has creado agentes que se ejecutan en tu portátil, dentro de un cuaderno, impulsados por `az login` y un puñado de variables de entorno. Esa es exactamente la forma correcta de aprender. No es la forma correcta de ejecutar un agente del que dependen miles de clientes a las 3 de la madrugada.

Esta lección trata sobre la brecha entre «funciona en mi máquina» y «funciona de forma fiable y asequible en producción». Cerramos esa brecha con **Microsoft Foundry** y el **Microsoft Foundry Agent Service**, y lo hacemos creando un agente real de atención al cliente que dispone de herramientas, recuperación, memoria, evaluación y supervisión.

## Introducción

Esta lección abarcará:

- La diferencia entre un **agente prototipo** y un **agente implementado**, y por qué la transición tiene que ver principalmente con todo lo que está *alrededor* del modelo.
- **Patrones de implementación** para agentes: alojados en el cliente, alojados en un servicio (Agentes alojados), y orquestados mediante flujos de trabajo.
- El **ciclo de vida del agente** en Microsoft Foundry: crear, versionar, implementar, evaluar, observar y retirar.
- **Estrategias de escalado**: enrutamiento de modelos, almacenamiento en caché, concurrencia y diseño sin estado.
- **Observabilidad** con OpenTelemetry y el seguimiento de Foundry.
- **Optimización de costos** mediante la selección de modelos, el enrutamiento y los controles de evaluación.
- **Consideraciones empresariales**: gobernanza, aprobación humana y ejecución segura de servidores MCP en producción.

## Objetivos de aprendizaje

Al completar esta lección, sabrás cómo:

- Elegir el patrón de implementación adecuado para una carga de trabajo de agente determinada.
- Implementar un agente en Microsoft Foundry Agent Service para que esté versionado, gobernado y sea observable.
- Instrumentar un agente para el seguimiento y configurar una canalización de evaluación que se ejecute antes de cada lanzamiento.
- Aplicar el enrutamiento de modelos y el almacenamiento en caché para controlar la latencia y los costos a escala.
- Añadir un control de aprobación humana para acciones de alto riesgo e integrar un servidor MCP de forma segura en producción.

## Requisitos previos

Esta lección presupone que has completado las lecciones anteriores y que tienes soltura con:

- La creación de agentes con [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lección 14).
- [Uso de herramientas](../04-tool-use/README.md) (Lección 4) y [RAG agéntico](../05-agentic-rag/README.md) (Lección 5).
- [Memoria de agentes](../13-agent-memory/README.md) (Lección 13) y [Protocolos agénticos / MCP](../11-agentic-protocols/README.md) (Lección 11).
- [Observabilidad y evaluación](../10-ai-agents-production/README.md) (Lección 10) — esta lección se basa directamente en ella.

También necesitarás:

- Una **suscripción de Azure** y un **proyecto de Microsoft Foundry** con al menos un modelo de chat implementado.
- La **CLI de Azure** con la sesión iniciada en el directorio del proyecto y el rol **Foundry User** en el proyecto. Sigue [las instrucciones de configuración del curso y las comprobaciones de inicio de sesión](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ y los paquetes del repositorio [`requirements.txt`](../../../requirements.txt).

Una implementación y los datos de políticas en memoria bastan para todo el cuaderno. Para probar dos niveles de enrutamiento, establece `AZURE_AI_SMALL_MODEL` y `AZURE_AI_LARGE_MODEL` con nombres de implementaciones reales del mismo proyecto; por ejemplo, `gpt-6-luna` para el nivel pequeño y `gpt-5-mini` para el nivel grande. Consulta [el calendario de retirada de modelos de Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) antes de elegir. Si quieres usar Azure AI Search de forma opcional, proporciona ambos `AZURE_SEARCH_SERVICE_ENDPOINT` y una clave de consulta de solo lectura en `AZURE_SEARCH_API_KEY`. El índice existente (`contoso-policies`, o `AZURE_SEARCH_INDEX_NAME`) debe contener texto de políticas que permita realizar búsquedas y devolverlo en un `content` campo recuperable. El cuaderno consulta el índice; no lo crea ni lo rellena.

## Del prototipo a producción: qué cambia realmente

Un agente prototipo y uno de producción comparten el mismo ciclo principal: razonar, llamar a herramientas y responder. Lo que cambia es todo lo que rodea ese ciclo. El modelo representa quizá el 20 % de un agente de producción; el otro 80 % es la estructura operativa.

| Aspecto | Prototipo | Producción |
| --- | --- | --- |
| **Alojamiento** | Se ejecuta en tu cuaderno | Se ejecuta como servicio alojado, con versiones y despliegues graduales |
| **Identidad** | Tu `az login` token | Identidad administrada con RBAC de ámbito restringido |
| **Estado** | En memoria; se pierde al reiniciar | Externalizado (almacén de hilos, servicio de memoria) |
| **Fallo** | Ves el rastreo de pila | Reintentos, alternativas, cola de mensajes fallidos y alertas |
| **Costo** | «Cuesta unos centavos» | Se registra por solicitud, se enruta, se almacena en caché y se presupuesta |
| **Calidad** | Revisas el resultado a simple vista | Se evalúa automáticamente antes de cada lanzamiento |
| **Confianza** | Apruebas cada acción | Políticas y supervisión humana para acciones arriesgadas |

Ten presente esta tabla. Cada sección siguiente corresponde a una de estas filas.

## Patrones de implementación de agentes

Hay tres patrones que usarás, a menudo en combinación.

Antes de elegir un entorno de ejecución de producción, compara [los tipos de agentes de Microsoft de un vistazo en la lección 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Elige un agente de solicitud de Foundry cuando basten el modelo, las instrucciones y las herramientas, o un agente alojado cuando necesites tu propio marco de trabajo, estado, middleware u orquestación multiagente. Un agente de solicitud con el arnés de Microsoft Copilot (versión preliminar) añade la gestión de archivos, herramientas y habilidades de varios pasos, pero Microsoft no recomienda esta versión preliminar para cargas de trabajo de producción. El arnés es una opción de entorno de ejecución para un agente de solicitud, no un tipo de agente independiente.

### 1. Agentes alojados en el cliente

El objeto del agente reside dentro del proceso de *tu* aplicación. Tu código llama directamente al proveedor del modelo; el ciclo de razonamiento se ejecuta en tu servicio. Esto es lo que han hecho todas las lecciones anteriores.

- **Úsalo cuando** necesites tener control total del ciclo, usar middleware personalizado o insertar el agente en un backend existente.
- **Contrapartida**: tú te encargas del escalado, el estado y la resiliencia.

### 2. Agentes alojados (Foundry Agent Service)

Empaqueta el código y el marco de trabajo de tu agente en un contenedor. Tu código se encarga del ciclo de razonamiento y la orquestación; Foundry ejecuta el contenedor y proporciona el punto de conexión, la identidad, el escalado y la observabilidad. Esto es distinto de un agente de solicitud, donde Foundry también se encarga de la orquestación.

- **Úsalo cuando** necesites tu propio marco de trabajo, estado, middleware u orquestación multiagente con alojamiento administrado por Foundry.
- **Contrapartida**: sigues manteniendo la lógica y las dependencias de tu agente, aunque Foundry administre el alojamiento.

### 3. Flujos de trabajo de agentes

Varios agentes (y herramientas) se combinan en un grafo con un flujo de control explícito: pasos secuenciales, bifurcaciones, nodos de aprobación humana y puntos de control duraderos que pueden pausarse y reanudarse. Esta es la capacidad de **Workflows** de Microsoft Agent Framework aplicada a escala de implementación.

- **Úsalo cuando** una sola tarea abarque varios agentes especializados o requiera un paso de aprobación intermedio.
- **Contrapartida**: más componentes; requiere observabilidad a nivel de orquestación.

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

Implementar un agente no es algo que se haga una sola vez `push`. Es un ciclo, y se parece mucho a un ciclo de lanzamiento de software porque eso es exactamente lo que es.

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

La idea clave, retomada de la [Lección 10](../10-ai-agents-production/README.md): **la evaluación sin conexión es un control, no algo que se deja para después.** Una nueva versión del agente no se publica a menos que supere los umbrales de evaluación. Luego, la observabilidad en línea permite incorporar los fallos del mundo real al conjunto de pruebas sin conexión. Ese es el ciclo completo.

## Estrategias de escalado

Escalar un agente es distinto de escalar una API web sin estado, porque cada solicitud puede activar varias llamadas costosas a modelos y herramientas. Cuatro técnicas permiten soportar la mayor parte de la carga.

**Gestión de solicitudes sin estado.** No guardes en la memoria del proceso ningún estado por usuario. Conserva los hilos de conversación en el almacén de hilos de Foundry o en un servicio de memoria para que cualquier instancia pueda gestionar cualquier solicitud. Así puedes escalar horizontalmente: añadir instancias sin sesiones persistentes.

**Enrutamiento de modelos.** No todas las solicitudes necesitan el modelo más capaz (y más costoso) que tengas. Dirige las solicitudes sencillas —clasificación de intenciones y respuestas fácticas breves— a un modelo pequeño y rápido, y reserva el modelo grande para razonamientos que realmente lo requieran. El **Model Router** de Foundry puede hacerlo por ti, o puedes implementar tu propio clasificador ligero. En el laboratorio crearás la versión de desarrollo propio.

**Almacenamiento en caché de respuestas.** Muchas consultas de soporte son casi duplicadas: («¿Cómo restablezco mi contraseña?»). Guarda en caché las respuestas a las preguntas frecuentes y sírvelas sin consultar el modelo. Incluso una tasa de aciertos moderada en la caché reduce considerablemente los costos y la latencia.

**Concurrencia y control de presión.** Los proveedores de modelos tienen límites de frecuencia. Limita la concurrencia, usa reintentos con retroceso exponencial y falla de forma controlada: (una respuesta en cola del tipo «nos estamos ocupando» es mejor que un error 500).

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

No puedes operar lo que no puedes ver. Como se explicó en la lección 10, Microsoft Agent Framework emite **OpenTelemetry** de forma nativa: cada llamada al modelo, invocación de herramienta y paso de orquestación se convierte en un intervalo. En producción, exportas esos intervalos a Microsoft Foundry (o a cualquier backend compatible con OTel) para poder:

- Seguir de principio a fin una queja de un cliente a través de cada llamada a modelos y herramientas.
- Supervisar la latencia p50/p95 y el costo por solicitud a lo largo del tiempo.
- Generar alertas ante aumentos repentinos de la tasa de errores y anomalías de costos antes de que tus usuarios (o el equipo de finanzas) se den cuenta.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-6-luna")
    # agent execution is traced automatically inside this span
```

Atributos como `customer.tier` y `routed.model` son los que convierten un muro de trazas en preguntas que se pueden responder («¿Se está dirigiendo con demasiada frecuencia a los clientes empresariales al modelo pequeño?»).

## Optimización de costos

En los agentes de producción, los costos están dominados por los tokens. Hay tres palancas, ordenadas por impacto:

1. **Ajustar el tamaño del modelo.** Un modelo pequeño que supera tu control de evaluación casi siempre cuesta menos que uno grande que también lo supera. Usa la evaluación para *demostrar* que el modelo pequeño es suficientemente bueno, en lugar de recurrir por precaución al modelo más grande.
2. **Enrutar según la complejidad.** Como se indicó anteriormente: paga precios de modelo grande solo por las solicitudes que necesiten razonamiento de un modelo grande.
3. **Usar mucho la caché.** La llamada al modelo más barata es la que nunca haces.

Los controles de evaluación y el control de costos son la misma disciplina vista desde dos ángulos: la evaluación te indica el *umbral mínimo de calidad*, mientras que el enrutamiento y el almacenamiento en caché mantienen tus *costos* lo más cerca posible de ese umbral.

## Consideraciones para la implementación empresarial

**Gobernanza.** Los agentes alojados heredan el RBAC, la seguridad del contenido y el registro de auditoría de Foundry. Asigna a cada agente una identidad administrada con los mínimos privilegios necesarios: acceso de solo lectura a la base de conocimientos, acceso de ámbito restringido a la API de gestión de incidencias y nada más.

**Supervisión humana.** Algunas acciones tienen consecuencias demasiado importantes como para automatizarlas por completo: emitir un reembolso, eliminar una cuenta o escalar un caso a un equipo jurídico. Microsoft Agent Framework admite herramientas que **requieren aprobación** : el agente propone la acción, la ejecución se pausa, una persona la aprueba o rechaza y el flujo de trabajo se reanuda. Ya viste este mecanismo en la [Lección 6](../06-building-trustworthy-agents/README.md); aquí lo implementarás.

**MCP en producción.** [MCP](../11-agentic-protocols/README.md) permite que tu agente utilice herramientas externas mediante una interfaz estándar. En producción, trata cada servidor MCP como un límite que no es de confianza: fija la versión del servidor, ejecútalo con una identidad de ámbito restringido, valida sus resultados y nunca le expongas secretos. Un servidor MCP es una dependencia, y las dependencias se actualizan con parches, se auditan y se limitan por frecuencia.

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

Esos tres diagramas —desarrollo, implementación y tiempo de ejecución— representan el mismo agente en tres etapas de su vida. El laboratorio que sigue te guía en su creación.

## Laboratorio práctico: un agente de atención al cliente listo para producción

Abre [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) y complétalo de principio a fin. Construirás un **agente de atención al cliente de Contoso** con todos los aspectos de producción integrados:

1. **Llamadas a herramientas** — consulta el estado de los pedidos y abre tickets de soporte.
2. **RAG** — responde preguntas sobre políticas a partir de una base de conocimientos (Azure AI Search, con una alternativa en memoria para que el cuaderno se ejecute sin un recurso de Search).
3. **Memoria** — recuerda al cliente a lo largo de los turnos de la conversación.
4. **Enrutamiento de modelos** — un clasificador de complejidad dirige cada solicitud a un modelo pequeño o grande.
5. **Almacenamiento en caché de respuestas** — las preguntas repetidas se responden desde la caché.
6. **Aprobación humana** — cada reembolso se pausa para tomar una decisión, y los reembolsos que superan un umbral se envían a una persona para su aprobación.
7. **Canalización de evaluación** — un pequeño conjunto de pruebas sin conexión evalúa al agente y actúa como control de lanzamiento.
8. **Observabilidad** — seguimiento de OpenTelemetry en torno a cada solicitud.

### Recorrido guiado

El cuaderno está organizado de modo que cada aspecto de producción sea una sección autónoma y ejecutable. El núcleo es el controlador de solicitudes que combina enrutamiento y almacenamiento en caché:

```python
async def handle_support_request(query: str, customer_id: str) -> str:
    # 1. Serve from cache when we can.
    cached = response_cache.get(normalize(query))
    if cached:
        return cached

    # 2. Route by complexity to control cost.
    model = "gpt-6-luna" if is_simple(query) else "gpt-5-mini"

    # 3. Run the agent inside a trace span for observability.
    with tracer.start_as_current_span("support_request") as span:
        span.set_attribute("routed.model", model)
        span.set_attribute("customer.id", customer_id)
        response = await support_agent.run(query, model=model)

    # 4. Cache and return.
    response_cache.set(normalize(query), response.text)
    return response.text
```

El control de evaluación que protege un lanzamiento tiene este aspecto:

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

Lee cada línea: el cuaderno mantiene los mecanismos básicos deliberadamente pequeños para que nada quede oculto tras una llamada al marco de trabajo.

## Validar un agente desplegado con pruebas de humo

La puerta de evaluación anterior se ejecuta *sin conexión* con tu objeto de agente. Una vez que el agente se despliega como Hosted Agent, necesitas una comprobación más, aún más económica: **¿el endpoint desplegado realmente responde?**

Desplegar «correctamente» solo demuestra que el plano de control aceptó la definición; no demuestra que el agente responda. Una dependencia ausente, un enrutamiento incorrecto del modelo o una conexión caducada pueden dejar un despliegue en verde que no devuelve nada. Una **prueba de humo** lo detecta en segundos, en cada despliegue, sin el coste de una evaluación completa.

Este repositorio incluye una canalización de pruebas de humo lista para usar, basada en la [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **El catálogo** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) contiene indicaciones y aserciones para el agente de soporte de Contoso (respuestas fundamentadas en políticas, consulta de pedidos, mantenimiento del tema y continuidad en conversaciones de varios turnos). Los catálogos de los agentes de otras lecciones están junto a este; consulta [`tests/README.md`](../tests/README.md).
- **Flujo de trabajo** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) inicia sesión con Azure OIDC y envía cada indicación mediante POST al endpoint Responses del agente; el trabajo falla si alguna aserción no se cumple.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Ejecuta la acción desde la pestaña **Actions** cuando tu agente esté desplegado, proporcionando el endpoint del proyecto de Foundry y el nombre del agente. La identidad federada llama al endpoint sin modificar el agente: asígnale **Foundry Agent Consumer** al agente o al proyecto para probar varios agentes. Piensa en las capas como una pirámide: las pruebas de humo comprueban si es (accesible y responde;) la evaluación sin conexión comprueba si es (lo bastante bueno para publicarlo;) se ejecuta antes de la promoción, y la evaluación en línea comprueba (cómo funciona en condiciones reales;) se ejecuta continuamente.

## Comprobación de conocimientos

Comprueba lo que has aprendido antes de pasar a la tarea.

**1. Aproximadamente, ¿qué proporción de un agente de producción corresponde al «modelo» y qué constituye el resto?**

<details>
<summary>Respuesta</summary>

El modelo es una parte minoritaria del sistema; a menudo se estima que representa alrededor del 20 %. El resto es la estructura operativa: alojamiento y control de versiones, identidad y RBAC, estado externalizado, gestión de errores, seguimiento de costes, evaluación y controles con intervención humana. Llevar un agente a producción consiste principalmente en construir todo lo que está *en torno a* al ciclo de razonamiento.
</details>

**2. ¿Cuándo elegirías un Hosted Agent en lugar de un agente alojado en el cliente?**

<details>
<summary>Respuesta</summary>

Elige un agente alojado cuando quieras conservar tu propio framework y ciclo de razonamiento, mientras Foundry se encarga del alojamiento del contenedor, el endpoint, el escalado, la identidad y la observabilidad. Tú sigues manteniendo el código y las dependencias. Elige un agente alojado en el cliente cuando ese código deba permanecer en el proceso de tu propia aplicación; elige un agente de indicaciones cuando también quieras que Foundry se encargue de la orquestación.
</details>

**3. ¿Por qué un agente escalable debe ser sin estado en la memoria de su propio proceso?**

<details>
<summary>Respuesta</summary>

Así cualquier instancia puede gestionar cualquier solicitud, lo que permite el escalado horizontal sin sesiones persistentes. El estado de conversación de cada usuario se externaliza a un almacén de hilos o a un servicio de memoria. Si el estado residiera en la memoria del proceso, se perdería al reiniciarlo y no podrías distribuir la carga libremente.
</details>

**4. ¿Qué problema resuelve el enrutamiento de modelos y qué relación tiene con la evaluación?**

<details>
<summary>Respuesta</summary>

El enrutamiento envía las solicitudes sencillas a un modelo pequeño, económico y rápido, y reserva el modelo grande para el razonamiento real, controlando tanto la latencia como el coste. Se relaciona con la evaluación porque la evaluación es lo que *demuestra* que el modelo pequeño es suficientemente bueno para una clase de solicitudes; enrutar sin evaluar es hacer conjeturas.
</details>

**5. ¿Qué es una «puerta de evaluación» y dónde se sitúa en el ciclo de vida?**

<details>
<summary>Respuesta</summary>

Una puerta de evaluación ejecuta un conjunto de pruebas sin conexión contra una nueva versión del agente y bloquea el despliegue a menos que la tasa de aprobados supere un umbral. Se sitúa entre «versionar» y «desplegar» en el ciclo de vida, haciendo que la calidad sea un requisito previo a la publicación, en lugar de algo que se comprueba después.
</details>

**6. ¿Por qué se debe tratar un servidor MCP como un límite no confiable en producción?**

<details>
<summary>Respuesta</summary>

Porque es una dependencia externa a la que llama tu agente. Debes fijar su versión, ejecutarlo con una identidad de alcance limitado, validar sus resultados, limitar su tasa de solicitudes y nunca exponerle secretos; aplica la misma disciplina que a cualquier dependencia de terceros. Sus resultados alimentan el razonamiento de tu agente, por lo que confiar en ellos sin validarlos supone un riesgo de seguridad.
</details>

**7. ¿Qué único cambio suele tener el mayor impacto en el coste de un agente en producción y por qué?**

<details>
<summary>Respuesta</summary>

Ajustar el tamaño del modelo: usar el modelo más pequeño que siga superando la puerta de evaluación. El coste está dominado por los tokens, y un modelo más pequeño que cumpla el nivel de calidad casi siempre es más barato que uno más grande. El almacenamiento en caché y el enrutamiento reducen aún más el coste, pero elegir el modelo base adecuado tiene el mayor impacto inicial.
</details>

**8. ¿Qué función cumplen los atributos de span como `customer.tier` y `routed.model` en la observabilidad?**

<details>
<summary>Respuesta</summary>

Transforman las trazas sin procesar en preguntas de negocio que se pueden responder. Sin atributos, solo tienes una pared de spans; con ellos puedes preguntar «¿se está dirigiendo con demasiada frecuencia a los clientes empresariales al modelo pequeño?» o «¿qué modelo gestiona nuestras solicitudes más lentas?». Los atributos permiten segmentar la telemetría según las dimensiones importantes para tus operaciones.
</details>

## Tarea

Toma el agente de soporte al cliente del laboratorio y fortalécelo para un escenario concreto: **un agente de soporte de facturación de suscripciones para una empresa SaaS.**

Tu entrega debe:

1. **Sustituir las herramientas** por otras relacionadas con la facturación: `get_subscription_status`, `get_invoice`, y `issue_credit` (los créditos superiores a $50 requieren aprobación humana).
2. **Añadir tres documentos RAG** que describan la política de reembolsos, el ciclo de facturación y la política de cancelación de la empresa.
3. **Ampliar el conjunto de evaluación** a un mínimo de ocho casos, incluidos al menos dos que *deban* activar la ruta de aprobación humana, y confirmar que la puerta de evaluación los aprueba o rechaza correctamente.
4. **Añadir un informe de costes**: después de ejecutar diez consultas variadas en el agente, indicar cuántas se dirigieron al modelo pequeño, cuántas al modelo grande y cuántas se atendieron desde la caché.

Escribir un párrafo breve (en una celda Markdown) que explique qué regla de enrutamiento de modelos elegiste y cómo la validarías con tráfico real. No hay una única respuesta correcta: se evaluará si los aspectos de producción están conectados de forma coherente.

## Resumen

En esta lección, llevaste un agente del prototipo a producción con Microsoft Foundry:

- El salto a producción consiste principalmente en la **estructura operativa** en torno al modelo: alojamiento, identidad, estado, gestión de errores, costes, calidad y confianza.
- Aprendiste los tres **patrones de despliegue** —alojado en el cliente, Hosted Agents y Agent Workflows— y cuándo conviene cada uno.
- Recorriste el **ciclo de vida del agente,**, en el que la evaluación sin conexión **actúa como puerta de lanzamiento** y la observabilidad en línea permite incorporar los errores al conjunto de pruebas.
- Aplicaste **estrategias de escalado** —diseño sin estado, enrutamiento de modelos, almacenamiento en caché y concurrencia acotada— y las relacionaste con la **optimización de costes.**.
- Incorporaste **controles empresariales:**: RBAC, aprobación con intervención humana e integración segura de MCP para producción.
- Creaste un **agente de soporte al cliente listo para producción** que reúne todos estos aspectos en código ejecutable.

La próxima lección recorre el camino opuesto: en lugar de escalar los agentes a la nube, los llevarás *de vuelta* a una sola máquina de desarrollo y los ejecutarás íntegramente en local.

## Recursos adicionales

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Documentación de Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Descripción general de Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router en Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## ¿Todo listo para publicar?

Has conocido la estructura operativa que rodea a un agente de producción: patrones de despliegue, puertas de evaluación, observabilidad, controles de costes y salvaguardas empresariales. Las lecciones 17 y 18 continúan el curso con agentes locales y seguridad de agentes. Si buscas un recorrido de producción independiente y completo que reúna estas prácticas en un solo agente, consulta:

**[Crear agentes de IA desde cero hasta producción](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** está diseñado para seguirse en orden, con un único ejemplo: un **agente de incorporación de desarrolladores.**. Acompaña a ese agente durante todo el ciclo de vida:

- **Diseño**, y luego **creación** con Microsoft Agent Framework.
- **Evaluación** en Microsoft Foundry, aplicando la misma idea de puerta de lanzamiento que usaste en esta lección.
- **Despliegue** como agente alojado y preparación para producción: gobernanza, memoria, un conjunto de herramientas mediante MCP y A2A.

El curso relaciona los aspectos de producción tratados aquí a través del ciclo de vida completo de un agente.

## Lección anterior

[Crear agentes de uso del ordenador (CUA)](../15-browser-use/README.md)

## Lección siguiente

[Crear agentes de IA locales](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->