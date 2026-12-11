# Implementación de agentes escalables con Microsoft Foundry

![Implementación de agentes escalables](../../../translated_images/es/lesson-16-thumbnail.d78cace536bc5d50.webp)

Hasta este punto del curso, has creado agentes que se ejecutan en tu portátil, dentro de un cuaderno, y que usan `az login` y un puñado de variables de entorno. Esa es exactamente la forma adecuada de aprender. No es la forma adecuada de ejecutar un agente del que dependen miles de clientes a las 3 de la madrugada.

Esta lección trata sobre la brecha entre «funciona en mi equipo» y «funciona de forma fiable y asequible en producción». Cerraremos esa brecha usando **Microsoft Foundry** y el **Servicio de agentes de Microsoft Foundry**, y lo haremos creando un agente real de atención al cliente que cuenta con herramientas, recuperación, memoria, evaluación y supervisión.

## Introducción

En esta lección veremos:

- La diferencia entre un **agente de prototipo** y un **agente implementado**, y por qué la transición tiene que ver sobre todo con todo lo que está *alrededor de* el modelo.
- **Patrones de implementación** para agentes: alojados en el cliente, alojados en un servicio (Agentes alojados), y orquestados mediante flujos de trabajo.
- El **ciclo de vida del agente** en Microsoft Foundry: crear, versionar, implementar, evaluar, observar y retirar.
- **Estrategias de escalado**: enrutamiento de modelos, almacenamiento en caché, concurrencia y diseño sin estado.
- **Observabilidad** con OpenTelemetry y el seguimiento de Foundry.
- **Optimización de costos** mediante la selección y el enrutamiento de modelos, y las etapas de evaluación.
- **Consideraciones empresariales**: gobernanza, aprobación humana y ejecución segura de servidores MCP en producción.

## Objetivos de aprendizaje

Al completar esta lección, sabrás cómo:

- Elegir el patrón de implementación adecuado para una carga de trabajo de agente determinada.
- Implementar un agente en el Servicio de agentes de Microsoft Foundry para que tenga control de versiones, gobernanza y observabilidad.
- Instrumentar un agente para el seguimiento y configurar una canalización de evaluación que se ejecute antes de cada lanzamiento.
- Aplicar el enrutamiento y el almacenamiento en caché de modelos para controlar la latencia y los costos a gran escala.
- Añadir una etapa de aprobación humana para acciones de alto riesgo e integrar un servidor MCP de forma segura para producción.

## Requisitos previos

Esta lección presupone que has completado las lecciones anteriores y que te sientes cómodo con lo siguiente:

- Crear agentes con [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lección 14).
- [Uso de herramientas](../04-tool-use/README.md) (Lección 4) y [RAG agéntico](../05-agentic-rag/README.md) (Lección 5).
- [Memoria del agente](../13-agent-memory/README.md) (Lección 13) y [Protocolos agénticos / MCP](../11-agentic-protocols/README.md) (Lección 11).
- [Observabilidad y evaluación](../10-ai-agents-production/README.md) (Lección 10) : esta lección se basa directamente en esos conocimientos.

También necesitarás:

