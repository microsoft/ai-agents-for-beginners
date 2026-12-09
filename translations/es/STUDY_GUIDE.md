# Agentes de IA para Principiantes - Guía de Estudio

Usa esta guía como un acompañante práctico mientras avanzas en el curso. No está
diseñada para reemplazar las lecciones. Te ayuda a decidir dónde comenzar, qué
buscar en cada lección y cómo conectar las ideas en una pequeña demo de agente
funcional.

Si es tu primera vez aquí, comienza de manera simple:

1. Lee el [Course Setup](./00-course-setup/README.md).
2. Completa las lecciones 01-06 en orden.
3. Mantén una pequeña idea de demo en mente mientras aprendes.
4. Después de cada lección, pregúntate: "¿Qué puede hacer mi agente ahora que antes
   no podía?"

## Una Demo Simple para Recordar

Una buena manera de aprender sobre agentes es seguir una idea de demo a lo largo del curso.

Ejemplo de demo: **un agente ayudante del curso**.

El usuario pregunta:

> "Quiero aprender cómo los agentes usan herramientas. Encuentra las lecciones adecuadas,
> resúmeme qué debería leer primero y dame una tarea corta de práctica."

Un chatbot común puede responder con lo que ya sabe. Un agente puede hacer más:

1. **Leer o buscar archivos del curso** para encontrar las lecciones adecuadas.
2. **Usar herramientas** para obtener enlaces de lecciones, ejemplos o material de apoyo.
3. **Planear** un camino corto de aprendizaje en lugar de dar una respuesta larga.
4. **Usar el contexto** de la conversación actual para enfocarse en la meta del aprendiz.
5. **Recordar preferencias útiles** si la aplicación soporta memoria.
6. **Mostrar rastros, citas o registros** para que el usuario entienda lo que sucedió.
7. **Aplicar barreras de seguridad** antes de tomar acciones riesgosas o usar datos sensibles.


agregaría esta lección?


## Hacia Dónde Estás Construyendo

Al final del curso, deberías poder explicar y construir sistemas de agentes
que combinan estas partes:

| Parte | Significado en lenguaje sencillo | En la demo |
|------|------------------------------|-------------|
| Modelo | El motor de razonamiento que interpreta la solicitud del usuario | Entiende que el aprendiz quiere lecciones sobre el uso de herramientas |
| Herramientas | Funciones, API, archivos, navegadores o servicios que el agente puede usar | Busca en el repositorio o recupera contenido de lecciones |
| Conocimiento | Documentos o datos usados para fundamentar la respuesta | Archivos README del curso y material de las lecciones |
| Contexto | Información incluida en la siguiente llamada al modelo | La meta del usuario y los resultados de las herramientas |
| Memoria | Información guardada para uso posterior | El aprendiz prefiere ejemplos prácticos en Python |
| Planificación | Dividir una meta más grande en pasos más pequeños | Encontrar lecciones, resumirlas, sugerir práctica |
| Orquestación | Dirigir el trabajo entre herramientas, pasos o agentes | Un planificador llama a una herramienta de búsqueda, luego a un resumidor |
| Confianza | Seguridad, evaluación y observabilidad | Registra llamadas a herramientas y pregunta antes de acciones de alto impacto |

## Modelos, proveedores e inicio de sesión

La mayoría de los ejemplos de Python en la nube usan **Microsoft Agent Framework (MAF)** con
`FoundryChatClient` y una implementación de modelo en un proyecto de **Microsoft Foundry**.
El código del agente y las herramientas se ejecutan en tu aplicación o kernel del notebook; llamar a
`as_agent()` no crea un agente de Foundry guardado. Algunas lecciones llaman directamente a Azure
OpenAI mediante la API Responses, mientras que la lección 17 se ejecuta localmente con
Foundry Local. Sigue los requisitos previos de cada lección y la [Configuración del curso](./00-course-setup/README.md).

Para Foundry, inicia sesión con `az login` en el mismo entorno que tu Jupyter
kernel. Se admite una cuenta personal de Microsoft con una suscripción de Azure;
no necesitas una cuenta profesional o educativa ni un inquilino nuevo. El proyecto de Foundry
debe estar en el inquilino y la suscripción seleccionados, y el usuario que inició sesión necesita
el **Foundry User** rol (anteriormente **Azure AI User**) o permisos equivalentes de plano de datos
en el proyecto. La configuración del curso explica la selección del inquilino, opcional
`AZURE_TENANT_ID`, la asignación de roles y la verificación de la configuración.

