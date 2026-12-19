# Agentes de IA para principiantes: guía de estudio

Usa esta guía como complemento práctico mientras avanzas por el curso. No
pretende sustituir las lecciones. Te ayuda a decidir por dónde empezar, qué
buscar en cada lección y cómo conectar las ideas en una pequeña demostración
de agente.

Si es tu primera vez aquí, empieza por lo sencillo:

1. Lee la [Configuración del curso](./00-course-setup/README.md).
2. Completa las lecciones 01-06 en orden.
3. Ten presente una pequeña idea para una demostración mientras aprendes.
4. Después de cada lección, pregúntate: «¿Qué puede hacer ahora mi agente que no podía
   hacer antes?»

## Una demostración sencilla para tener presente

Una buena forma de aprender sobre agentes es seguir una misma idea de demostración a lo largo del curso.

Ejemplo de demostración: **un agente asistente del curso**.

El usuario pregunta:

> «Quiero aprender cómo usan herramientas los agentes. Encuentra las lecciones adecuadas, resume qué
> debería leer primero y proponme una tarea breve para practicar»

Un chatbot normal puede responder con lo que ya sabe. Un agente puede hacer más:

1. **Leer o buscar en los archivos del curso** para encontrar las lecciones adecuadas.
2. **Usar herramientas** para recuperar enlaces a lecciones, ejemplos o material de apoyo.
3. **Planificar** una ruta de aprendizaje breve en lugar de dar una respuesta muy larga.
4. **Usar el contexto** de la conversación actual para centrarse en el
   objetivo del estudiante.
5. **Recordar preferencias útiles** si la aplicación admite memoria.
6. **Mostrar trazas, citas o registros** para que el usuario pueda entender qué ocurrió.
7. **Aplicar barreras de protección** antes de realizar acciones arriesgadas o usar datos sensibles.

Mientras estudias cada lección, vuelve a esta demostración y pregúntate: ¿qué nueva capacidad
aportaría esta lección?

## A qué te estás preparando

Al final del curso, deberías poder explicar y crear sistemas de agentes
que combinen estas partes:

| Componente | Significado en lenguaje sencillo | En la demostración |
|------|------------------------|-------------|
| Modelo | El motor de razonamiento que interpreta la solicitud del usuario | Entiende que el estudiante quiere lecciones sobre el uso de herramientas |
| Herramientas | Funciones, API, archivos, navegadores o servicios que el agente puede usar | Busca en el repositorio o recupera contenido de las lecciones |
| Conocimiento | Documentos o datos que fundamentan la respuesta | Archivos README del curso y material de las lecciones |
| Contexto | Información incluida en la siguiente llamada al modelo | El objetivo del usuario y los resultados de las herramientas |
| Memoria | Información guardada para usarla más adelante | El estudiante prefiere ejemplos prácticos en Python |
| Planificación | Dividir un objetivo más amplio en pasos más pequeños | Encontrar lecciones, resumirlas y sugerir ejercicios |
| Orquestación | Distribuir el trabajo entre herramientas, pasos o agentes | Un planificador llama a una herramienta de búsqueda y luego a un resumidor |
| Confianza | Seguridad, protección, evaluación y observabilidad | Registra las llamadas a herramientas y pide confirmación antes de acciones de gran impacto |

## Modelos, proveedores e inicio de sesión

La mayoría de los ejemplos de Python en la nube usan **Microsoft Agent Framework (MAF)** con
`FoundryChatClient` y una implementación de modelo en un proyecto de **Microsoft Foundry** .
El código del agente y las herramientas se ejecutan en tu aplicación o kernel del cuaderno; llamar a
`as_agent()` no crea un agente de Foundry guardado. Algunas lecciones llaman directamente a Azure
OpenAI a través de Responses API, mientras que la lección 17 se ejecuta localmente con
Foundry Local. Sigue los requisitos previos de cada lección y la [Configuración del curso](./00-course-setup/README.md).

Para Foundry, inicia sesión con `az login` en el mismo entorno que tu kernel de Jupyter
. Se admite una cuenta personal de Microsoft con una suscripción de Azure;
no necesitas una cuenta profesional o educativa ni un nuevo inquilino. El proyecto de Foundry
debe estar en el inquilino y la suscripción seleccionados, y el usuario que inició sesión necesita el rol
de **Foundry User** ; (antes llamado **Azure AI User**) o permisos equivalentes del plano de datos en el proyecto.
Configuración del curso explica la selección del inquilino, la asignación opcional
`AZURE_TENANT_ID`, de roles y la verificación de la configuración.

