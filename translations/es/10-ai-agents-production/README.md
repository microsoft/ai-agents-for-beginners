# Agentes de IA en producción: observabilidad y evaluación

[![Agentes de IA en producción](../../../translated_images/es/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

A medida que los agentes de IA pasan de ser prototipos experimentales a aplicaciones del mundo real, se vuelve importante poder comprender su comportamiento, supervisar su rendimiento y evaluar sistemáticamente sus resultados.

## Objetivos de aprendizaje

Al completar esta lección, sabrás cómo/comprender:
- Conceptos básicos de observabilidad y evaluación de agentes
- Técnicas para mejorar el rendimiento, los costos y la eficacia de los agentes
- Qué evaluar en tus agentes de IA y cómo hacerlo sistemáticamente
- Cómo controlar los costos al implementar agentes de IA en producción
- Cómo instrumentar agentes creados con Microsoft Agent Framework

El objetivo es dotarte de los conocimientos necesarios para transformar tus agentes de «caja negra» en sistemas transparentes, manejables y confiables.

_**Nota:** Es importante implementar agentes de IA seguros y confiables. Consulta también la lección [Creación de agentes de IA confiables](../06-building-trustworthy-agents/README.md) .._

## Trazas y spans

Las herramientas de observabilidad, como [Langfuse](https://langfuse.com/) o [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) suelen representar las ejecuciones de los agentes como trazas y spans.

- **Traza** representa una tarea completa del agente, de principio a fin (como atender una consulta de un usuario).
- **Los spans** son pasos individuales dentro de la traza (como llamar a un modelo de lenguaje o recuperar datos).

![Árbol de trazas en Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Sin observabilidad, un agente de IA puede parecer una «caja negra»: su estado interno y su razonamiento son opacos, lo que dificulta diagnosticar problemas u optimizar el rendimiento. Con la observabilidad, los agentes se convierten en «cajas de cristal» que ofrecen la transparencia esencial para generar confianza y garantizar que funcionen según lo previsto. 

## Por qué es importante la observabilidad en entornos de producción

La transición de los agentes de IA a entornos de producción introduce nuevos desafíos y requisitos. La observabilidad ya no es algo «deseable», sino una capacidad fundamental:

*   **Depuración y análisis de la causa raíz**: Cuando un agente falla o genera un resultado inesperado, las herramientas de observabilidad proporcionan las trazas necesarias para localizar el origen del error. Esto es especialmente importante en agentes complejos que pueden implicar varias llamadas a LLM, interacciones con herramientas y lógica condicional.
*   **Gestión de la latencia y los costos**: Los agentes de IA suelen depender de LLM y otras API externas que cobran por token o por llamada. La observabilidad permite hacer un seguimiento preciso de estas llamadas y ayuda a identificar operaciones excesivamente lentas o costosas. Así, los equipos pueden optimizar las instrucciones, seleccionar modelos más eficientes o rediseñar los flujos de trabajo para gestionar los costos operativos y ofrecer una buena experiencia de usuario.
*   **Confianza, seguridad y cumplimiento**: En muchas aplicaciones, es importante asegurarse de que los agentes se comporten de manera segura y ética. La observabilidad proporciona un registro de auditoría de las acciones y decisiones del agente. Esto puede servir para detectar y mitigar problemas como la inyección de instrucciones, la generación de contenido dañino o el manejo inadecuado de información de identificación personal (PII). Por ejemplo, puedes revisar las trazas para entender por qué un agente dio una respuesta determinada o utilizó una herramienta específica.
*   **Ciclos de mejora continua**: Los datos de observabilidad son la base de un proceso de desarrollo iterativo. Al supervisar el rendimiento de los agentes en el mundo real, los equipos pueden identificar áreas de mejora, recopilar datos para ajustar los modelos y validar el impacto de los cambios. Esto crea un ciclo de retroalimentación en el que los hallazgos de las evaluaciones en línea en producción orientan la experimentación y el perfeccionamiento sin conexión, lo que mejora progresivamente el rendimiento del agente.

## Métricas clave que se deben seguir

Para supervisar y comprender el comportamiento de los agentes, se deben seguir diversas métricas y señales. Aunque las métricas específicas pueden variar según el propósito del agente, algunas son importantes en todos los casos.

Estas son algunas de las métricas más comunes que supervisan las herramientas de observabilidad:

**Latencia:** ¿Con qué rapidez responde el agente? Los tiempos de espera prolongados afectan negativamente la experiencia del usuario. Debes medir la latencia de las tareas y de los pasos individuales mediante el seguimiento de las ejecuciones del agente. Por ejemplo, un agente que tarda 20 segundos en completar todas las llamadas a modelos podría acelerarse utilizando un modelo más rápido o ejecutando las llamadas a modelos en paralelo.

**Costos:** ¿Cuál es el costo por ejecución del agente? Los agentes de IA dependen de llamadas a LLM que se facturan por token o de API externas. El uso frecuente de herramientas o de varias instrucciones puede aumentar rápidamente los costos. Por ejemplo, si un agente llama a un LLM cinco veces para lograr una mejora marginal de calidad, debes evaluar si el costo se justifica o si podrías reducir el número de llamadas o utilizar un modelo más económico. La supervisión en tiempo real también puede ayudar a detectar aumentos inesperados (por ejemplo, errores que provoquen bucles excesivos de llamadas a la API).

**Errores en las solicitudes:** ¿Cuántas solicitudes no pudo completar el agente? Esto puede incluir errores de API o llamadas fallidas a herramientas. Para que tu agente sea más resistente a estos problemas en producción, puedes configurar mecanismos alternativos o reintentos. Por ejemplo, si el proveedor A de LLM deja de funcionar, puedes cambiar al proveedor B como respaldo.

**Comentarios de los usuarios:** Recopilar evaluaciones directas de los usuarios proporciona información valiosa. Estas pueden incluir calificaciones explícitas (👍 pulgar arriba/👎 pulgar abajo, ⭐ de 1 a 5 estrellas) o comentarios por escrito. Los comentarios negativos constantes deberían alertarte, ya que indican que el agente no está funcionando según lo previsto. 

**Comentarios implícitos de los usuarios:** El comportamiento de los usuarios proporciona comentarios indirectos, incluso sin calificaciones explícitas. Esto puede incluir reformular una pregunta de inmediato, repetir consultas o hacer clic en un botón para reintentar. Por ejemplo, si observas que los usuarios hacen repetidamente la misma pregunta, es señal de que el agente no está funcionando según lo previsto.

**Precisión:** ¿Con qué frecuencia genera el agente resultados correctos o deseables? La definición de precisión varía (por ejemplo, corrección en la resolución de problemas, precisión en la recuperación de información o satisfacción del usuario). El primer paso es definir qué significa el éxito para tu agente. Puedes hacer un seguimiento de la precisión mediante comprobaciones automatizadas, puntuaciones de evaluación o etiquetas de finalización de tareas. Por ejemplo, marcando las trazas como «completadas» o «fallidas». 

**Métricas de evaluación automatizada:** También puedes configurar evaluaciones automatizadas. Por ejemplo, puedes usar un LLM para calificar el resultado del agente, por ejemplo, para determinar si es útil y preciso. También hay varias bibliotecas de código abierto que permiten calificar distintos aspectos del agente. Por ejemplo, [RAGAS](https://docs.ragas.io/) para agentes RAG o [LLM Guard](https://github.com/protectai/llm-guard) para detectar lenguaje dañino o inyección de instrucciones. 

En la práctica, una combinación de estas métricas ofrece la mejor cobertura del estado de un agente de IA. En este capítulo, el [cuaderno de ejemplo](./code_samples/10-expense_claim-demo.ipynb)te mostraremos cómo se ven estas métricas en ejemplos reales, pero primero aprenderemos cómo es un flujo de trabajo de evaluación típico.

## Instrumenta tu agente

Para recopilar datos de seguimiento, tendrás que instrumentar tu código. El objetivo es instrumentar el código del agente para que emita trazas y métricas que una plataforma de observabilidad pueda capturar, procesar y visualizar.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) se ha convertido en un estándar del sector para la observabilidad de LLM. Proporciona un conjunto de API, SDK y herramientas para generar, recopilar y exportar datos de telemetría. 

Existen muchas bibliotecas de instrumentación que envuelven marcos de trabajo de agentes existentes y facilitan la exportación de spans de OpenTelemetry a una herramienta de observabilidad. Microsoft Agent Framework se integra de forma nativa con OpenTelemetry. A continuación, se muestra un ejemplo de cómo instrumentar un agente de MAF:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

El [cuaderno de ejemplo](./code_samples/10-expense_claim-demo.ipynb) de este capítulo mostrará cómo instrumentar tu agente de MAF.

**Creación manual de spans:** Aunque las bibliotecas de instrumentación proporcionan una buena base, a menudo se necesita información más detallada o personalizada. Puedes crear spans manualmente para añadir lógica de aplicación personalizada. Y lo que es más importante, puedes enriquecer los spans creados de forma automática o manual con atributos personalizados (también conocidos como etiquetas o metadatos). Estos atributos pueden incluir datos específicos del negocio, cálculos intermedios o cualquier contexto que pueda ser útil para la depuración o el análisis, como `user_id`, `session_id`, o `model_version`.

Ejemplo de creación manual de trazas y spans con el [SDK de Python de Langfuse](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Evaluación de agentes

La observabilidad nos proporciona métricas, pero la evaluación consiste en analizar esos datos (y realizar pruebas) para determinar el rendimiento de un agente de IA y cómo se puede mejorar. En otras palabras, una vez que tienes esas trazas y métricas, ¿cómo las utilizas para evaluar al agente y tomar decisiones? 

La evaluación periódica es importante porque los agentes de IA suelen ser no deterministas y pueden evolucionar (con las actualizaciones o la deriva del comportamiento del modelo) ; sin evaluación, no sabrías si tu «agente inteligente» está haciendo bien su trabajo o si su rendimiento ha empeorado.

Hay dos categorías de evaluación para los agentes de IA: **evaluación en línea** y **evaluación sin conexión**. Ambas son valiosas y se complementan. Normalmente empezamos con la evaluación sin conexión, ya que es el paso mínimo necesario antes de implementar cualquier agente.

### Evaluación sin conexión

![Elementos del conjunto de datos en Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Consiste en evaluar al agente en un entorno controlado, normalmente mediante conjuntos de datos de prueba, no con consultas de usuarios en directo. Se utilizan conjuntos de datos seleccionados para los que se conocen los resultados esperados o el comportamiento correcto, y se ejecuta el agente con esos datos. 

Por ejemplo, si creaste un agente para resolver problemas matemáticos en forma de texto, podrías tener un [conjunto de datos de prueba](https://huggingface.co/datasets/openai/gsm8k) con 100 problemas cuyas respuestas se conocen. La evaluación sin conexión suele realizarse durante el desarrollo (y puede formar parte de las canalizaciones de CI/y CD) para comprobar las mejoras o evitar regresiones. La ventaja es que es **repetible y permite obtener métricas de precisión claras, ya que se conocen los resultados correctos**. También puedes simular consultas de usuarios y comparar las respuestas del agente con las respuestas ideales, o utilizar métricas automatizadas como las descritas anteriormente. 

El principal desafío de la evaluación sin conexión es asegurarse de que el conjunto de datos de prueba sea exhaustivo y siga siendo pertinente: el agente podría funcionar bien con un conjunto de prueba fijo, pero encontrarse en producción con consultas muy distintas. Por lo tanto, debes mantener los conjuntos de prueba actualizados con nuevos casos límite y ejemplos que reflejen situaciones del mundo real. Es útil combinar casos pequeños de «prueba rápida» con conjuntos de evaluación más grandes: los pequeños sirven para comprobaciones rápidas y los grandes, para obtener métricas de rendimiento más amplias.

### Evaluación en línea 

![Descripción general de las métricas de observabilidad](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Se refiere a evaluar al agente en un entorno real y en directo, es decir, durante su uso efectivo en producción. La evaluación en línea implica supervisar continuamente el rendimiento del agente en interacciones reales con los usuarios y analizar los resultados. 

Por ejemplo, podrías hacer un seguimiento de las tasas de éxito, las puntuaciones de satisfacción de los usuarios u otras métricas en el tráfico en directo. La ventaja de la evaluación en línea es que **captura aspectos que quizá no anticipes en un entorno de laboratorio** : puedes observar la deriva del modelo con el tiempo (si la eficacia del agente disminuye a medida que cambian los patrones de entrada) y detectar consultas o situaciones inesperadas que no estaban en tus datos de prueba. Ofrece una imagen real del comportamiento del agente en el mundo real. 

La evaluación en línea suele implicar recopilar comentarios implícitos y explícitos de los usuarios, como se ha explicado, y posiblemente realizar pruebas en paralelo o pruebas A/B (en las que una nueva versión del agente se ejecuta en paralelo para compararla con la anterior). El desafío es que puede resultar difícil obtener etiquetas o puntuaciones fiables para las interacciones en directo; quizá debas basarte en los comentarios de los usuarios o en métricas posteriores (como si el usuario hizo clic en el resultado). 

### Combinar ambas evaluaciones

Las evaluaciones en línea y sin conexión no son excluyentes, sino muy complementarias. Los hallazgos de la supervisión en línea (por ejemplo, nuevos tipos de consultas de usuarios con los que el agente tiene dificultades) pueden utilizarse para ampliar y mejorar los conjuntos de datos de prueba sin conexión. A la inversa, los agentes que funcionan bien en las pruebas sin conexión pueden implementarse con mayor confianza y supervisarse en línea. 

De hecho, muchos equipos adoptan un ciclo: 

_evaluar sin conexión -> implementar -> supervisar en línea -> recopilar nuevos casos de fallo -> añadirlos al conjunto de datos sin conexión -> perfeccionar el agente -> repetir_.

## Problemas habituales

Al implementar agentes de IA en producción, puedes encontrarte con diversos desafíos. Estos son algunos problemas habituales y sus posibles soluciones:

| **Problema**    | **Posible solución**   |
| ------------- | ------------------ |
| El agente de IA no realiza las tareas de manera consistente | - Perfecciona la instrucción que se le da al agente de IA; define claramente los objetivos.<br>- Identifica cuándo puede ser útil dividir las tareas en subtareas y asignarlas a varios agentes. |
| El agente de IA entra en bucles continuos  | - Asegúrate de definir claramente las condiciones de finalización para que el agente sepa cuándo detener el proceso.<br>- Para tareas complejas que requieren razonamiento y planificación, utiliza un modelo más grande, especializado en tareas de razonamiento. |
| Las llamadas del agente de IA a las herramientas no funcionan bien   | - Prueba y valida el resultado de la herramienta fuera del sistema del agente.<br>- Perfecciona los parámetros definidos, las instrucciones y los nombres de las herramientas.  |
| El sistema multiagente no funciona de manera consistente | - Perfecciona las instrucciones de cada agente para asegurarte de que sean específicas y distintas entre sí.<br>- Crea un sistema jerárquico con un agente de «enrutamiento» o controlador que determine cuál es el agente adecuado. |

Muchos de estos problemas pueden identificarse con mayor eficacia si se cuenta con observabilidad. Las trazas y métricas que hemos comentado anteriormente ayudan a localizar exactamente dónde se producen los problemas en el flujo de trabajo del agente, lo que hace que la depuración y la optimización sean mucho más eficientes.

## Gestión de costos

Estas son algunas estrategias para gestionar los costos de implementar agentes de IA en producción:

**Uso de modelos más pequeños:** Modelos de lenguaje pequeños (SLM) pueden funcionar bien en ciertos casos de uso agénticos y reducir significativamente los costos. Como se mencionó antes, crear un sistema de evaluación para determinar y comparar el rendimiento con respecto a modelos más grandes es la mejor manera de entender cómo funcionará un SLM en tu caso de uso. Considera usar SLM para tareas más sencillas, como la clasificación de intenciones o la extracción de parámetros, y reservar los modelos más grandes para el razonamiento complejo.

**Uso de un modelo enrutador:** Una estrategia similar consiste en usar una variedad de modelos y tamaños. Puedes usar un LLM/SLM o una función sin servidor para enrutar las solicitudes, según su complejidad, a los modelos que mejor se adapten. Esto también ayudará a reducir los costos y a garantizar el rendimiento adecuado en las tareas correspondientes. Por ejemplo, dirige las consultas sencillas a modelos más pequeños y rápidos, y usa modelos grandes y costosos solo para tareas de razonamiento complejo.

**Almacenamiento en caché de respuestas:** Identificar las solicitudes y tareas más frecuentes, y proporcionar las respuestas antes de que pasen por tu sistema agéntico, es una buena forma de reducir el volumen de solicitudes similares. Incluso puedes implementar un flujo para identificar cuánto se parece una solicitud a las solicitudes almacenadas en caché, usando modelos de IA más básicos. Esta estrategia puede reducir significativamente los costos de las preguntas frecuentes o los flujos de trabajo habituales.

## Veamos cómo funciona en la práctica

Para ejecutar el [cuaderno de evaluación de Foundry](./code_samples/10-python-agent-framework.ipynb), completa la [configuración del curso](../00-course-setup/README.md#verify-your-setup). Su evaluador usa la misma implementación del modelo y no requiere un servicio de telemetría externo.

En el [cuaderno de ejemplo de esta sección](./code_samples/10-expense_claim-demo.ipynb), veremos ejemplos de cómo podemos usar herramientas de observabilidad para supervisar y evaluar nuestro agente.


### ¿Tienes más preguntas sobre los agentes de IA en producción?

Únete al [Discord de Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conocer a otros estudiantes, asistir a sesiones de consulta y obtener respuestas a tus preguntas sobre los agentes de IA.

## ¿Listo para lanzar?

Ahora ya sabes cómo observar un agente con trazas, intervalos y métricas, y cómo evaluarlo sin conexión y en línea. Estas ideas se desarrollan en lecciones posteriores, incluida la lección 16 sobre la implementación a gran escala. Si buscas un curso independiente e integral que reúna las prácticas de producción en un solo agente, explora:

**[Creación de agentes de IA desde cero hasta producción](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** está diseñado para seguirse en orden con un solo ejemplo: un agente de incorporación de desarrolladores **Agente de incorporación de desarrolladores**. Acompaña a ese agente durante todo su ciclo de vida:

- **Diseña**, y luego **constrúyelo** con Microsoft Agent Framework.
- **Evalúalo** en Microsoft Foundry, aplicando las ideas de evaluación sin conexión y en línea de esta lección.
- **Impleméntalo** como agente alojado y prepáralo para producción: gobernanza, memoria, un conjunto de herramientas basado en MCP y A2A.

Aunque este curso presenta conceptos de producción en varias lecciones, Zero To Production los reúne en un recorrido integral con un solo agente.

## Lección anterior

[Patrón de diseño de metacognición](../09-metacognition/README.md)

## Lección siguiente

[Protocolos agénticos](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->