El curso fija las dependencias principales del SDK en [`requirements.txt`](../../requirements.txt).
Algunas lecciones tienen requisitos previos independientes. Por ejemplo, el flujo de trabajo de la lección 11
demuestra la colaboración en proceso y no requiere el SDK de A2A; instala
los [requisitos opcionales de A2A](../../11-agentic-protocols/code_samples/requirements-a2a.txt), fijados por separado,
solo cuando te conectes a un agente A2A remoto.

Elige un proveedor según la lección y tu entorno:

- **Microsoft Foundry** — la principal opción en la nube para los cuadernos de agent-framework.
- **Azure OpenAI** — usado directamente por ejemplos específicos; su punto de conexión y la configuración
  de implementación son independientes de la configuración del proyecto de Foundry.
- **Foundry Local** — ejecuta modelos en el dispositivo mediante una API compatible con OpenAI,
  sin un proyecto en la nube. Consulta [Configuración del curso](./00-course-setup/README.md).
- **MiniMax** — un proveedor opcional compatible con OpenAI para ejemplos seleccionados.

Los ejemplos del curso ya no usan GitHub Models, que se retiró en julio de 2026 y
no es compatible con la API Responses. Las notas de versiones anteriores aún pueden mencionar
la migración.

Para comparar **agentes de prompt de Foundry**, **agentes hospedados**, y el entorno de ejecución opcional del
**arnés de Microsoft Copilot** , empieza por [tipos de agente de la Lección 02
resumen](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
El arnés es una opción de entorno de ejecución para un agente de prompt, no un tipo de agente independiente;
sigue en versión preliminar y no se recomienda para cargas de trabajo de producción.

## Elige Tu Ruta de Aprendizaje

Puedes tomar el curso completo en orden o saltar a una ruta basada en lo que quieres
construir.

| Si tu objetivo es... | Comienza con | Luego estudia |
|-----------------------|------------|------------|
| Entender qué son los agentes | 01, 02, 03 | 04, 05, 06 |
| Construir un agente que use herramientas | 04 | 05, 07, 14 |
| Construir un agente basado en RAG | 05 | 04, 06, 12 |
| Diseñar flujos de trabajo de múltiples pasos | 07 | 08, 09, 14 |
| Entender sistemas multiagente | 08 | 07, 09, 11 |
| Preparar agentes para producción | 06, 10 | 12, 13, 16, 18 |
| Desplegar y escalar agentes en Foundry | 10, 16 | 06, 13, 18 |
| Construir agentes locales / offline-first | 17 | 04, 05, 11 |
| Explorar protocolos y automatización en navegador | 11, 15 | 10, 18 |

Consejo: si eres nuevo en agentes, no saltes las lecciones 01-06. Te dan el
vocabulario que necesitarás para el resto del curso.

## Guía Lección por Lección

| Lección | Qué aprenderás | Prueba esto después de la lección |
|--------|----------------|---------------------------|
| [01 - Introducción a los agentes de IA](./01-intro-to-ai-agents/README.md) | Qué diferencia a un agente de un chatbot básico. | Explica tu idea de demostración como un agente, no solo como una aplicación de chat. |
| [02 - Marcos agentivos](./02-explore-agentic-frameworks/README.md) | Cómo ayudan los marcos con los modelos, las herramientas, el estado, los flujos de trabajo y las diferencias entre los tipos de agentes de Microsoft. | Elige si tu demostración necesita un agente en proceso, un agente con un prompt guardado, el entorno de ejecución del arnés de vista previa o un agente hospedado. |
| [03 - Patrones de diseño agentivo](./03-agentic-design-patterns/README.md) | Patrones comunes para diseñar el comportamiento de los agentes. | Esboza el recorrido del usuario antes de escribir código. |
| [04 - Uso de herramientas](./04-tool-use/README.md) | Cómo llaman los agentes a las herramientas para obtener datos o realizar acciones. | Define una herramienta que necesitaría tu agente de demostración. |
| [05 - RAG agentivo](./05-agentic-rag/README.md) | Cómo la recuperación fundamenta las respuestas de los agentes en documentos o datos. | Decide qué fuente de conocimiento debería consultar tu demostración. |
| [06 - Agentes confiables](./06-building-trustworthy-agents/README.md) | Cómo agregar límites de seguridad, supervisión y un comportamiento más seguro. | Agrega una regla para determinar cuándo el agente debería consultar primero al usuario. |
| [07 - Diseño de planificación](./07-planning-design/README.md) | Cómo dividen los agentes los objetivos más grandes en pasos más pequeños. | Escribe un plan de tres pasos para la solicitud de tu demostración. |
| [08 - Diseño multiagente](./08-multi-agent/README.md) | Cómo coordinan los flujos de trabajo con dependencias secuenciales y ramificación y convergencia simultáneas a agentes especializados. | Decide si los agentes pueden trabajar de forma independiente o si uno debe recibir el resultado de otro. |
| [09 - Metacognición](./09-metacognition/README.md) | Cómo pueden los agentes revisar y mejorar sus propios resultados. | Agrega una autocomprobación final antes de que responda el agente. |
| [10 - Agentes de IA en producción](./10-ai-agents-production/README.md) | Qué cambia cuando un agente pasa de la demostración a la producción. | Haz una lista de lo que supervisarías: calidad, costo, latencia y errores. |
| [11 - Protocolos agentivos](./11-agentic-protocols/README.md) | Cómo conectan MCP, A2A y NLWeb a los agentes con herramientas, datos y otros agentes. Los ejemplos de MCP usan el SDK de Python 2.x actual; el flujo de trabajo del cuaderno se ejecuta en proceso y las dependencias remotas de A2A son opcionales. | Identifica dónde podría simplificar la integración un protocolo estándar y distingue la colaboración local de la comunicación remota de A2A. |
| [12 - Ingeniería de contexto](./12-context-engineering/README.md) | Cómo seleccionar, reducir, aislar y administrar el contexto. | Decide qué debe incluirse en el prompt y qué debe quedar fuera. |
| [13 - Memoria de agentes](./13-agent-memory/README.md) | Cómo pueden guardar los agentes información útil entre interacciones. | Elige una preferencia segura que tu demostración pudiera recordar. |
| [14 - Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Componentes básicos específicos del marco para agentes y flujos de trabajo, además del hospedaje de agentes de LangChain/LangGraph en Microsoft Foundry. | Asocia los pasos de tu demostración con los conceptos del marco. |
| [15 - Agentes de uso de computadoras](./15-browser-use/README.md) | Cómo pueden interactuar los agentes con el navegador o las interfaces de usuario, incluidos ejemplos del mundo real como Microsoft Project Opal. | Elige una tarea del navegador que aún deba requerir la confirmación del usuario. |
| [16 - Implementación de agentes escalables](./16-deploying-scalable-agents/README.md) | Cómo llevar un agente del prototipo a una implementación de producción escalable y observable en Microsoft Foundry (agentes hospedados, enrutamiento de modelos, almacenamiento en caché, controles de evaluación y pruebas de humo). | Haz una lista de los aspectos de producción que aún necesita tu demostración: hospedaje, enrutamiento, costo y evaluación. |
| [17 - Creación de agentes de IA locales](./17-creating-local-ai-agents/README.md) | Cómo crear agentes con prioridad local que se ejecutan por completo en tu equipo con Foundry Local y Qwen (herramientas locales, RAG local y MCP local). | Decide qué partes de tu demostración deberían permanecer privadas y ejecutarse localmente. |
| [18 - Protección de agentes de IA](./18-securing-ai-agents/README.md) | Cómo hacer que las acciones de los agentes sean más auditables y evidentes ante manipulaciones. | Decide qué acciones de tu demostración deberían registrarse o incluir un comprobante. |

## Validando Agentes Desplegados con Pruebas de Humo

Cuando despliegas un agente (Lección 16), una **prueba de humo** es la primera
comprobación más económica para verificar que el despliegue realmente responde. Este repositorio incluye catálogos listos para ejecutar
bajo [tests/](./tests/README.md) para los agentes desplegables en las Lecciones
01, 04, 05 y 16, conectados con la
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) Acción de GitHub.
Ejecútalas desde la pestaña **Actions** después de desplegar el agente de la lección.
Las pruebas de humo son una primera puerta — las evaluaciones offline y online (Lecciones 10 y 16)
te dicen qué tan *bueno* es el agente.

## Ideas Clave en Términos para Principiantes

### Herramientas

Una herramienta es algo que el agente puede invocar para hacer trabajo fuera del modelo. Una buena herramienta
tiene un nombre claro, una tarea específica, entradas tipadas, salida predecible y una forma segura
de fallar.

Para la demo del asistente del curso, una herramienta podría ser:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG y Conocimiento

RAG ayuda al agente a responder desde material fuente en lugar de adivinar. En este
curso, ese material fuente podrían ser los READMEs de las lecciones, ejemplos de código o recursos externos
enlazados desde las lecciones.

Usa RAG cuando la respuesta debe estar fundamentada en documentos, datos o archivos
actuales de proyectos.

### Planificación

La planificación es útil cuando la solicitud tiene más de un paso. Mantén los planes cortos y
lo suficientemente visibles para que un desarrollador o usuario pueda inspeccionarlos.

Para la demo, un plan podría ser:

1. Encuentra lecciones relacionadas con el uso de herramientas.
2. Resume las lecciones más relevantes.
3. Recomienda una tarea práctica.

### Contexto

El contexto es lo que el modelo ve en este momento. Poca información puede hacer que el agente
pierda detalles importantes. Mucho contexto puede hacer que el agente sea más lento, más costoso,
o más fácil de confundir.

Una buena ingeniería de contexto significa elegir la información correcta para la próxima
llamada al modelo.

### Memoria

La memoria es la información guardada para más adelante. No guardes todo. Guarda la información
solo cuando sea útil, segura y fácil de actualizar o eliminar.

Por ejemplo, recordar "el aprendiz prefiere ejemplos en Python" puede ser útil.
Recordar datos personales sensibles generalmente no lo es.

### Evaluación y Observabilidad

La evaluación pregunta: ¿hizo el agente lo correcto?

La observabilidad pregunta: ¿podemos ver cómo sucedió?

Para agentes en producción, lleva registro de llamadas al modelo, llamadas a herramientas, contexto recuperado,
latencia, costes, fallos y retroalimentación de usuarios.

### Confianza y Seguridad

Los agentes confiables necesitan más que un prompt útil. Usa herramientas con privilegios mínimos,
aprobación humana para acciones de alto impacto, redacción de datos donde sea necesario, y registros o
recibos para acciones que deben auditarse.

## Una Rutina de Revisión de 15 Minutos

Usa esta rutina después de cada lección:

1. **Resume la lección en una oración.**
2. **Nombra la nueva capacidad del agente.** Por ejemplo: uso de herramientas, recuperación,
   planificación, memoria, observabilidad o seguridad.
3. **Agrégala a la demo del asistente del curso.** ¿Qué cambia en la demo ahora?
4. **Encuentra el riesgo.** ¿Qué podría salir mal si esta capacidad es mal usada?
5. **Escribe una pregunta de prueba.** ¿Cómo verificarías que el agente se comporta bien?

## Auto-Check Rápido

Antes de continuar, intenta responder estas preguntas:

1. ¿Qué puede hacer un agente que un chatbot normal no puede hacer por sí solo?
2. ¿Qué herramienta necesitaría tu agente primero, y por qué?
3. ¿Qué fuente de conocimiento debería fundamentar la respuesta del agente?
4. ¿Qué contexto debería incluirse en la próxima llamada al modelo?

5. ¿Qué debería recordar el agente y qué debería evitar almacenar?
6. ¿Cuándo debería el agente pedir aprobación humana?
7. ¿Qué registros, trazas o recibos te ayudarían a depurar o auditar el agente más tarde?


## Ejercicio Propuesto Final

Al final del curso, crea un pequeño agente que ayude a un aprendiz a navegar por este
repositorio.

Versión mínima:

- Aceptar un tema del usuario.
- Encontrar las lecciones más relevantes.
- Resumir qué leer primero.
- Sugerir una tarea práctica.
- Mostrar qué archivos de lecciones o enlaces se usaron.

Versión avanzada:

- Recordar el lenguaje de programación preferido del aprendiz.
- Usar un plan simple antes de responder.
- Añadir un paso de autoverificación antes de la respuesta final.
- Registrar llamadas a herramientas y fuentes consultadas.
- Solicitar confirmación antes de abrir el navegador o tareas de automatización de UI.

Esto te ofrece una forma pequeña pero realista de practicar herramientas, RAG, planificación,
contexto, memoria, observabilidad y confianza en un solo proyecto.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->