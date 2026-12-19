# Uso de protocolos agénticos (MCP, A2A y NLWeb)

[![Protocolos agénticos](../../../translated_images/es/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Haz clic en la imagen de arriba para ver el video de esta lección)_

A medida que aumenta el uso de agentes de IA, también crece la necesidad de protocolos que garanticen la estandarización, la seguridad y el apoyo a la innovación abierta. En esta lección, veremos 3 protocolos que buscan satisfacer esta necesidad: el Model Context Protocol (MCP), Agent to Agent (A2A) y Natural Language Web (NLWeb).

## Introducción

En esta lección, veremos:

• Cómo **MCP** permite que los agentes de IA accedan a herramientas y datos externos para completar tareas de los usuarios.

• Cómo **A2A** permite la comunicación y la colaboración entre distintos agentes de IA.

• Cómo **NLWeb** incorpora interfaces de lenguaje natural en cualquier sitio web, lo que permite a los agentes de IA descubrir el contenido e interactuar con él.

## Objetivos de aprendizaje

• **Identificar** el propósito principal y las ventajas de MCP, A2A y NLWeb en el contexto de los agentes de IA.

• **Explicar** cómo cada protocolo facilita la comunicación y la interacción entre los LLM, las herramientas y otros agentes.

• **Reconocer** las funciones específicas que desempeña cada protocolo en la creación de sistemas agénticos complejos.

## Model Context Protocol

El **Model Context Protocol (MCP)** es un estándar abierto que proporciona una forma estandarizada para que las aplicaciones ofrezcan contexto y herramientas a los LLM. Esto permite disponer de un «adaptador universal» para diferentes fuentes de datos y herramientas, a las que los agentes de IA pueden conectarse de forma coherente.

Veamos los componentes de MCP, sus ventajas frente al uso directo de API y un ejemplo de cómo los agentes de IA podrían usar un servidor MCP.

### Componentes principales de MCP

MCP funciona con una **arquitectura cliente-servidor** y sus componentes principales son:

• **Los hosts** son aplicaciones de LLM (por ejemplo, un editor de código como VSCode) que inician las conexiones con un servidor MCP.

• **Los clientes** son componentes de la aplicación host que mantienen conexiones individuales con los servidores.

• **Los servidores** son programas ligeros que exponen capacidades específicas.

El protocolo incluye tres primitivas principales, que son las capacidades de un servidor MCP:

• **Herramientas**: Son acciones o funciones específicas que un agente de IA puede invocar para realizar una tarea. Por ejemplo, un servicio meteorológico podría exponer una herramienta «obtener el clima», o un servidor de comercio electrónico podría exponer una herramienta «comprar producto». Los servidores MCP anuncian el nombre, la descripción y el esquema de entrada/y salida de cada herramienta en su lista de capacidades.

• **Recursos**: Son elementos de datos o documentos de solo lectura que un servidor MCP puede proporcionar y que los clientes pueden recuperar cuando los necesiten. Algunos ejemplos son el contenido de archivos, los registros de bases de datos o los archivos de registro. Los recursos pueden ser texto (como código o JSON) o binarios (como imágenes o PDF).

• **Indicaciones**: Son plantillas predefinidas que ofrecen sugerencias de indicaciones y permiten crear flujos de trabajo más complejos.

### Ventajas de MCP

MCP ofrece importantes ventajas para los agentes de IA:

• **Descubrimiento dinámico de herramientas**: Los agentes pueden recibir dinámicamente de un servidor una lista de las herramientas disponibles, junto con descripciones de sus funciones. Esto contrasta con las API tradicionales, que suelen requerir la codificación estática de las integraciones, por lo que cualquier cambio en una API obliga a actualizar el código. MCP ofrece un enfoque de «integrar una sola vez», que aporta una mayor adaptabilidad.

• **Interoperabilidad entre LLM**: MCP funciona con distintos LLM, lo que permite cambiar los modelos principales para evaluar cuál ofrece un mejor rendimiento.

• **Seguridad estandarizada**: MCP incluye un método de autenticación estándar, lo que facilita la escalabilidad al añadir acceso a otros servidores MCP. Esto es más sencillo que administrar distintas claves y tipos de autenticación para varias API tradicionales.

### Ejemplo de MCP

![Diagrama de MCP](../../../translated_images/es/mcp-diagram.e4ca1cbd551444a1.webp)

Imagina que un usuario quiere reservar un vuelo mediante un asistente de IA basado en MCP.

1. **Conexión**: El asistente de IA (el cliente MCP) se conecta a un servidor MCP proporcionado por una aerolínea.

2. **Descubrimiento de herramientas**: El cliente pregunta al servidor MCP de la aerolínea: «¿Qué herramientas tienes disponibles?». El servidor responde con herramientas como «buscar vuelos» y «reservar vuelos».

3. **Invocación de herramientas**: Luego le pides al asistente de IA: «Busca un vuelo de Portland a Honolulu». El asistente de IA, mediante su LLM, identifica que debe llamar a la herramienta «buscar vuelos» y pasa los parámetros pertinentes (origen, destino) al servidor MCP.

4. **Ejecución y respuesta**: El servidor MCP, que actúa como envoltorio, realiza la llamada a la API interna de reservas de la aerolínea. Luego recibe la información del vuelo (por ejemplo, datos JSON) y la envía de vuelta al asistente de IA.

5. **Interacción adicional**: El asistente de IA presenta las opciones de vuelo. Cuando seleccionas un vuelo, el asistente podría invocar la herramienta «reservar vuelo» en el mismo servidor MCP para completar la reserva.

## Protocolo de agente a agente (A2A)

Mientras que MCP se centra en conectar los LLM con herramientas, el protocolo **Agent-to-Agent (A2A) va un paso más allá** al permitir la comunicación y la colaboración entre distintos agentes de IA. A2A conecta agentes de IA de distintas organizaciones, entornos y pilas tecnológicas para completar una tarea compartida.

Examinaremos los componentes y las ventajas de A2A, además de un ejemplo de cómo podría aplicarse en nuestra aplicación de viajes.

El [cuaderno del agente de viajes](./code_samples/11-a2a-agent-framework.ipynb) intercambia mensajes entre agentes dentro de un proceso de Python. Utiliza la [configuración estándar del curso](../00-course-setup/README.md), no un cliente ni un servidor A2A.

Para conectarte a un agente A2A remoto, instala los [requisitos opcionales de A2A](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) en el mismo entorno. Desde la raíz del repositorio, ejecuta `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`. Esto instala el adaptador de vista previa de Microsoft `agent-framework-a2a` compatible y la biblioteca del `a2a-sdk` protocolo. Consulta [Conectarse a un agente A2A](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) para ver un ejemplo de cliente.

### Componentes principales de A2A

A2A se centra en permitir la comunicación entre agentes y en que colaboren para completar una subtarea del usuario. Cada componente del protocolo contribuye a ello:

#### Tarjeta del agente

Al igual que un servidor MCP comparte una lista de herramientas, una tarjeta del agente incluye:
- El nombre del agente.
- Una **descripción de las tareas generales** que realiza.
- Una **lista de habilidades específicas** con descripciones para ayudar a otros agentes (o incluso a los usuarios humanos) a entender cuándo y por qué querrían llamar a ese agente.
- La **URL del endpoint actual** del agente
- La **versión** y las **capacidades** del agente, como las respuestas en streaming y las notificaciones push.

#### Ejecutor del agente

El ejecutor del agente se encarga de **pasar el contexto del chat del usuario al agente remoto**, el agente remoto necesita este contexto para comprender la tarea que debe completar. En un servidor A2A, un agente usa su propio modelo de lenguaje grande (LLM) para analizar las solicitudes entrantes y ejecutar tareas con sus propias herramientas internas.

#### Artefacto

Una vez que un agente remoto ha completado la tarea solicitada, el resultado de su trabajo se crea como un artefacto. Un artefacto **contiene el resultado del trabajo del agente**, una **descripción de lo que se completó**, y el **contexto de texto** que se envía a través del protocolo. Una vez enviado el artefacto, se cierra la conexión con el agente remoto hasta que vuelva a necesitarse.

#### Cola de eventos

Este componente se utiliza para **gestionar actualizaciones y transmitir mensajes**. Es especialmente importante en los sistemas agénticos de producción para evitar que la conexión entre agentes se cierre antes de completar una tarea, sobre todo cuando la tarea puede tardar más tiempo.

### Ventajas de A2A

• **Colaboración mejorada**: Permite que agentes de distintos proveedores y plataformas interactúen, compartan contexto y colaboren, lo que facilita una automatización fluida entre sistemas que tradicionalmente no están conectados.

• **Flexibilidad en la selección de modelos**: Cada agente A2A puede decidir qué LLM utiliza para atender sus solicitudes, lo que permite optimizar o ajustar los modelos para cada agente, a diferencia de una única conexión con un LLM en algunos escenarios de MCP.

• **Autenticación integrada**: La autenticación está integrada directamente en el protocolo A2A, lo que proporciona un marco de seguridad robusto para las interacciones entre agentes.

### Ejemplo de A2A

![Diagrama de A2A](../../../translated_images/es/A2A-Diagram.8666928d648acc26.webp)

Ampliemos nuestro escenario de reserva de viajes, pero esta vez usando A2A.

1. **Solicitud del usuario a varios agentes**: Un usuario interactúa con un cliente A2A de un «Agente de viajes»/—quizá diciendo: «Reserva un viaje completo a Honolulu para la semana que viene, incluidos vuelos, hotel y coche de alquiler».

2. **Orquestación por parte del agente de viajes**: El agente de viajes recibe esta solicitud compleja. Utiliza su LLM para razonar sobre la tarea y determinar que debe interactuar con otros agentes especializados.

3. **Comunicación entre agentes**: A continuación, el agente de viajes usa el protocolo A2A para conectarse con agentes posteriores, como un «Agente de aerolínea», un «Agente de hotel» y un «Agente de alquiler de coches», creados por distintas empresas.

4. **Ejecución de tareas delegadas**: El agente de viajes envía tareas específicas a estos agentes especializados (por ejemplo, «Busca vuelos a Honolulu», «Reserva un hotel», «Alquila un coche»). Cada uno de estos agentes especializados, que ejecuta sus propios LLM y utiliza sus propias herramientas (que incluso podrían ser servidores MCP), realiza su parte específica de la reserva.

5. **Respuesta consolidada**: Una vez que todos los agentes posteriores completan sus tareas, el agente de viajes recopila los resultados (detalles del vuelo, confirmación del hotel y reserva del coche de alquiler) y envía al usuario una respuesta completa con formato de chat.

## Web en lenguaje natural (NLWeb)

Desde hace mucho tiempo, los sitios web son la principal forma de acceder a la información y los datos de Internet.

Veamos los distintos componentes de NLWeb, sus ventajas y un ejemplo de su funcionamiento a través de nuestra aplicación de viajes.

### Componentes de NLWeb

- **Aplicación NLWeb (Código del servicio principal)**: El sistema que procesa las preguntas en lenguaje natural. Conecta las distintas partes de la plataforma para generar respuestas. Puedes considerarlo el **motor que impulsa las funciones de lenguaje natural** de un sitio web.

- **Protocolo NLWeb**: Es un **conjunto básico de reglas para la interacción en lenguaje natural** con un sitio web. Devuelve respuestas en formato JSON (a menudo con Schema.org). Su propósito es crear una base sencilla para la «Web de IA», del mismo modo que HTML hizo posible compartir documentos en línea.

- **Servidor MCP (Endpoint de Model Context Protocol)**: Cada implementación de NLWeb también funciona como un **servidor MCP**. Esto significa que puede **compartir herramientas (como un método «ask») y datos** con otros sistemas de IA. En la práctica, esto permite que los agentes de IA usen el contenido y las funciones del sitio web, lo que hace que el sitio forme parte del «ecosistema de agentes» más amplio.

- **Modelos de embeddings**: Estos modelos se utilizan para **convertir el contenido del sitio web en representaciones numéricas llamadas vectores** (embeddings). Estos vectores capturan el significado de forma que los ordenadores puedan compararlos y buscarlos. Se almacenan en una base de datos especial y los usuarios pueden elegir qué modelo de embeddings quieren usar.

- **Base de datos vectorial (Mecanismo de recuperación)**: Esta base de datos **almacena los embeddings del contenido del sitio web**. Cuando alguien hace una pregunta, NLWeb consulta la base de datos vectorial para encontrar rápidamente la información más pertinente. Ofrece una lista rápida de posibles respuestas, ordenadas por similitud. NLWeb funciona con distintos sistemas de almacenamiento vectorial, como Qdrant, Snowflake, Milvus, Azure AI Search y Elasticsearch.

### NLWeb en acción

![NLWeb](../../../translated_images/es/nlweb-diagram.c1e2390b310e5fe4.webp)

Volvamos a nuestro sitio web de reservas de viajes, pero esta vez está basado en NLWeb.

1. **Ingesta de datos**: Los catálogos de productos existentes del sitio web de viajes (por ejemplo, listados de vuelos, descripciones de hoteles y paquetes turísticos) se formatean con Schema.org o se cargan mediante fuentes RSS. Las herramientas de NLWeb ingieren estos datos estructurados, crean embeddings y los almacenan en una base de datos vectorial local o remota.

2. **Consulta en lenguaje natural (Persona)**: Un usuario visita el sitio web y, en lugar de navegar por los menús, escribe en una interfaz de chat: «Busca un hotel en Honolulu ideal para familias, con piscina, para la semana que viene».

3. **Procesamiento de NLWeb**: La aplicación NLWeb recibe esta consulta. La envía a un LLM para que la interprete y, al mismo tiempo, busca en su base de datos vectorial listados de hoteles pertinentes.

4. **Resultados precisos**: El LLM ayuda a interpretar los resultados de búsqueda de la base de datos, identificar las mejores coincidencias según los criterios «ideal para familias», «piscina» y «Honolulu», y luego redactar una respuesta en lenguaje natural. Y lo que es fundamental: la respuesta hace referencia a hoteles reales del catálogo del sitio web, sin inventar información.

5. **Interacción con agentes de IA**: Como NLWeb funciona como servidor MCP, un agente externo de viajes con IA también podría conectarse a la instancia de NLWeb de este sitio web. Luego, el agente de IA podría usar el `ask` método MCP para consultar directamente el sitio web: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. La instancia de NLWeb procesaría la consulta usando su base de datos de información sobre restaurantes (si se hubiera cargado), y devolvería una respuesta estructurada en JSON.

### ¿Tienes más preguntas sobre MCP/A2A/o NLWeb?

Únete al [Discord de Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conocer a otros estudiantes, asistir a horas de consulta y obtener respuestas a tus preguntas sobre agentes de IA.

## Recursos

- [MCP para principiantes](https://aka.ms/mcp-for-beginners)  
- [Herramientas MCP de Agent Framework](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Migrar a MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [Repositorio de NLWeb](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## Lección anterior

[Agentes de IA en producción](../10-ai-agents-production/README.md)

## Lección siguiente

[Ingeniería de contexto para agentes de IA](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->