- Una **suscripción de Azure** y un **proyecto de Microsoft Foundry** con al menos un modelo de chat implementado.
- La **CLI de Azure** con la sesión iniciada en el directorio del proyecto y el rol **Usuario de Foundry** en el proyecto. Sigue las [instrucciones de configuración del curso y las comprobaciones de inicio de sesión](../00-course-setup/README.md#verify-your-setup).
- Python 3.12 o posterior y los paquetes del repositorio [`requirements.txt`](../../../requirements.txt).

Una implementación y los datos de directivas en memoria bastan para todo el cuaderno. Para probar dos niveles de enrutamiento, configura `AZURE_AI_SMALL_MODEL` y `AZURE_AI_LARGE_MODEL` con los nombres reales de las implementaciones del mismo proyecto. Para usar Azure AI Search de forma opcional, proporciona ambos `AZURE_SEARCH_SERVICE_ENDPOINT` y una clave de consulta de solo lectura en `AZURE_SEARCH_API_KEY`El índice existente (`contoso-policies`o `AZURE_SEARCH_INDEX_NAME`) debe contener texto de directivas en el que se puedan hacer búsquedas y devolverlo en un campo `content` recuperable. El cuaderno consulta el índice; no lo crea ni lo rellena.

## Del prototipo a producción: qué cambia realmente

Un agente de prototipo y uno de producción comparten el mismo ciclo básico: razonar, llamar a herramientas y responder. Lo que cambia es todo lo que rodea ese ciclo. El modelo quizá represente el 20 % de un agente de producción; el otro 80 % es la estructura operativa.

| Aspecto | Prototipo | Producción |
| --- | --- | --- |
| **Alojamiento** | Se ejecuta en tu cuaderno | Se ejecuta como un servicio alojado, con versiones y despliegues graduales |
| **Identidad** | Tu `az login` token | Identidad administrada con RBAC de alcance limitado |
| **Estado** | En memoria; se pierde al reiniciar | Externalizado (almacén de hilos, servicio de memoria) |
| **Errores** | Ves el seguimiento de la pila | Reintentos, alternativas, cola de mensajes no entregados y alertas |
| **Costo** | «Cuesta unos centavos» | Se registra por solicitud, se enruta, se almacena en caché y se controla con un presupuesto |
| **Calidad** | Revisas el resultado a ojo | Se evalúa automáticamente antes de cada lanzamiento |
| **Confianza** | Apruebas cada acción | Directiva y supervisión humana para las acciones de riesgo |

Ten presente esta tabla. Cada sección de abajo corresponde a una de estas filas.

## Patrones de implementación de agentes

Usarás tres patrones, a menudo combinados.

Antes de elegir un entorno de ejecución de producción, compara [los tipos de agentes de Microsoft de un vistazo en la lección 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Elige un agente de indicaciones de Foundry cuando basten el modelo, las instrucciones y las herramientas; elige un agente alojado cuando necesites tu propio marco de trabajo, estado, middleware u orquestación multiagente. Un agente de indicaciones con el entorno de ejecución de Microsoft Copilot (en versión preliminar) añade capacidades administradas para trabajar con archivos, herramientas y habilidades en varios pasos, pero Microsoft no recomienda esta versión preliminar para cargas de trabajo de producción. El entorno de ejecución es una opción para un agente de indicaciones, no un tipo de agente independiente.

### 1. Agentes alojados en el cliente

El objeto del agente reside dentro del proceso de *tu* aplicación. Tu código llama directamente al proveedor del modelo; el ciclo de razonamiento se ejecuta en tu servicio. Así se han implementado todas las lecciones anteriores.

- **Úsalo cuando** necesites controlar por completo el ciclo, usar middleware personalizado o integrar el agente dentro de un backend existente.
- **Desventaja**: tú te encargas del escalado, el estado y la resiliencia.

### 2. Agentes alojados (Servicio de agentes de Foundry)

Empaqueta tu propio código de agente y marco de trabajo en un contenedor. Tu código controla el ciclo de razonamiento y la orquestación; Foundry ejecuta el contenedor y proporciona el punto de conexión, la identidad, el escalado y la observabilidad. Esto es distinto de un agente de indicaciones, en el que Foundry también controla la orquestación.

- **Úsalo cuando** necesites tu propio marco de trabajo, estado, middleware u orquestación multiagente con alojamiento administrado por Foundry.
- **Desventaja**: sigues manteniendo la lógica y las dependencias de tu agente, aunque Foundry administre el alojamiento.

### 3. Flujos de trabajo de agentes

Varios agentes (y herramientas) se componen en un grafo con un flujo de control explícito: pasos secuenciales, ramificaciones, nodos de aprobación humana y puntos de control persistentes que pueden pausarse y reanudarse. Esta es la capacidad de **Flujos de trabajo** de Microsoft Agent Framework aplicada a escala de implementación.

- **Úsalo cuando** una sola tarea abarque varios agentes especializados o requiera un paso de aprobación intermedio.
- **Desventaja**: más elementos móviles; requiere observabilidad a nivel de orquestación.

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

La idea clave, retomada de [la lección 10](../10-ai-agents-production/README.md): **es que la evaluación sin conexión es una etapa de control, no algo que se añade a posteriori.** Una nueva versión del agente no se publica si no supera los umbrales de evaluación. Después, la observabilidad en línea retroalimenta los errores del mundo real al conjunto de pruebas sin conexión. Ese es el ciclo completo.

## Estrategias de escalado

El escalado de un agente es distinto del escalado de una API web sin estado, porque cada solicitud puede desencadenar varias llamadas costosas a modelos y herramientas. Cuatro técnicas cubren la mayor parte de las necesidades.

**Gestión de solicitudes sin estado.** No mantengas el estado de cada usuario en la memoria del proceso. Guarda los hilos de conversación en el almacén de hilos de Foundry o en un servicio de memoria para que cualquier instancia pueda atender cualquier solicitud. Esto permite escalar horizontalmente: añadir instancias sin sesiones persistentes en una instancia concreta.

**Enrutamiento de modelos.** No todas las solicitudes necesitan tu modelo más potente (y más costoso) . Enruta las solicitudes sencillas —clasificación de intenciones, respuestas factuales breves— a un modelo pequeño y rápido, y reserva el modelo grande para el razonamiento auténtico. El **Enrutador de modelos** de Foundry puede hacerlo por ti, o puedes implementar tu propio clasificador ligero. En el laboratorio crearás la versión personalizada.

**Almacenamiento de respuestas en caché.** Muchas consultas de soporte son casi duplicadas («¿Cómo restablezco mi contraseña?»). Guarda en caché las respuestas a preguntas frecuentes y sírvelas sin llamar al modelo. Incluso una tasa de aciertos de caché modesta reduce de forma significativa los costos y la latencia.

**Concurrencia y control de presión.** Los proveedores de modelos tienen límites de frecuencia. Limita la concurrencia, usa reintentos con espera exponencial y gestiona los errores con elegancia (una respuesta en cola como «ya nos ocupamos» es mejor que un error 500).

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

No puedes operar lo que no puedes ver. Como se explicó en la lección 10, Microsoft Agent Framework emite **OpenTelemetry** de forma nativa: cada llamada al modelo, invocación de herramienta y paso de orquestación se convierte en un intervalo. En producción, exporta esos intervalos a Microsoft Foundry (o a cualquier backend compatible con OTel) para poder:

- Seguir una queja de un cliente de principio a fin a través de cada llamada al modelo y a las herramientas.
- Supervisar la latencia p50/la latencia p95 y el costo por solicitud a lo largo del tiempo.
- Alertar sobre aumentos repentinos de la tasa de errores y anomalías de costos antes de que tus usuarios (o tu equipo de finanzas) se den cuenta.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Los atributos como `customer.tier` y `routed.model` son los que convierten una pared de seguimientos en preguntas que se pueden responder («¿Se está enrutando con demasiada frecuencia a los clientes empresariales al modelo pequeño?»).

## Optimización de costos

En los agentes de producción, los costos dependen principalmente de los tokens. Tres palancas, ordenadas por impacto:

1. **Elige un modelo del tamaño adecuado.** Un modelo pequeño que supere tu etapa de evaluación casi siempre es más barato que uno grande que también la supere. Usa la evaluación para *demostrar* que el modelo pequeño es suficientemente bueno, en lugar de elegir por precaución el modelo más grande.
2. **Enruta según la complejidad.** Como se indicó antes, paga los precios de un modelo grande solo por las solicitudes que necesiten su capacidad de razonamiento.
3. **Usa el almacenamiento en caché de forma intensiva.** La llamada al modelo más barata es la que nunca haces.

Las etapas de evaluación y el control de costos son la misma disciplina vista desde dos ángulos: la evaluación establece el *nivel mínimo de calidad*, y el enrutamiento y el almacenamiento en caché permiten acercarse lo más posible al *costo* asociado a ese nivel.

## Consideraciones para la implementación empresarial

**Gobernanza.** Los agentes alojados heredan el RBAC, la seguridad del contenido y el registro de auditoría de Foundry. Asigna a cada agente una identidad administrada con los privilegios mínimos necesarios: acceso de solo lectura a la base de conocimiento, acceso de alcance limitado a la API de gestión de tickets y nada más.

**Supervisión humana.** Algunas acciones tienen consecuencias demasiado importantes como para automatizarlas por completo: emitir un reembolso, eliminar una cuenta o escalar un caso al equipo jurídico. Microsoft Agent Framework admite herramientas que **requieren aprobación** : el agente propone la acción, la ejecución se pausa, una persona la aprueba o la rechaza y el flujo de trabajo se reanuda. Viste el mecanismo básico en la [lección 6](../06-building-trustworthy-agents/README.md); aquí lo implementarás.

**MCP en producción.** [MCP](../11-agentic-protocols/README.md) permite que tu agente consuma herramientas externas mediante una interfaz estándar. En producción, trata cada servidor MCP como un límite no confiable: fija la versión del servidor, ejecútalo con una identidad de alcance limitado, valida sus resultados y nunca le expongas secretos. Un servidor MCP es una dependencia, y las dependencias se actualizan con parches, se auditan y tienen límites de frecuencia.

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

Esos tres diagramas —desarrollo, implementación y ejecución— representan al mismo agente en tres etapas de su vida. En el laboratorio que sigue, aprenderás a crearlo.

## Laboratorio práctico: un agente de atención al cliente listo para producción

Abre [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) y sigue todos los pasos. Crearás un **agente de atención al cliente de Contoso** con todos los aspectos de producción integrados:

1. **Llamadas a herramientas** : consultar el estado de los pedidos y abrir tickets de soporte.
2. **RAG** : responder preguntas sobre directivas a partir de una base de conocimiento (Azure AI Search, con una alternativa en memoria para que el cuaderno se ejecute sin un recurso de Search).
3. **Memoria** : recordar al cliente a lo largo de los turnos de la conversación.
4. **Enrutamiento de modelos** : un clasificador de complejidad dirige cada solicitud a un modelo pequeño o grande.
5. **Almacenamiento de respuestas en caché** : las preguntas repetidas se responden desde la caché.
6. **Aprobación humana** : los reembolsos por encima de un umbral se pausan hasta que una persona los apruebe.
7. **Canalización de evaluación** : un pequeño conjunto de pruebas sin conexión evalúa al agente y actúa como etapa de control del lanzamiento.
8. **Observabilidad** : seguimiento de OpenTelemetry alrededor de cada solicitud.

### Recorrido guiado

El cuaderno está organizado de modo que cada aspecto de producción sea una sección independiente y ejecutable. El núcleo es el controlador de solicitudes con enrutamiento y almacenamiento en caché:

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

La etapa de evaluación que protege un lanzamiento tiene este aspecto:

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

Lee cada línea: el cuaderno mantiene los mecanismos básicos deliberadamente pequeños para que no haya nada oculto tras una llamada al marco de trabajo.

## Validación de un agente implementado con pruebas de humo

La etapa de evaluación anterior se ejecuta *sin conexión* con el objeto de tu agente. Una vez que el agente esté implementado como agente alojado, necesitarás una comprobación adicional, aún más económica: **¿el punto de conexión implementado realmente responde??**

Implementar correctamente solo demuestra que el plano de control aceptó la definición; no demuestra que el agente responda. Una dependencia ausente, un enrutamiento incorrecto del modelo o una conexión caducada pueden dejar una implementación en verde que no devuelve nada. Una **prueba rápida** lo detecta en segundos, en cada implementación, sin el costo de una evaluación completa.

Este repositorio incluye una canalización de pruebas rápidas lista para usar, basada en la [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Catálogo** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) contiene instrucciones y aserciones para el agente de soporte de Contoso (respuestas sobre políticas basadas en fuentes, una consulta de pedidos, mantenerse en el tema y continuidad en conversaciones de varios turnos). Los catálogos de los agentes de otras lecciones están junto a este; consulta [`tests/README.md`](../tests/README.md).
- **Flujo de trabajo** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) inicia sesión con Azure OIDC y envía cada instrucción mediante POST al endpoint Responses del agente; si alguna aserción no se cumple, el trabajo falla.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Ejecútala desde la pestaña **Acciones** una vez implementado el agente, proporcionando el endpoint del proyecto de Foundry y el nombre del agente. La identidad federada llama al endpoint sin modificar el agente: asígnale el rol **Foundry Agent Consumer** al agente o al proyecto para probar varios agentes. Piensa en las capas como una pirámide: las pruebas rápidas (¿se puede acceder al agente y responde?) se ejecutan en cada implementación; la evaluación sin conexión (¿es lo bastante bueno para publicarlo?) se ejecuta antes de la promoción; y la evaluación en línea (¿cómo se comporta en producción?) se ejecuta continuamente.

## Comprobación de conocimientos

Comprueba lo que has aprendido antes de pasar a la tarea.

**1. Aproximadamente, ¿qué proporción de un agente de producción corresponde al «modelo» y qué constituye el resto?**

<details>
<summary>Respuesta</summary>

El modelo es una parte minoritaria del sistema; a menudo se estima que ronda el 20 %. El resto es el esqueleto operativo: hospedaje y control de versiones, identidad y RBAC, estado externalizado, gestión de errores, seguimiento de costos, evaluación y controles con intervención humana. Llevar un agente a producción consiste principalmente en construir todo lo que va *alrededor* del ciclo de razonamiento.
</details>

**2. ¿Cuándo elegirías un agente hospedado en lugar de uno hospedado por el cliente?**

<details>
<summary>Respuesta</summary>

Elige un agente hospedado cuando quieras conservar tu propio marco de trabajo y ciclo de razonamiento, mientras Foundry administra el hospedaje del contenedor, el endpoint, el escalado, la identidad y la observabilidad. Sigues manteniendo tu código y sus dependencias. Elige uno hospedado por el cliente cuando ese código deba permanecer en el proceso de tu propia aplicación; elige un agente de instrucciones cuando quieras que Foundry también se encargue de la orquestación.
</details>

**3. ¿Por qué un agente escalable debe ser sin estado en la memoria de su propio proceso?**

<details>
<summary>Respuesta</summary>

Así cualquier instancia puede atender cualquier solicitud, lo que permite el escalado horizontal sin sesiones persistentes. El estado de conversación de cada usuario se externaliza a un almacén de hilos o a un servicio de memoria. Si el estado estuviera en la memoria del proceso, se perdería al reiniciarlo y no sería posible distribuir la carga libremente.
</details>

**4. ¿Qué problema resuelve el enrutamiento de modelos y cómo se relaciona con la evaluación?**

<details>
<summary>Respuesta</summary>

El enrutamiento envía las solicitudes sencillas a un modelo pequeño, económico y rápido, y reserva el modelo grande para el razonamiento genuino, controlando tanto la latencia como el costo. Se relaciona con la evaluación porque la evaluación es lo que *demuestra* que el modelo pequeño es lo bastante bueno para una clase de solicitudes; enrutar sin evaluar es hacer conjeturas.
</details>

**5. ¿Qué es una «puerta de evaluación» y en qué punto del ciclo de vida se encuentra?**

<details>
<summary>Respuesta</summary>

Una puerta de evaluación ejecuta un conjunto de pruebas sin conexión con una nueva versión del agente y bloquea la implementación a menos que la tasa de aprobación supere un umbral. Se sitúa entre «versión» e «implementación» en el ciclo de vida, de modo que la calidad sea un requisito previo a la publicación y no algo que se comprueba después.
</details>

**6. ¿Por qué se debe tratar un servidor MCP como un límite no confiable en producción?**

<details>
<summary>Respuesta</summary>

Porque es una dependencia externa a la que llama tu agente. Debes fijar su versión, ejecutarlo con una identidad de alcance limitado, validar sus resultados, limitar su tasa de solicitudes y nunca exponerle secretos: la misma disciplina que aplicas a cualquier dependencia de terceros. Sus resultados alimentan el razonamiento del agente, por lo que confiar en ellos sin validarlos supone un riesgo de seguridad.
</details>

**7. ¿Qué único cambio suele tener el mayor impacto en el costo de un agente en producción y por qué?**

<details>
<summary>Respuesta</summary>

Ajustar el tamaño del modelo: usar el modelo más pequeño que siga superando la puerta de evaluación. El costo está dominado por los tokens, y un modelo más pequeño que cumpla el umbral de calidad casi siempre es más barato que uno más grande. El almacenamiento en caché y el enrutamiento reducen aún más el costo, pero elegir el modelo base adecuado tiene el mayor efecto inicial.
</details>

**8. ¿Qué función cumplen en la observabilidad los atributos de span como `customer.tier` y `routed.model` ??**

<details>
<summary>Respuesta</summary>

Transforman trazas sin procesar en preguntas de negocio que se pueden responder. Sin atributos, tienes una pared de spans; con ellos puedes preguntar «¿se está enrutando con demasiada frecuencia a los clientes empresariales al modelo pequeño?» o «¿qué modelo atiende nuestras solicitudes más lentas?». Los atributos permiten segmentar la telemetría según las dimensiones importantes para tu operación.
</details>

## Tarea

Toma el agente de atención al cliente del laboratorio y refuérzalo para un escenario concreto: **un agente de soporte de facturación de suscripciones para una empresa SaaS.**

Tu entrega debe:

1. **Sustituir las herramientas** por otras relacionadas con la facturación: `get_subscription_status`, `get_invoice`, y `issue_credit` (los créditos superiores a $50 requieren aprobación humana).
2. **Añadir tres documentos RAG** que cubran la política de reembolsos, el ciclo de facturación y la política de cancelación de la empresa.
3. **Ampliar el conjunto de evaluación** a por lo menos ocho casos, incluidos al menos dos que *deban* activar la vía de aprobación humana, y confirmar que la puerta de evaluación aprueba o rechaza correctamente.
4. **Añadir un informe de costos**: después de ejecutar diez consultas variadas con el agente, indica cuántas se enviaron al modelo pequeño, cuántas al grande y cuántas se atendieron desde la caché.

Escribir un breve párrafo (en una celda Markdown) que explique qué regla de enrutamiento de modelos elegiste y cómo la validarías con tráfico real. No hay una única respuesta correcta: se evaluará si los aspectos de producción están conectados de forma coherente.

## Resumen

En esta lección llevaste un agente de prototipo a producción con Microsoft Foundry:

- El salto a producción consiste principalmente en construir el **esqueleto operativo** alrededor del modelo: hospedaje, identidad, estado, gestión de errores, costos, calidad y confianza.
- Aprendiste los tres **patrones de implementación** —hospedaje por el cliente, agentes hospedados y flujos de trabajo de agentes— y cuándo conviene cada uno.
- Recorriste el **ciclo de vida del agente,**, en el que la evaluación sin conexión **actúa como puerta de publicación** y la observabilidad en línea retroalimenta el conjunto de pruebas con los fallos.
- Aplicaste **estrategias de escalado** —diseño sin estado, enrutamiento de modelos, almacenamiento en caché y concurrencia limitada— y las relacionaste con la **optimización de costos**.
- Incorporaste **controles empresariales**: : RBAC, aprobación con intervención humana e integración segura de MCP para producción.
- Creaste un **agente de atención al cliente listo para producción** que integra todas estas preocupaciones en código ejecutable.

La siguiente lección recorre el camino opuesto: en lugar de ampliar los agentes y llevarlos a la nube, los llevarás *de vuelta* a una sola máquina de desarrollo y los ejecutarás completamente de forma local.

## Recursos adicionales

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Documentación de Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Descripción general de Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router en Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## ¿Listo para publicar?

Has conocido el esqueleto operativo de un agente de producción: patrones de implementación, puertas de evaluación, observabilidad, controles de costos y salvaguardas empresariales. Las lecciones 17 y 18 continúan este curso con agentes locales y seguridad de agentes. Si buscas un recorrido de producción independiente y completo que reúna estas prácticas en un solo agente, consulta:

**[Creación de agentes de IA desde cero hasta producción](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** está diseñado para seguirse en orden y utiliza un único ejemplo: un **agente de incorporación de desarrolladores**. Acompaña a ese agente a lo largo de todo el ciclo de vida:

- **Diseña**, y luego **constrúyelo** con Microsoft Agent Framework.
- **Evalúalo** en Microsoft Foundry, aplicando la misma idea de puerta de publicación que utilizaste en esta lección.
- **Impleméntalo** como agente hospedado y prepáralo para producción: gobernanza, memoria, un conjunto de herramientas mediante MCP y A2A.

El curso conecta los aspectos de producción tratados aquí a través del ciclo de vida completo de un agente.

## Lección anterior

[Creación de agentes de uso del equipo (CUA)](../15-browser-use/README.md)

## Lección siguiente

[Creación de agentes de IA locales](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->