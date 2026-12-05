# Desplegando Agentes Escalables con Microsoft Foundry

![Desplegando Agentes Escalables](../../../translated_images/es/lesson-16-thumbnail.d78cace536bc5d50.webp)

Hasta este punto en el curso has construido agentes que se ejecutan en tu laptop, dentro de un notebook, impulsados por `az login` y un puñado de variables de entorno. Esa es exactamente la manera correcta de aprender. No es la manera correcta de ejecutar un agente del que dependen miles de clientes a las 3 a.m.

Esta lección trata sobre la brecha entre "funciona en mi máquina" y "funciona, de manera confiable y asequible, en producción". Cerramos esa brecha usando **Microsoft Foundry** y el **Microsoft Foundry Agent Service**, y lo hacemos construyendo un agente real de soporte al cliente que tiene herramientas, recuperación, memoria, evaluación y monitoreo.

## Introducción

Esta lección cubrirá:

- La diferencia entre un **agente prototipo** y un **agente desplegado**, y por qué la transición se trata principalmente de todo lo *alrededor* del modelo.
- **Patrones de despliegue** para agentes: hospedados en cliente, hospedados en servicio (Hosted Agents) y orquestados por flujo de trabajo.
- El **ciclo de vida del agente** en Microsoft Foundry — crear, versionar, desplegar, evaluar, observar, retirar.
- **Estrategias de escalabilidad**: enrutamiento de modelo, caché, concurrencia y diseño sin estado.
- **Observabilidad** con OpenTelemetry y trazabilidad de Foundry.
- **Optimización de costos** mediante selección de modelo, enrutamiento y puertas de evaluación.
- **Consideraciones empresariales**: gobernanza, aprobación humana y ejecución segura de servidores MCP en producción.

## Objetivos de Aprendizaje

Después de completar esta lección, sabrás cómo:

- Elegir el patrón de despliegue correcto para una carga de trabajo dada del agente.
- Desplegar un agente en el Microsoft Foundry Agent Service para que esté versionado, gobernado y observable.
- Instrumentar un agente para trazabilidad y conectar una canalización de evaluación que se ejecuta antes de cada lanzamiento.
- Aplicar enrutamiento y caché de modelos para mantener la latencia y el costo bajo control a escala.
- Añadir una puerta de aprobación humana para acciones de alto riesgo e integrar un servidor MCP de forma segura en producción.

## Requisitos Previos

Esta lección asume que has completado las lecciones anteriores y te sientes cómodo con:

- Construir agentes con el [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lección 14).
- [Uso de Herramientas](../04-tool-use/README.md) (Lección 4) y [Agentic RAG](../05-agentic-rag/README.md) (Lección 5).
- [Memoria del Agente](../13-agent-memory/README.md) (Lección 13) y [Protocolos Agénticos / MCP](../11-agentic-protocols/README.md) (Lección 11).
- [Observabilidad y Evaluación](../10-ai-agents-production/README.md) (Lección 10) — esta lección se basa directamente en ella.

También necesitarás:

- Una **suscripción de Azure** y un **proyecto Microsoft Foundry** con al menos un modelo de chat desplegado.
- La **CLI de Azure** autenticada (`az login`).
- Python 3.12+ y los paquetes en el repositorio [`requirements.txt`](../../../requirements.txt).

## De Prototipo a Producción: Qué Cambia Realmente

Un agente prototipo y un agente de producción comparten el mismo ciclo central — razonar, llamar a herramientas, responder. Lo que cambia es todo lo que rodea ese ciclo. El modelo es quizás el 20% de un agente de producción; el otro 80% es el esqueleto operativo.

| Aspecto | Prototipo | Producción |
| --- | --- | --- |
| **Hospedaje** | Se ejecuta en tu notebook | Se ejecuta como un servicio hospedado, versionado y desplegado |
| **Identidad** | Tu token `az login` | Identidad gestionada con RBAC segmentado |
| **Estado** | En memoria, se pierde al reiniciar | Externalizado (almacén de hilos, servicio de memoria) |
| **Falla** | Ves el rastreo de error | Reintentos, alternativas, buzón de errores, alertas |
| **Costo** | "Son algunos centavos" | Rastreado por solicitud, enrutado, cacheado, presupuestado |
| **Calidad** | Observas la salida | Evaluado automáticamente antes de cada lanzamiento |
| **Confianza** | Apruebas cada acción | Política + intervención humana para acciones riesgosas |

Ten esta tabla en mente. Cada sección a continuación corresponde a una de estas filas.

## Patrones de Despliegue de Agentes

Hay tres patrones que usarás, a menudo en combinación.

