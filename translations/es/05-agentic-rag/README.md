[![RAG agéntico](../../../translated_images/es/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Haz clic en la imagen de arriba para ver el video de esta lección)_

# RAG agéntico

Esta lección ofrece una descripción general completa de la generación aumentada por recuperación agéntica (RAG agéntico), un paradigma emergente de IA en el que los modelos de lenguaje grandes (LLM) planifican sus siguientes pasos de forma autónoma mientras obtienen información de fuentes externas. A diferencia de los patrones estáticos de recuperación y lectura, el RAG agéntico implica llamadas iterativas al LLM, intercaladas con llamadas a herramientas o funciones y salidas estructuradas. El sistema evalúa los resultados, refina las consultas, invoca herramientas adicionales si es necesario y continúa este ciclo hasta obtener una solución satisfactoria.

## Introducción

Para el [cuaderno de Python](./code_samples/05-python-agent-framework.ipynb), completa la [configuración del cuaderno de Foundry](../00-course-setup/README.md#verify-your-setup). Su base de conocimientos está en memoria: no se necesita ningún servicio, índice ni clave de Azure AI Search.

En esta lección se tratarán los siguientes temas

- **Comprender el RAG agéntico:**  Aprender sobre el paradigma emergente de IA en el que los modelos de lenguaje grandes (LLM) planifican sus siguientes pasos de forma autónoma mientras obtienen información de fuentes de datos externas.
- **Comprender el estilo iterativo de creador-verificador:** Entender el ciclo de llamadas iterativas al LLM, intercaladas con llamadas a herramientas o funciones y salidas estructuradas, diseñado para mejorar la precisión y manejar consultas mal formadas.
- **Explorar aplicaciones prácticas:** Identificar situaciones en las que destaca el RAG agéntico, como entornos donde prima la precisión, interacciones complejas con bases de datos y flujos de trabajo prolongados.

## Objetivos de aprendizaje

Al completar esta lección, sabrás cómo/comprender:

- **Comprender el RAG agéntico:** Aprender sobre el paradigma emergente de IA en el que los modelos de lenguaje grandes (LLM) planifican sus siguientes pasos de forma autónoma mientras obtienen información de fuentes de datos externas.
- **Estilo iterativo de creador-verificador:** Comprender el concepto de un ciclo de llamadas iterativas al LLM, intercaladas con llamadas a herramientas o funciones y salidas estructuradas, diseñado para mejorar la precisión y manejar consultas mal formadas.
- **Asumir el proceso de razonamiento:** Comprender la capacidad del sistema para asumir su proceso de razonamiento y tomar decisiones sobre cómo abordar los problemas sin depender de rutas predefinidas.
- **Flujo de trabajo:** Entender cómo un modelo agéntico decide de forma independiente recuperar informes sobre tendencias del mercado, identificar datos de la competencia, correlacionar métricas internas de ventas, sintetizar los hallazgos y evaluar la estrategia.
- **Bucles iterativos, integración de herramientas y memoria:** Aprender sobre la dependencia del sistema de un patrón de interacción en bucle, que mantiene el estado y la memoria entre pasos para evitar ciclos repetitivos y tomar decisiones fundamentadas.
- **Gestión de modos de fallo y autocorrección:** Explorar los sólidos mecanismos de autocorrección del sistema, incluidos la iteración y las nuevas consultas, el uso de herramientas de diagnóstico y la derivación a supervisión humana.
- **Límites de la agencia:** Comprender las limitaciones del RAG agéntico, centrándose en la autonomía específica del dominio, la dependencia de la infraestructura y el respeto de las barreras de seguridad.
- **Casos de uso prácticos y valor:** Identificar situaciones en las que destaca el RAG agéntico, como entornos donde prima la precisión, interacciones complejas con bases de datos y flujos de trabajo prolongados.
- **Gobernanza, transparencia y confianza:** Aprender sobre la importancia de la gobernanza y la transparencia, incluido el razonamiento explicable, el control de sesgos y la supervisión humana.

## ¿Qué es el RAG agéntico?

Generación aumentada por recuperación agéntica (RAG agéntico) es un paradigma emergente de IA en el que los modelos de lenguaje grandes (LLM) planifican sus siguientes pasos de forma autónoma mientras obtienen información de fuentes externas. A diferencia de los patrones estáticos de recuperación y lectura, el RAG agéntico implica llamadas iterativas al LLM, intercaladas con llamadas a herramientas o funciones y salidas estructuradas. El sistema evalúa los resultados, refina las consultas, invoca herramientas adicionales si es necesario y continúa este ciclo hasta obtener una solución satisfactoria. Este estilo iterativo de «creador-verificador» mejora la precisión, maneja consultas mal formadas y garantiza resultados de alta calidad.

El sistema asume activamente su proceso de razonamiento, reescribe las consultas fallidas, elige distintos métodos de recuperación e integra varias herramientas —como la búsqueda vectorial en Azure AI Search, bases de datos SQL o API personalizadas— antes de finalizar su respuesta. La característica distintiva de un sistema agéntico es su capacidad para asumir su proceso de razonamiento. Las implementaciones tradicionales de RAG dependen de rutas predefinidas, pero un sistema agéntico determina de forma autónoma la secuencia de pasos según la calidad de la información que encuentra.

## Definición de la generación aumentada por recuperación agéntica (RAG agéntico)

Generación aumentada por recuperación agéntica (RAG agéntico) es un paradigma emergente en el desarrollo de IA en el que los LLM no solo obtienen información de fuentes de datos externas, sino que también planifican sus siguientes pasos de forma autónoma. A diferencia de los patrones estáticos de recuperación y lectura o de las secuencias de instrucciones cuidadosamente diseñadas, el RAG agéntico implica un ciclo de llamadas iterativas al LLM, intercaladas con llamadas a herramientas o funciones y salidas estructuradas. En cada turno, el sistema evalúa los resultados obtenidos, decide si debe refinar sus consultas, invoca herramientas adicionales si es necesario y continúa este ciclo hasta lograr una solución satisfactoria.

Este estilo iterativo de operación de «creador-verificador» está diseñado para mejorar la precisión y manejar consultas mal formadas a bases de datos estructuradas (p. ej., NL2SQL), además de garantizar resultados equilibrados y de alta calidad. En lugar de depender únicamente de cadenas de instrucciones cuidadosamente diseñadas, el sistema asume activamente su proceso de razonamiento. Puede reescribir las consultas que fallan, elegir distintos métodos de recuperación e integrar varias herramientas —como la búsqueda vectorial en Azure AI Search, bases de datos SQL o API personalizadas— antes de finalizar su respuesta. Esto elimina la necesidad de marcos de orquestación excesivamente complejos. En su lugar, un ciclo relativamente sencillo de «llamada al LLM → uso de herramienta → llamada al LLM → …» puede producir resultados sofisticados y bien fundamentados.

![Ciclo principal del RAG agéntico](../../../translated_images/es/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Asumir el proceso de razonamiento

La característica distintiva que hace que un sistema sea «agéntico» es su capacidad para asumir su proceso de razonamiento. Las implementaciones tradicionales de RAG suelen depender de que las personas definan de antemano una ruta para el modelo: una cadena de pensamiento que indique qué recuperar y cuándo.
Pero, cuando un sistema es verdaderamente agéntico, decide internamente cómo abordar el problema. No se limita a ejecutar un guion; determina de forma autónoma la secuencia de pasos según la calidad de la información que encuentra.
Por ejemplo, si se le pide que cree una estrategia para el lanzamiento de un producto, no depende únicamente de una instrucción que especifique todo el flujo de trabajo de investigación y toma de decisiones. En cambio, el modelo agéntico decide de forma independiente:

1. Recuperar informes actuales sobre tendencias del mercado mediante Bing Web Grounding
2. Identificar datos pertinentes de la competencia mediante Azure AI Search.
3.	Correlacionar métricas históricas de ventas internas mediante Azure SQL Database.
4. Sintetizar los hallazgos en una estrategia coherente orquestada mediante Azure OpenAI Service.
5.	Evaluar la estrategia para detectar lagunas o incoherencias y, si es necesario, iniciar otra ronda de recuperación.
Todos estos pasos —refinar consultas, elegir fuentes e iterar hasta quedar «satisfecho» con la respuesta— los decide el modelo, no una persona mediante un guion predefinido.

## Bucles iterativos, integración de herramientas y memoria

![Arquitectura de integración de herramientas](../../../translated_images/es/tool-integration.0f569710b5c17c10.webp)

Un sistema agéntico se basa en un patrón de interacción en bucle:

- **Llamada inicial:** El objetivo del usuario (es decir, la instrucción del usuario) se presenta al LLM.
- **Invocación de herramientas:** Si el modelo detecta que falta información o que las instrucciones son ambiguas, selecciona una herramienta o un método de recuperación —como una consulta a una base de datos vectorial (p. ej., búsqueda híbrida de Azure AI Search sobre datos privados) o una llamada SQL estructurada— para reunir más contexto.
- **Evaluación y refinamiento:** Después de revisar los datos devueltos, el modelo decide si la información es suficiente. Si no lo es, refina la consulta, prueba otra herramienta o ajusta su enfoque.
- **Repetir hasta quedar satisfecho:** Este ciclo continúa hasta que el modelo determina que tiene suficiente claridad y evidencia para ofrecer una respuesta final bien fundamentada.
- **Memoria y estado:** Como el sistema mantiene el estado y la memoria entre pasos, puede recordar los intentos anteriores y sus resultados, evitar ciclos repetitivos y tomar decisiones más fundamentadas a medida que avanza.

Con el tiempo, esto genera una sensación de comprensión progresiva, que permite al modelo abordar tareas complejas de varios pasos sin necesidad de que una persona intervenga constantemente o reformule la instrucción.

## Gestión de modos de fallo y autocorrección

La autonomía del RAG agéntico también incluye sólidos mecanismos de autocorrección. Cuando el sistema llega a un callejón sin salida —por ejemplo, al recuperar documentos irrelevantes o encontrar consultas mal formadas— puede:

- **Iterar y volver a consultar:** En lugar de devolver respuestas de poco valor, el modelo prueba nuevas estrategias de búsqueda, reescribe consultas a bases de datos o examina conjuntos de datos alternativos.
- **Usar herramientas de diagnóstico:** El sistema puede invocar funciones adicionales diseñadas para ayudar a depurar sus pasos de razonamiento o confirmar la precisión de los datos recuperados. Herramientas como Azure AI Tracing serán importantes para permitir una observabilidad y supervisión sólidas.
- **Recurrir a la supervisión humana:** En situaciones de alto riesgo o ante fallos reiterados, el modelo podría señalar la incertidumbre y solicitar orientación humana. Una vez que la persona proporciona comentarios correctivos, el modelo puede incorporar esa lección en adelante.

Este enfoque iterativo y dinámico permite que el modelo mejore continuamente, de modo que no sea un sistema de una sola respuesta, sino uno que aprende de sus errores durante una sesión.

![Mecanismo de autocorrección](../../../translated_images/es/self-correction.da87f3783b7f174b.webp)

## Límites de la agencia

A pesar de su autonomía dentro de una tarea, el RAG agéntico no es análogo a la inteligencia artificial general. Sus capacidades «agénticas» se limitan a las herramientas, fuentes de datos y políticas proporcionadas por los desarrolladores humanos. No puede inventar sus propias herramientas ni salir de los límites del dominio establecidos. En cambio, destaca por orquestar dinámicamente los recursos disponibles.
Entre las diferencias clave con formas de IA más avanzadas se incluyen:

1. **Autonomía específica del dominio:** Los sistemas de RAG agéntico se centran en alcanzar objetivos definidos por el usuario dentro de un dominio conocido y emplean estrategias como reescribir consultas o seleccionar herramientas para mejorar los resultados.
2. **Dependencia de la infraestructura:** Las capacidades del sistema dependen de las herramientas y los datos que integran los desarrolladores. No puede superar estos límites sin intervención humana.
3. **Respeto de las barreras de seguridad:** Las directrices éticas, las normas de cumplimiento y las políticas empresariales siguen siendo muy importantes. La libertad del agente siempre está limitada por medidas de seguridad y mecanismos de supervisión (¿con suerte?)

## Casos de uso prácticos y valor

El RAG agéntico destaca en situaciones que requieren refinamiento iterativo y precisión:

1. **Entornos donde prima la precisión:** En verificaciones de cumplimiento, análisis normativos o investigaciones jurídicas, el modelo agéntico puede verificar repetidamente los hechos, consultar varias fuentes y reescribir consultas hasta producir una respuesta exhaustivamente comprobada.
2. **Interacciones complejas con bases de datos:** Al trabajar con datos estructurados cuyas consultas suelen fallar o requieren ajustes, el sistema puede refinar sus consultas de forma autónoma mediante Azure SQL o Microsoft Fabric OneLake, garantizando que la recuperación final se ajuste a la intención del usuario.
3. **Flujos de trabajo prolongados:** Las sesiones más largas pueden evolucionar a medida que surge nueva información. El RAG agéntico puede incorporar datos continuamente y cambiar de estrategia a medida que aprende más sobre el área problemática.

## Gobernanza, transparencia y confianza

A medida que estos sistemas se vuelven más autónomos en su razonamiento, la gobernanza y la transparencia son fundamentales:

- **Razonamiento explicable:** El modelo puede proporcionar un registro de auditoría de las consultas que realizó, las fuentes que consultó y los pasos de razonamiento que siguió para llegar a su conclusión. Herramientas como Azure AI Content Safety y Azure AI Tracing / GenAIOps pueden ayudar a mantener la transparencia y mitigar los riesgos.
- **Control de sesgos y recuperación equilibrada:** Los desarrolladores pueden ajustar las estrategias de recuperación para garantizar que se tengan en cuenta fuentes de datos equilibradas y representativas, y auditar periódicamente los resultados para detectar sesgos o patrones distorsionados mediante modelos personalizados para organizaciones de ciencia de datos avanzada que usan Azure Machine Learning.
- **Supervisión humana y cumplimiento:** En tareas delicadas, la revisión humana sigue siendo fundamental. El RAG agéntico no sustituye el criterio humano en decisiones de alto riesgo, sino que lo complementa al ofrecer opciones más exhaustivamente verificadas.

Es fundamental contar con herramientas que proporcionen un registro claro de las acciones. Sin ellas, depurar un proceso de varios pasos puede resultar muy difícil. Consulta el siguiente ejemplo de Literal AI (la empresa detrás de Chainlit) de una ejecución de agente:

![Ejemplo de ejecución de agente](../../../translated_images/es/AgentRunExample.471a94bc40cbdc0c.webp)

## Conclusión

El RAG agéntico representa una evolución natural en la forma en que los sistemas de IA manejan tareas complejas e intensivas en datos. Al adoptar un patrón de interacción en bucle, seleccionar herramientas de forma autónoma y refinar consultas hasta lograr un resultado de alta calidad, el sistema va más allá de seguir instrucciones estáticas y se convierte en un agente de toma de decisiones más adaptable y consciente del contexto. Aunque sigue estando limitado por infraestructuras y directrices éticas definidas por personas, estas capacidades agénticas permiten interacciones de IA más ricas, dinámicas y, en última instancia, más útiles tanto para las empresas como para los usuarios finales.

### ¿Tienes más preguntas sobre el RAG agéntico?

Únete al [Discord de Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conocer a otros estudiantes, asistir a sesiones de consulta y obtener respuestas a tus preguntas sobre agentes de IA.

## Recursos adicionales

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Implementar la generación aumentada por recuperación (RAG) con Azure OpenAI Service: aprende a usar tus propios datos con Azure OpenAI Service. Este módulo de Microsoft Learn ofrece una guía completa para implementar RAG</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Evaluación y observabilidad en Microsoft Foundry</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Qué es el RAG agéntico | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">RAG agéntico: guía completa sobre la generación aumentada por recuperación basada en agentes: noticias sobre la generación RAG</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">RAG agéntico: potencia tu RAG con reformulación de consultas y consultas automáticas! Libro de recetas de IA de código abierto de Hugging Face</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Añadir capas agénticas al RAG</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">El futuro de los asistentes de conocimiento: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Cómo crear sistemas de RAG agéntico</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Usar Microsoft Foundry Agent Service para escalar tus agentes de IA</a>

### Artículos académicos

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: refinamiento iterativo con autoevaluación</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: agentes de lenguaje con aprendizaje por refuerzo verbal</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: los modelos de lenguaje de gran tamaño pueden autocorregirse mediante críticas interactivas con herramientas</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Generación aumentada por recuperación agéntica: una revisión del RAG agéntico</a>

## Probar este agente con una prueba de humo (Opcional)

Después de aprender a implementar agentes en [Lección 16](../16-deploying-scalable-agents/README.md), puedes hacer una prueba de humo de esta lección `TravelRAGAgent` —comprobando que sus respuestas se mantengan fundamentadas en la base de conocimiento— con [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Consulta [`tests/README.md`](../tests/README.md) para saber cómo ejecutarlo.

## Lección anterior

[Patrón de diseño de uso de herramientas](../04-tool-use/README.md)

## Lección siguiente

[Crear agentes de IA confiables](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->