# Agentes de IA en producción: observabilidad y evaluación

[![Agentes de IA en producción](../../../translated_images/es/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

A medida que los agentes de IA pasan de prototipos experimentales a aplicaciones del mundo real, es importante poder comprender su comportamiento, supervisar su rendimiento y evaluar sistemáticamente sus resultados.

## Objetivos de aprendizaje

Al completar esta lección, sabrás cómo y comprenderás:
- Los conceptos básicos de observabilidad y evaluación de agentes
- Técnicas para mejorar el rendimiento, los costos y la eficacia de los agentes
- Qué evaluar en tus agentes de IA y cómo hacerlo de forma sistemática
- Cómo controlar los costos al implementar agentes de IA en producción
- Cómo instrumentar agentes creados con Microsoft Agent Framework

El objetivo es proporcionarte los conocimientos necesarios para transformar tus agentes de "caja negra" en sistemas transparentes, manejables y confiables.

_**Nota:** Es importante implementar agentes de IA que sean seguros y confiables. Consulta también la lección [Construcción de agentes de IA confiables](../06-building-trustworthy-agents/README.md)._

## Trazas y spans

Las herramientas de observabilidad, como [Langfuse](https://langfuse.com/) o [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry), suelen representar las ejecuciones de los agentes como trazas y spans.

- **Traza** representa una tarea completa del agente, de principio a fin (como atender una consulta de un usuario).
- **Los spans** son pasos individuales dentro de la traza (como llamar a un modelo de lenguaje o recuperar datos).

![Árbol de trazas en Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- URL de imagen conservada con fines ilustrativos -->

Sin observabilidad, un agente de IA puede parecer una "caja negra": su estado interno y su razonamiento son opacos, lo que dificulta diagnosticar problemas u optimizar el rendimiento. Con observabilidad, los agentes se convierten en "cajas de cristal", que ofrecen la transparencia vital para generar confianza y garantizar que funcionen según lo previsto. 

## Por qué importa la observabilidad en entornos de producción

La transición de los agentes de IA a entornos de producción introduce nuevos desafíos y requisitos. La observabilidad ya no es un "lujo", sino una capacidad fundamental:

*   **Depuración y análisis de causas raíz**: Cuando un agente falla o genera un resultado inesperado, las herramientas de observabilidad proporcionan las trazas necesarias para localizar el origen del error. Esto es especialmente importante en agentes complejos que pueden implicar varias llamadas a LLM, interacciones con herramientas y lógica condicional.
*   **Gestión de latencia y costos**: Los agentes de IA suelen depender de LLM y otras API externas que cobran por token o por llamada. La observabilidad permite realizar un seguimiento preciso de estas llamadas y ayuda a identificar las operaciones excesivamente lentas o costosas. Esto permite a los equipos optimizar las indicaciones, elegir modelos más eficientes o rediseñar los flujos de trabajo para gestionar los costos operativos y garantizar una buena experiencia de usuario.
*   **Confianza, seguridad y cumplimiento**: En muchas aplicaciones, es importante garantizar que los agentes se comporten de forma segura y ética. La observabilidad proporciona un registro de auditoría de las acciones y decisiones de los agentes. Esto se puede utilizar para detectar y mitigar problemas como la inyección de prompts, la generación de contenido dañino o la gestión inadecuada de información de identificación personal (PII). Por ejemplo, puedes revisar las trazas para entender por qué un agente dio una respuesta determinada o usó una herramienta específica.
*   **Ciclos de mejora continua**: Los datos de observabilidad son la base de un proceso de desarrollo iterativo. Al supervisar el rendimiento de los agentes en el mundo real, los equipos pueden identificar áreas de mejora, recopilar datos para ajustar los modelos y validar el impacto de los cambios. Esto crea un ciclo de retroalimentación en el que los conocimientos de producción obtenidos mediante la evaluación en línea sirven para orientar la experimentación y el perfeccionamiento sin conexión, lo que mejora progresivamente el rendimiento de los agentes.

## Métricas clave que hay que seguir

Para supervisar y comprender el comportamiento de los agentes, se deben seguir diversas métricas y señales. Aunque las métricas específicas pueden variar según el propósito del agente, algunas son importantes en todos los casos.

Estas son algunas de las métricas más comunes que supervisan las herramientas de observabilidad:

**Latencia:** ¿Con qué rapidez responde el agente? Los tiempos de espera prolongados afectan negativamente a la experiencia del usuario. Debes medir la latencia de las tareas y de los pasos individuales mediante el seguimiento de las ejecuciones de los agentes. Por ejemplo, un agente que tarda 20 segundos en realizar todas las llamadas al modelo podría acelerarse usando un modelo más rápido o ejecutando las llamadas al modelo en paralelo.

**Costos:** ¿Cuál es el costo por ejecución del agente? Los agentes de IA dependen de llamadas a LLM que se cobran por token o de API externas. El uso frecuente de herramientas o de varias indicaciones puede aumentar rápidamente los costos. Por ejemplo, si un agente llama a un LLM cinco veces para obtener una mejora marginal en la calidad, debes evaluar si el costo se justifica o si puedes reducir el número de llamadas o usar un modelo más barato. La supervisión en tiempo real también puede ayudar a identificar aumentos inesperados (por ejemplo, errores que provocan bucles excesivos de llamadas a la API).

**Errores de solicitudes:** ¿Cuántas solicitudes no pudo completar el agente? Esto puede incluir errores de API o llamadas fallidas a herramientas. Para que tu agente sea más sólido frente a estos errores en producción, puedes configurar mecanismos alternativos o reintentos. Por ejemplo, si el proveedor A de LLM no está disponible, puedes cambiar al proveedor B de LLM como respaldo.

**Comentarios de los usuarios:** La implementación de evaluaciones directas de los usuarios proporciona información valiosa. Esto puede incluir calificaciones explícitas (👍pulgar hacia arriba/👎hacia abajo, ⭐de 1 a 5 estrellas) o comentarios de texto. Los comentarios negativos constantes deberían alertarte, ya que indican que el agente no está funcionando según lo previsto. 

**Comentarios implícitos de los usuarios:** El comportamiento de los usuarios proporciona comentarios indirectos, incluso sin calificaciones explícitas. Esto puede incluir reformular una pregunta de inmediato, repetir consultas o hacer clic en un botón de reintento. Por ejemplo, si observas que los usuarios hacen la misma pregunta repetidamente, es señal de que el agente no está funcionando según lo previsto.

**Precisión:** ¿Con qué frecuencia genera el agente resultados correctos o deseables? Las definiciones de precisión varían (por ejemplo, corrección en la resolución de problemas, precisión en la recuperación de información o satisfacción del usuario). El primer paso es definir cómo se ve el éxito para tu agente. Puedes hacer un seguimiento de la precisión mediante comprobaciones automatizadas, puntuaciones de evaluación o etiquetas de finalización de tareas. Por ejemplo, marcando las trazas como "correctas" o "fallidas". 

**Métricas de evaluación automatizada:** También puedes configurar evaluaciones automatizadas. Por ejemplo, puedes usar un LLM para puntuar el resultado del agente, es decir, para determinar si es útil, preciso o no. También hay varias bibliotecas de código abierto que te ayudan a puntuar distintos aspectos del agente. Por ejemplo, [RAGAS](https://docs.ragas.io/) para agentes RAG o [LLM Guard](https://github.com/protectai/llm-guard) para detectar lenguaje dañino o inyección de prompts. 

En la práctica, una combinación de estas métricas ofrece la mejor cobertura del estado de un agente de IA. En el [cuaderno de ejemplo](./code_samples/10-expense_claim-demo.ipynb) de este capítulo, te mostraremos cómo se ven estas métricas en ejemplos reales; pero primero aprenderemos cómo es un flujo de trabajo de evaluación típico.

## Instrumenta tu agente

Para recopilar datos de seguimiento, tendrás que instrumentar tu código. El objetivo es instrumentar el código del agente para emitir trazas y métricas que una plataforma de observabilidad pueda capturar, procesar y visualizar.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) se ha convertido en un estándar del sector para la observabilidad de LLM. Proporciona un conjunto de API, SDK y herramientas para generar, recopilar y exportar datos de telemetría. 

Hay muchas bibliotecas de instrumentación que envuelven los marcos de trabajo de agentes existentes y facilitan la exportación de spans de OpenTelemetry a una herramienta de observabilidad. Microsoft Agent Framework se integra de forma nativa con OpenTelemetry. A continuación se muestra un ejemplo de instrumentación de un agente MAF:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

El [cuaderno de ejemplo](./code_samples/10-expense_claim-demo.ipynb) de este capítulo mostrará cómo instrumentar tu agente MAF.

**Creación manual de spans:** Aunque las bibliotecas de instrumentación ofrecen una buena base, a menudo se necesitan datos más detallados o personalizados. Puedes crear spans manualmente para añadir lógica de aplicación personalizada. Más importante aún, puedes enriquecer los spans creados de forma automática o manual con atributos personalizados (también conocidos como etiquetas o metadatos). Estos atributos pueden incluir datos específicos del negocio, cálculos intermedios o cualquier contexto que pueda resultar útil para la depuración o el análisis, como `user_id`, `session_id` o `model_version`.

Ejemplo de creación manual de trazas y spans con el [SDK de Langfuse para Python](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Evaluación de agentes

La observabilidad nos proporciona métricas, pero la evaluación es el proceso de analizar esos datos (y realizar pruebas) para determinar el rendimiento de un agente de IA y cómo se puede mejorar. En otras palabras, una vez que tienes esas trazas y métricas, ¿cómo las usas para evaluar al agente y tomar decisiones? 

La evaluación periódica es importante porque los agentes de IA suelen ser no deterministas y pueden evolucionar (mediante actualizaciones o cambios en el comportamiento del modelo); sin evaluación, no sabrías si tu "agente inteligente" está haciendo bien su trabajo o si su rendimiento ha empeorado.

Hay dos categorías de evaluaciones para los agentes de IA: **evaluación en línea** y **evaluación sin conexión**. Ambas son valiosas y se complementan. Normalmente comenzamos con la evaluación sin conexión, ya que es el paso mínimo necesario antes de implementar cualquier agente.

### Evaluación sin conexión

![Elementos de un conjunto de datos en Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Esto implica evaluar al agente en un entorno controlado, normalmente con conjuntos de datos de prueba, no con consultas de usuarios en directo. Se utilizan conjuntos de datos seleccionados en los que se conoce el resultado esperado o el comportamiento correcto, y luego se ejecuta el agente con ellos. 

Por ejemplo, si creaste un agente para resolver problemas matemáticos expresados en lenguaje natural, podrías tener un [conjunto de datos de prueba](https://huggingface.co/datasets/openai/gsm8k) con 100 problemas cuyas respuestas conoces. La evaluación sin conexión suele realizarse durante el desarrollo (y puede formar parte de las canalizaciones de CI/CD) para comprobar las mejoras o prevenir regresiones. Su ventaja es que **es repetible y permite obtener métricas de precisión claras, ya que se conocen los valores de referencia**. También puedes simular consultas de usuarios y medir las respuestas del agente frente a respuestas ideales, o usar métricas automatizadas como las descritas anteriormente. 

El principal desafío de la evaluación sin conexión es garantizar que el conjunto de datos de prueba sea exhaustivo y siga siendo pertinente: el agente podría funcionar bien con un conjunto de prueba fijo, pero encontrarse con consultas muy distintas en producción. Por lo tanto, debes mantener los conjuntos de prueba actualizados con nuevos casos límite y ejemplos que reflejen situaciones del mundo real​. Resulta útil combinar conjuntos pequeños de casos de "prueba rápida" con conjuntos de evaluación más grandes: los pequeños para comprobaciones rápidas y los grandes para obtener métricas de rendimiento más amplias​.

### Evaluación en línea 

![Resumen de métricas de observabilidad](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Esto se refiere a evaluar al agente en un entorno real y en directo, es decir, durante su uso efectivo en producción. La evaluación en línea implica supervisar continuamente el rendimiento del agente en interacciones reales con usuarios y analizar los resultados. 

Por ejemplo, podrías hacer un seguimiento de las tasas de éxito, las puntuaciones de satisfacción de los usuarios u otras métricas del tráfico en directo. La ventaja de la evaluación en línea es que **captura aspectos que quizá no anticipes en un entorno de laboratorio**: puedes observar la deriva del modelo a lo largo del tiempo (si la eficacia del agente disminuye al cambiar los patrones de entrada) y detectar consultas o situaciones inesperadas que no estaban en tus datos de prueba​. Proporciona una imagen fiel del comportamiento del agente en el mundo real. 

La evaluación en línea suele implicar la recopilación de comentarios implícitos y explícitos de los usuarios, como ya se explicó, y posiblemente la ejecución de pruebas en sombra o pruebas A/B (en las que una nueva versión del agente se ejecuta en paralelo para compararla con la anterior). El desafío es que puede resultar difícil obtener etiquetas o puntuaciones fiables para las interacciones en directo; es posible que dependas de los comentarios de los usuarios o de métricas posteriores (por ejemplo, si el usuario hizo clic en el resultado). 

### Combinar ambas

Las evaluaciones en línea y sin conexión no se excluyen mutuamente; son muy complementarias. Los conocimientos obtenidos de la supervisión en línea (por ejemplo, nuevos tipos de consultas de usuarios con los que el agente tiene un rendimiento deficiente) pueden utilizarse para ampliar y mejorar los conjuntos de datos de prueba sin conexión. A la inversa, los agentes que funcionan bien en las pruebas sin conexión pueden implementarse con mayor confianza y supervisarse en línea. 

De hecho, muchos equipos adoptan un ciclo: 

_evaluar sin conexión -> implementar -> supervisar en línea -> recopilar nuevos casos de error -> añadirlos al conjunto de datos sin conexión -> perfeccionar el agente -> repetir_.

## Problemas habituales

Al implementar agentes de IA en producción, puedes encontrarte con diversos desafíos. A continuación se presentan algunos problemas habituales y sus posibles soluciones:

| **Problema**    | **Posible solución**   |
| ------------- | ------------------ |
| El agente de IA no realiza las tareas de forma coherente | - Perfecciona la indicación que se proporciona al agente de IA; define claramente los objetivos.<br>- Determina si dividir las tareas en subtareas y gestionarlas con varios agentes puede ser útil. |
| El agente de IA entra en bucles continuos  | - Asegúrate de definir claramente las condiciones de finalización para que el agente sepa cuándo detener el proceso.<br>- Para tareas complejas que requieran razonamiento y planificación, utiliza un modelo más grande especializado en tareas de razonamiento. |
| Las llamadas del agente de IA a las herramientas no funcionan bien   | - Prueba y valida el resultado de la herramienta fuera del sistema del agente.<br>- Perfecciona los parámetros definidos, las indicaciones y los nombres de las herramientas.  |
| El sistema multiagente no funciona de forma coherente | - Perfecciona las indicaciones proporcionadas a cada agente para asegurarte de que sean específicas y distintas entre sí.<br>- Crea un sistema jerárquico que use un agente de "enrutamiento" o controlador para determinar cuál es el agente adecuado. |

Muchos de estos problemas se pueden identificar con mayor eficacia si se cuenta con observabilidad. Las trazas y métricas que mencionamos anteriormente ayudan a localizar exactamente en qué parte del flujo de trabajo del agente surgen los problemas, lo que hace que la depuración y la optimización sean mucho más eficientes.

## Gestión de costos

Estas son algunas estrategias para gestionar los costos de implementar agentes de IA en producción:

**Uso de modelos más pequeños:** Los modelos de lenguaje pequeños (SLM) pueden funcionar bien en ciertos casos de uso agénticos y reducirán significativamente los costos. Como se mencionó anteriormente, crear un sistema de evaluación para determinar y comparar el rendimiento con respecto a modelos más grandes es la mejor manera de entender qué tan bien funcionará un SLM en tu caso de uso. Considera usar SLM para tareas más sencillas, como la clasificación de intenciones o la extracción de parámetros, y reservar los modelos más grandes para el razonamiento complejo.

**Uso de un modelo enrutador:** Una estrategia similar consiste en usar una diversidad de modelos y tamaños. Puedes usar un LLM/SLM o una función sin servidor para enrutar las solicitudes según su complejidad a los modelos más adecuados. Esto también ayudará a reducir los costos y, al mismo tiempo, garantizará el rendimiento en las tareas adecuadas. Por ejemplo, enruta las consultas sencillas a modelos más pequeños y rápidos, y usa los modelos grandes y costosos solo para tareas de razonamiento complejo.

**Almacenamiento en caché de respuestas:** Identificar solicitudes y tareas comunes y proporcionar las respuestas antes de que pasen por tu sistema agéntico es una buena manera de reducir el volumen de solicitudes similares. Incluso puedes implementar un flujo para identificar qué tan similar es una solicitud a las que tienes en caché mediante modelos de IA más básicos. Esta estrategia puede reducir significativamente los costos de las preguntas frecuentes o los flujos de trabajo comunes.

## Veamos cómo funciona en la práctica

Para ejecutar el [cuaderno de evaluación de Foundry](./code_samples/10-python-agent-framework.ipynb), completa la [configuración del curso](../00-course-setup/README.md#verify-your-setup). Su evaluador usa la misma implementación del modelo y no requiere un servicio de telemetría externo.

En el [cuaderno de ejemplo de esta sección](./code_samples/10-expense_claim-demo.ipynb), veremos ejemplos de cómo podemos usar herramientas de observabilidad para supervisar y evaluar nuestro agente.


### ¿Tienes más preguntas sobre los agentes de IA en producción?

Únete al [Discord de Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conocer a otros estudiantes, asistir a sesiones de consulta y obtener respuestas a tus preguntas sobre agentes de IA.

## Lección anterior

[Patrón de diseño de metacognición](../09-metacognition/README.md)

## Lección siguiente

[Protocolos agénticos](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->