Antes de elegir un entorno de ejecución para producción, compara [tipos de agentes de Microsoft de un vistazo en la Lección 02](../02-explore-agentic-frameworks/README.md#tipos-de-agentes-de-microsoft-en-un-vistazo). Elige un agente prompt de Foundry cuando el modelo, las instrucciones y las herramientas sean suficientes, o un agente hospedado cuando necesites tu propio marco, estado, middleware, o una orquestación multi-agente. Un agente prompt con el arnés Microsoft Copilot (vista previa) añade trabajo gestionado de múltiples pasos con archivos, herramientas y habilidades, pero Microsoft no recomienda esta vista previa para cargas de trabajo en producción. El arnés es una elección de tiempo de ejecución para un agente prompt, no un tipo de agente separado.

### 1. Agentes Hospedados en Cliente

El objeto agente vive dentro del proceso de *tu* aplicación. Tu código llama directamente al proveedor del modelo; el ciclo de razonamiento se ejecuta en tu servicio. Esto es lo que hizo cada lección anterior.

- **Úsalo cuando** necesites control total sobre el ciclo, middleware personalizado, o estés integrando el agente dentro de un backend existente.
- **Desventaja**: tú mismo gestionas la escalabilidad, el estado y la resiliencia.

### 2. Agentes Hospedados (Foundry Agent Service)

Empaqueta tu propio código y marco de agente en un contenedor. Tu código posee el ciclo de razonamiento y la orquestación; Foundry ejecuta el contenedor y provee el endpoint, la identidad, la escalabilidad y la observabilidad. Esto es diferente de un agente prompt, donde Foundry también posee la orquestación.

- **Úsalo cuando** necesites tu propio marco, estado, middleware, o una orquestación multi-agente con hospedaje gestionado por Foundry.
- **Desventaja**: aún mantienes la lógica y dependencias del agente, aunque Foundry gestiona el hospedaje.

### 3. Flujos de Trabajo de Agentes

Múltiples agentes (y herramientas) se componen en un grafo con flujo de control explícito — pasos secuenciales, bifurcaciones, nodos de aprobación humana y puntos de control duraderos que pueden pausar y reanudar. Esta es la capacidad **Workflows** del Microsoft Agent Framework aplicada a escala de despliegue.

- **Úsalo cuando** una sola tarea abarca varios agentes especializados o requiere un paso de aprobación en medio.
- **Desventaja**: más partes móviles; necesita observabilidad a nivel de orquestación.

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

## El Ciclo de Vida del Agente en Microsoft Foundry

Desplegar un agente no es un `push` único. Es un ciclo, y se parece mucho a un ciclo de lanzamiento de software porque eso es exactamente lo que es.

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

La idea clave, traída de [Lección 10](../10-ai-agents-production/README.md): **la evaluación offline es una puerta, no un pensamiento tardío.** Una nueva versión del agente no se lanza a menos que supere tus umbrales de evaluación. La observabilidad en línea luego alimenta las fallas del mundo real de vuelta al conjunto de pruebas offline. Ese es todo el ciclo.

## Estrategias de Escalabilidad

Escalar un agente es diferente a escalar una API web sin estado, porque cada solicitud puede desencadenar múltiples llamadas costosas a modelos y herramientas. Cuatro técnicas soportan la mayor carga.

**Manejo de solicitudes sin estado.** No mantengas estado por usuario en la memoria de tu proceso. Persiste los hilos de conversación en el almacén de hilos de Foundry o en un servicio de memoria para que cualquier instancia pueda manejar cualquier solicitud. Esto es lo que te permite escalar horizontalmente: añadir instancias, sin sesiones adhesivas.

**Enrutamiento de modelo.** No toda solicitud necesita tu modelo más capaz (y más caro). Enruta solicitudes simples — clasificación de intención, respuestas cortas y fácticas — a un modelo pequeño y rápido, y reserva el modelo grande para razonamiento genuino. El **Model Router** de Foundry puede hacerlo por ti, o puedes implementar un clasificador ligero tú mismo. Construirás la versión DIY en el laboratorio.

**Caché de respuestas.** Muchas consultas de soporte son casi duplicadas ("¿cómo restablezco mi contraseña?"). Cachea respuestas a preguntas comunes y sírvelas sin consultar al modelo en absoluto. Incluso una tasa modesta de aciertos en la caché reduce significativamente el costo y la latencia.

**Concurrencia y control de presión.** Los proveedores de modelo tienen límites de tasa. Limita tu concurrencia, usa reintentos con retroceso exponencial y falla de forma elegante (una respuesta en cola de "estamos en ello" supera un error 500).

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

## Observabilidad en Producción

No puedes operar lo que no puedes ver. Como se cubrió en la Lección 10, el Microsoft Agent Framework emite trazas **OpenTelemetry** de forma nativa: cada llamada a modelo, invocación de herramienta y paso de orquestación se convierte en un span. En producción, exportas esos spans a Microsoft Foundry (o cualquier backend compatible con OTel) para que puedas:

- Rastrear una queja de cliente de extremo a extremo a través de cada llamada a modelo y herramienta.
- Observar la latencia p50/p95 y el costo por solicitud a lo largo del tiempo.
- Alertar sobre picos de tasa de error y anomalías de costo antes que tus usuarios (o tu equipo financiero) las noten.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Atributos como `customer.tier` y `routed.model` son lo que convierte una muralla de trazas en preguntas respondibles ("¿se enrutan los clientes empresariales al modelo pequeño con demasiada frecuencia?").

## Optimización de Costos

El costo en agentes de producción está dominado por los tokens. Tres palancas, en orden de impacto:

1. **Dimensiona correctamente el modelo.** Un modelo pequeño que pasa tu puerta de evaluación es casi siempre más barato que uno grande que también pasa. Usa la evaluación para *probar* que el modelo pequeño es suficientemente bueno en lugar de elegir por defecto el modelo más grande por precaución.
2. **Enruta según la complejidad.** Como se dijo más arriba: paga precios de modelo grande solo para solicitudes que necesitan razonamiento de modelo grande.
3. **Cachea agresivamente.** La llamada de modelo más barata es la que nunca haces.

Las puertas de evaluación y el control de costos son la misma disciplina vista desde dos ángulos: la evaluación te dice el *piso de calidad*, el enrutamiento y la caché te mantienen lo más cerca posible del *costo* de ese piso.

## Consideraciones para Despliegue Empresarial

**Gobernanza.** Los Hosted Agents heredan el RBAC, seguridad de contenido y registro de auditoría de Foundry. Da a cada agente una identidad gestionada con el menor privilegio necesario: acceso de solo lectura a la base de conocimiento, acceso segmentado a la API de tiketado, nada más.

**Humano en el bucle.** Algunas acciones son demasiado importantes para automatizarlas por completo — emitir un reembolso, eliminar una cuenta, escalar a un equipo legal. El Microsoft Agent Framework soporta herramientas que **requieren aprobación**: el agente propone la acción, la ejecución se pausa, un humano aprueba o rechaza, y el flujo de trabajo continúa. Viste el primitivo en la [Lección 6](../06-building-trustworthy-agents/README.md); aquí lo despliegas.

**MCP en producción.** [MCP](../11-agentic-protocols/README.md) permite que tu agente consuma herramientas externas a través de una interfaz estándar. En producción, trata cada servidor MCP como un límite no confiable: fija la versión del servidor, ejecútalo con una identidad segmentada, valida sus salidas y nunca le expongas secretos. Un servidor MCP es una dependencia, y las dependencias se parchean, auditan y limitan en tasa.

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

Esos tres diagramas — desarrollo, despliegue, tiempo de ejecución — son el mismo agente en tres etapas de su vida. El laboratorio que sigue te guía en su construcción.

## Laboratorio Práctico: Un Agente de Soporte al Cliente Listo para Producción

Abre [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) y trabaja con él de principio a fin. Ensamblarás un **agente de soporte al cliente Contoso** con todas las preocupaciones de producción conectadas:

1. **Llamadas a herramientas** — consultar estado de órdenes y abrir tickets de soporte.
2. **RAG** — responder preguntas de políticas a partir de una base de conocimiento (Azure AI Search, con una solución alternativa en memoria para que el notebook funcione sin recurso Search).
3. **Memoria** — recordar al cliente a lo largo de los turnos de la conversación.
4. **Enrutamiento de modelo** — un clasificador de complejidad enruta cada solicitud a un modelo pequeño o grande.
5. **Caché de respuestas** — preguntas repetidas se sirven desde la caché.
6. **Aprobación humana** — los reembolsos que superan un umbral se pausan para la aprobación humana.
7. **Canalización de evaluación** — un pequeño conjunto de pruebas offline puntúa al agente y actúa como puerta de lanzamiento.
8. **Observabilidad** — trazabilidad OpenTelemetry alrededor de cada solicitud.

### Guía paso a paso

El notebook está organizado para que cada preocupación de producción sea una sección autocontenida y ejecutable. El corazón es el manejador de solicitudes con enrutamiento más caché:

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

La puerta de evaluación que protege un lanzamiento se ve así:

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

Lee cada línea — el notebook mantiene los primitivos deliberadamente pequeños para que nada quede oculto tras una llamada a framework.

## Validando un Agente Desplegado con Pruebas de Humo

La puerta de evaluación de arriba se ejecuta *offline* contra tu objeto agente. Una vez que el agente está desplegado como Hosted Agent, necesitas una revisión más, aun más económica: **¿el endpoint desplegado realmente está respondiendo?**

Desplegar "exitosamente" solo prueba que el plano de control aceptó la definición — no prueba que el agente responda. Una dependencia faltante, un mal enrutamiento de modelo o una conexión expirada pueden dejar un despliegue verde que no devuelve nada. Una **prueba de humo** detecta eso en segundos, en cada despliegue, sin el costo de una evaluación completa.

Este repositorio incluye una canalización de prueba de humo lista para usar construida sobre la GitHub Action [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test):

- **Catálogo** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) contiene indicaciones y afirmaciones para el agente de soporte de Contoso (respuestas con políticas fundamentadas, consulta de pedidos, mantener el tema y continuidad en múltiples turnos). Los catálogos para los agentes de otras lecciones viven junto a este — ver [`tests/README.md`](../tests/README.md).
- **Flujo de trabajo** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) inicia sesión con Azure OIDC y envía cada indicación al endpoint Responses del agente, fallando el trabajo ante cualquier fallo en las afirmaciones.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Ejecútalo desde la pestaña **Actions** una vez que tu agente esté desplegado, proporcionando el endpoint de tu proyecto Foundry y el nombre del agente. La identidad federada necesita el rol **Azure AI User** en el ámbito del proyecto Foundry. Piensa en las capas como una pirámide: las pruebas de humo (¿alcanzable y responde?) se ejecutan en cada despliegue, la evaluación offline (¿suficientemente buena para publicar?) se ejecuta antes de la promoción, y la evaluación en línea (¿cómo está funcionando en producción?) se ejecuta de forma continua.