El curso fija las dependencias principales del SDK en [`requirements.txt`](../../requirements.txt).
Algunas lecciones tienen requisitos previos aparte. Por ejemplo, el flujo de trabajo de la lección 11
demuestra la colaboración dentro del proceso y no requiere el SDK de A2A; instala
los requisitos opcionales de A2A [fijados por separado](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
solo cuando te conectes a un agente A2A remoto.

Elige un proveedor según la lección y tu entorno:

- **Microsoft Foundry** : la ruta principal en la nube para los cuadernos de agent-framework.
- **Azure OpenAI** : lo usan directamente ejemplos específicos; su punto de conexión y la configuración
  de implementación son independientes de la configuración del proyecto de Foundry.
- **Foundry Local** : ejecuta modelos en el dispositivo mediante una API compatible con OpenAI,
  sin un proyecto en la nube. Consulta [Configuración del curso](./00-course-setup/README.md).
- **MiniMax** : un proveedor opcional compatible con OpenAI para algunos ejemplos.

Los ejemplos del curso ya no usan GitHub Models, que dejó de funcionar en julio de 2026 y
no admite Responses API. Las notas históricas de la versión podrían seguir mencionando
la migración.

Para comparar **los agentes prompt de Foundry**, **con los agentes alojados**, y el entorno de ejecución opcional de
**Microsoft Copilot harness** , empieza por [el resumen de los tipos de agente de la lección 02
de](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
El harness es una opción de entorno de ejecución para un agente prompt, no un tipo de agente independiente;
sigue en versión preliminar y no se recomienda para cargas de trabajo de producción.

## Elige tu ruta de aprendizaje

Puedes hacer el curso completo en orden o ir directamente a una ruta según lo que quieras
crear.

| Si tu objetivo es... | Empieza por | Después estudia |
|-----------------------|------------|------------|
| Entender qué son los agentes | 01, 02, 03 | 04, 05, 06 |
| Crear un agente que use herramientas | 04 | 05, 07, 14 |
| Crear un agente basado en RAG | 05 | 04, 06, 12 |
| Diseñar flujos de trabajo de varios pasos | 07 | 08, 09, 14 |
| Entender los sistemas multiagente | 08 | 07, 09, 11 |
| Preparar agentes para producción | 06, 10 | 12, 13, 16, 18 |
| Implementar y escalar agentes en Foundry | 10, 16 | 06, 13, 18 |
| Crear agentes locales / con prioridad en el uso sin conexión | 17 | 04, 05, 11 |
| Explorar protocolos y automatización del navegador | 11, 15 | 10, 18 |

Consejo: si eres nuevo en el tema de los agentes, no te saltes las lecciones 01-06. Te darán el
vocabulario que necesitarás para el resto del curso.

## Guía lección por lección

| Lección | Qué aprenderás | Prueba esto después de la lección |
|--------|----------------|---------------------------|
| [01 - Introducción a los agentes de IA](./01-intro-to-ai-agents/README.md) | Qué diferencia a un agente de un chatbot básico. | Explica tu idea de demostración como un agente, no solo como una aplicación de chat. |
| [02 - Frameworks agénticos](./02-explore-agentic-frameworks/README.md) | Cómo ayudan los frameworks con los modelos, las herramientas, el estado y los flujos de trabajo, y cuáles son las diferencias entre los tipos de agente de Microsoft. | Elige si tu demostración necesita un agente dentro del proceso, un agente prompt guardado, el entorno de ejecución harness en versión preliminar o un agente alojado. |
| [03 - Patrones de diseño agéntico](./03-agentic-design-patterns/README.md) | Patrones habituales para diseñar el comportamiento de los agentes. | Esboza el recorrido del usuario antes de escribir código. |
| [04 - Uso de herramientas](./04-tool-use/README.md) | Cómo llaman los agentes a herramientas para obtener datos o realizar acciones. | Define una herramienta que necesitaría el agente de tu demostración. |
| [05 - RAG agéntico](./05-agentic-rag/README.md) | Cómo fundamenta la recuperación las respuestas de los agentes en documentos o datos. | Decide qué fuente de conocimiento debería consultar tu demostración. |
| [06 - Agentes confiables](./06-building-trustworthy-agents/README.md) | Cómo añadir barreras de protección, supervisión y un comportamiento más seguro. | Añade una regla que indique cuándo el agente debe consultar primero al usuario. |
| [07 - Diseño de planificación](./07-planning-design/README.md) | Cómo dividen los agentes los objetivos más amplios en pasos más pequeños. | Escribe un plan de tres pasos para la solicitud de tu demostración. |
| [08 - Diseño multiagente](./08-multi-agent/README.md) | Cómo coordinan agentes especializados las dependencias secuenciales y los flujos de trabajo/de distribución y recopilación simultáneas. | Decide si los agentes pueden trabajar de forma independiente o si uno debe recibir el resultado de otro. |
| [09 - Metacognición](./09-metacognition/README.md) | Cómo pueden los agentes revisar y mejorar sus propios resultados. | Añade una comprobación final antes de que responda el agente. |
| [10 - Agentes de IA en producción](./10-ai-agents-production/README.md) | Qué cambia cuando un agente pasa de una demostración a producción. | Enumera qué supervisarías: calidad, costo, latencia y errores. |
| [11 - Protocolos agénticos](./11-agentic-protocols/README.md) | Cómo conectan MCP, A2A y NLWeb los agentes con herramientas, datos y otros agentes. Los ejemplos de MCP usan la versión actual 2.x del SDK de Python; el flujo de trabajo del cuaderno se ejecuta dentro del proceso y las dependencias de A2A remoto son opcionales. | Identifica dónde podría simplificar la integración un protocolo estándar y distingue la colaboración local de la comunicación A2A remota. |
| [12 - Ingeniería de contexto](./12-context-engineering/README.md) | Cómo seleccionar, reducir, aislar y administrar el contexto. | Decide qué incluir en el prompt y qué dejar fuera. |
| [13 - Memoria de agentes](./13-agent-memory/README.md) | Cómo pueden los agentes guardar información útil entre interacciones. | Elige una preferencia segura que tu demostración pudiera recordar. |
| [14 - Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Componentes específicos del framework para agentes y flujos de trabajo, además del alojamiento de agentes de LangChain/y LangGraph en Microsoft Foundry. | Asocia los pasos de tu demostración con los conceptos del framework. |
| [15 - Agentes de uso del equipo](./15-browser-use/README.md) | Cómo pueden interactuar los agentes con navegadores o interfaces de usuario, incluidos ejemplos del mundo real como Microsoft Project Opal. | Elige una tarea del navegador que aun así requiera la confirmación del usuario. |
| [16 - Implementación de agentes escalables](./16-deploying-scalable-agents/README.md) | Cómo llevar un agente de prototipo a una implementación de producción escalable y observable en Microsoft Foundry (con agentes alojados, enrutamiento de modelos, almacenamiento en caché, puertas de evaluación y pruebas de humo). | Enumera los aspectos de producción que aún necesita tu demostración: alojamiento, enrutamiento, costo y evaluación. |
| [17 - Creación de agentes de IA locales](./17-creating-local-ai-agents/README.md) | Cómo crear agentes locales que se ejecutan por completo en tu máquina con Foundry Local y Qwen (herramientas locales, RAG local y MCP local). | Decide qué partes de tu demostración deberían seguir siendo privadas y ejecutarse localmente. |
| [18 - Protección de agentes de IA](./18-securing-ai-agents/README.md) | Cómo hacer que las acciones de los agentes sean más auditables y resistentes a la manipulación. | Decide qué acciones de tu demostración deberían registrarse o llevar un comprobante. |

## Validación de agentes implementados con pruebas de humo

Cuando implementes un agente (la lección 16), una **prueba de humo** es la primera comprobación más económica para verificar
que la implementación realmente responde. Este repositorio incluye catálogos listos para ejecutar
en [tests/](./tests/README.md) para los agentes implementables de las lecciones
01, 04, 05 y 16, conectados a la
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub
. Ejecútalos desde la pestaña **Actions** después de implementar el agente de la lección.
Las pruebas de humo son una primera barrera; la evaluación sin conexión y en línea de (las lecciones 10 y 16)
te indica qué tan *bueno* es el agente.

## Ideas clave en términos sencillos

### Herramientas

Una herramienta es algo que el agente puede llamar para realizar tareas fuera del modelo. Una buena herramienta
tiene un nombre claro, una función acotada, entradas tipadas, resultados predecibles y una forma segura
de gestionar errores.

Para la demostración del asistente del curso, una herramienta podría ser:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG y conocimiento

RAG ayuda al agente a responder a partir de material de referencia, en lugar de hacer conjeturas. En este
curso, ese material podría incluir los archivos README de las lecciones, ejemplos de código o recursos externos
enlazados desde las lecciones.

Usa RAG cuando la respuesta deba basarse en documentos, datos o archivos actuales del
proyecto.

### Planificación

La planificación resulta útil cuando una solicitud tiene más de un paso. Mantén los planes breves y
lo bastante claros para que un desarrollador o usuario pueda revisarlos.

Para la demostración, un plan podría ser:

1. Encontrar las lecciones relacionadas con el uso de herramientas.
2. Resumir las lecciones más pertinentes.
3. Recomendar una tarea para practicar.

### Contexto

El contexto es lo que el modelo ve en este momento. Si hay muy poco contexto, el agente puede
pasar por alto detalles importantes. Si hay demasiado, el agente puede volverse más lento, más costoso
o más propenso a confundirse.

Una buena ingeniería de contexto consiste en elegir la información adecuada para la siguiente
llamada al modelo.

### Memoria

La memoria es información guardada para usarla más adelante. No lo guardes todo. Guarda información
solo cuando sea útil, segura y fácil de actualizar o eliminar.

Por ejemplo, puede ser útil recordar que «el estudiante prefiere ejemplos en Python».
Por lo general, no es necesario recordar datos personales sensibles.

### Evaluación y observabilidad

La evaluación pregunta: ¿hizo el agente lo correcto?

La observabilidad pregunta: ¿podemos ver cómo ocurrió?

En los agentes de producción, lleva un registro de las llamadas al modelo, las llamadas a herramientas, el contexto recuperado,
la latencia, el costo, los errores y los comentarios de los usuarios.

### Confianza y seguridad

Los agentes confiables necesitan más que una instrucción útil. Usa herramientas con los privilegios mínimos necesarios,
aprobación humana para acciones de gran impacto, ocultación de datos cuando sea necesario y registros o
comprobantes de las acciones que deban auditarse.

## Rutina de repaso de 15 minutos

Sigue esta rutina después de cada lección:

1. **Resume la lección en una oración.**
2. **Nombra la nueva capacidad del agente.** Por ejemplo: uso de herramientas, recuperación,
   planificación, memoria, observabilidad o seguridad.
3. **Añádela a la demostración del asistente del curso.** ¿Qué cambia ahora en la demostración?
4. **Identifica el riesgo.** ¿Qué podría salir mal si se hace un uso indebido de esta capacidad?
5. **Escribe una pregunta de prueba.** ¿Cómo comprobarías que el agente se comporta correctamente?

## Autoevaluación rápida

Antes de continuar, intenta responder estas preguntas:

1. ¿Qué puede hacer un agente por sí solo que un chatbot normal no puede?
2. ¿Qué herramienta necesitaría primero tu agente y por qué?
3. ¿Qué fuente de conocimiento debería servir de base para la respuesta del agente?
4. ¿Qué contexto debería incluirse en la siguiente llamada al modelo?
5. ¿Qué debería recordar el agente y qué debería evitar almacenar?
6. ¿Cuándo debería pedir aprobación humana el agente?
7. ¿Qué registros, trazas o comprobantes te ayudarían a depurar o auditar el agente más adelante?

## Ejercicio final sugerido

Al final del curso, crea un agente pequeño que ayude a un estudiante a recorrer este
repositorio.

Versión mínima:

- Acepta un tema del usuario.
- Encuentra las lecciones más pertinentes.
- Resume qué conviene leer primero.
- Sugiere una tarea práctica.
- Muestra qué archivos de lecciones o enlaces se utilizaron.

Versión ampliada:

- Recuerda el lenguaje de programación preferido del estudiante.
- Usa un plan sencillo antes de responder.
- Añade una etapa de autoevaluación antes de la respuesta final.
- Registra las llamadas a herramientas y las fuentes recuperadas.
- Pide confirmación antes de abrir tareas de automatización del navegador o de la interfaz de usuario.

Esto te ofrece una forma pequeña pero realista de practicar herramientas, RAG, planificación,
contexto, memoria, observabilidad y confianza en un solo proyecto.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->