## Comprobación de Conocimiento

Pon a prueba tu comprensión antes de pasar a la tarea.

**1. Aproximadamente, ¿qué porcentaje de un agente en producción es "el modelo" y qué es el resto?**

<details>
<summary>Respuesta</summary>

El modelo es una minoría del sistema — a menudo se menciona en torno al 20%. El resto es el esqueleto operativo: alojamiento y versionado, identidad y RBAC, estado externalizado, manejo de fallos, seguimiento de costes, evaluación y controles con intervención humana. Pasar a producción es principalmente construir todo *alrededor* del ciclo de razonamiento.
</details>

**2. ¿Cuándo elegirías un Agente Hospedado en lugar de un agente hospedado en cliente?**

<details>
<summary>Respuesta</summary>

Elige un agente hospedado cuando quieras mantener tu propio framework y ciclo de razonamiento mientras Foundry gestiona el alojamiento del contenedor, el endpoint, la escalabilidad, la identidad y la observabilidad. Aún mantienes tu código y dependencias. Elige hospedado en cliente cuando ese código debe permanecer en tu propio proceso de aplicación; elige un agente que use indicaciones cuando quieras que Foundry también gestione la orquestación.
</details>

**3. ¿Por qué un agente escalable debe ser sin estado en la memoria de su propio proceso?**

<details>
<summary>Respuesta</summary>

Para que cualquier instancia pueda manejar cualquier solicitud, lo cual permite escalabilidad horizontal sin sesiones persistentes. El estado de conversación por usuario se externaliza a un almacén de hilos o servicio de memoria. Si el estado viviera en la memoria del proceso, se perdería al reiniciar y no se podría distribuir la carga libremente.
</details>

**4. ¿Qué problema resuelve el enrutamiento del modelo y cómo se relaciona con la evaluación?**

<details>
<summary>Respuesta</summary>

El enrutamiento envía solicitudes simples a un modelo pequeño, económico y rápido y reserva el modelo grande para el razonamiento genuino, controlando tanto la latencia como el coste. Se relaciona con la evaluación porque esta es lo que *prueba* que el modelo pequeño es lo suficientemente bueno para una clase de solicitudes — el enrutamiento sin evaluación es una suposición.
</details>

**5. ¿Qué es una "puerta de evaluación" y dónde se sitúa en el ciclo de vida?**

<details>
<summary>Respuesta</summary>

Una puerta de evaluación ejecuta un conjunto de pruebas offline contra una nueva versión del agente y bloquea el despliegue a menos que la tasa de aprobación alcance un umbral. Se sitúa entre "versionar" y "desplegar" en el ciclo de vida, haciendo de la calidad una condición previa para el lanzamiento en lugar de algo que se verifica después de publicar.
</details>

**6. ¿Por qué un servidor MCP debe ser tratado como un límite no confiable en producción?**

<details>
<summary>Respuesta</summary>

Porque es una dependencia externa a la que tu agente hace llamadas. Deberías fijar su versión, ejecutarlo con una identidad limitada, validar sus salidas, limitar su tasa y nunca exponer secretos a él — la misma disciplina que aplicas a cualquier dependencia de terceros. Sus salidas fluyen dentro del razonamiento de tu agente, por eso la confianza no validada es un riesgo de seguridad.
</details>

**7. ¿Cuál cambio único suele tener el mayor impacto en el coste de un agente en producción, y por qué?**

<details>
<summary>Respuesta</summary>

Elegir el tamaño correcto del modelo — usar el modelo más pequeño que aún supere tu puerta de evaluación. El coste está dominado por tokens, y un modelo más pequeño que alcanza el umbral de calidad es casi siempre más barato que uno más grande. La caché y el enrutamiento reducen el coste aún más, pero elegir el modelo base correcto tiene el mayor efecto de primer orden.
</details>

**8. ¿Qué rol juegan los atributos de span como `customer.tier` y `routed.model` en la observabilidad?**

<details>
<summary>Respuesta</summary>

Transforman los rastreos en bruto en preguntas de negocio responibles. Sin atributos tienes un muro de spans; con ellos puedes preguntar "¿los clientes empresariales están siendo enrutados al modelo pequeño con demasiada frecuencia?" o "¿qué modelo gestiona nuestras solicitudes más lentas?" Los atributos son cómo se segmenta la telemetría por las dimensiones que importan a tu operación.
</details>

## Tarea

Toma el agente de soporte al cliente del laboratorio y refuérzalo para un escenario específico: **un agente de soporte de facturación por suscripción para una empresa SaaS.**

Tu entrega debe:

1. **Reemplazar las herramientas** con las relevantes para facturación: `get_subscription_status`, `get_invoice`, y `issue_credit` (créditos superiores a $50 requieren aprobación humana).
2. **Agregar tres documentos RAG** cubriendo la política de reembolsos de la empresa, el ciclo de facturación y la política de cancelación.
3. **Extender el conjunto de evaluación** a al menos ocho casos, incluidos al menos dos que *deberían* activar la ruta de aprobación humana, y confirmar que tu puerta de evaluación aprueba o rechaza correctamente.
4. **Agregar un informe de costes**: tras ejecutar diez consultas mixtas a través del agente, imprimir cuántas fueron al modelo pequeño, cuántas al modelo grande y cuántas se sirvieron desde caché.

Escribe un párrafo breve (en una celda markdown) explicando qué regla de enrutamiento de modelos elegiste y cómo la validarías con tráfico real. No hay una única respuesta correcta — te evaluarán sobre si los aspectos de producción están articulados coherentemente.

## Resumen

En esta lección trasladaste un agente de prototipo a producción con Microsoft Foundry:

- El salto a producción es principalmente sobre el **esqueleto operativo** alrededor del modelo — alojamiento, identidad, estado, manejo de fallos, costes, calidad y confianza.
- Aprendiste los tres **patrones de despliegue** — hospedado en cliente, Agentes Hospedados y Flujos de Trabajo de Agentes — y cuándo encaja cada uno.
- Recorriste el **ciclo de vida del agente**, donde la **evaluación offline actúa como una puerta de lanzamiento** y la observabilidad en línea retroalimenta los fallos al conjunto de prueba.
- Aplicaste **estrategias de escalado** — diseño sin estado, enrutamiento de modelos, caching y concurrencia limitada — y las conectaste con la **optimización de costes**.
- Integraste **controles empresariales**: RBAC, aprobación con intervención humana e integración segura MCP en producción.
- Construiste un **agente de soporte al cliente listo para producción** que vincula cada una de estas preocupaciones en código ejecutable.

La siguiente lección toma el camino contrario: en lugar de escalar agentes a la nube, los llevarás *hacia abajo* a una sola máquina de desarrollo y los ejecutarás completamente localmente.

## Recursos Adicionales

- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Documentación de Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/agents/overview" target="_blank">Resumen del Servicio de Agentes de Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/ai-foundry/openai/concepts/model-router" target="_blank">Enrutador de Modelos en Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Protocolo de Contexto del Modelo (MCP)</a>

## Lección Anterior

[Construyendo Agentes de Uso de Computadora (CUA)](../15-browser-use/README.md)

## Siguiente Lección

[Creando Agentes de IA Locales](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->