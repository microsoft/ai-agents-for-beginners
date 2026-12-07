# Creación de agentes de IA locales con Microsoft Foundry Local y Qwen

![Creación de agentes de IA locales](../../../translated_images/es/lesson-17-thumbnail.f86434c595a408fc.webp)

La lección anterior escaló los agentes *hacia arriba*, hasta la nube. Esta los trae *hacia abajo*, a una sola máquina. Al terminar, tendrás un asistente de ingeniería funcional que razona, usa herramientas, lee tus archivos y busca en tu documentación, **sin una sola llamada de inferencia a la nube.**

¿Por qué querrías eso? Tres motivos que aparecen constantemente en el trabajo de ingeniería real:

- **Privacidad.** El código y los documentos nunca salen de la máquina. Ningún prompt, fragmento ni dato de clientes cruza el límite de la red.
- **Coste.** La inferencia local no tiene coste por token. Puedes iterar todo el día por el precio de la electricidad.
- **Sin conexión.** En un avión, en una instalación segura o durante una interrupción del servicio, el agente sigue funcionando.

El inconveniente es que cambias un modelo de vanguardia en la nube por un **modelo de lenguaje pequeño (SLM)** que se ejecuta en tu CPU, GPU o NPU. Esta lección trata sobre cómo crear agentes que sean *buenos* dentro de esa limitación, en lugar de fingir que no existe.

## Introducción

Esta lección cubrirá:

- **Modelos de lenguaje pequeños (SLM)** — qué son, en qué destacan y en qué no.
- **Microsoft Foundry Local** — un entorno de ejecución que descarga y sirve modelos en el dispositivo mediante una **API compatible con OpenAI**.
- **Modelos Qwen con llamada a funciones** — SLM que generan llamadas a herramientas de forma fiable, lo que hace posibles los *agentes* locales (no solo el chat local).
- **Herramientas locales, RAG local y MCP local** — dotar al agente de capacidades sin la nube.
- **Patrones híbridos** — cuándo mantener las cosas en local y cuándo recurrir a la nube.

## Objetivos de aprendizaje

Al completar esta lección, sabrás cómo:

- Explicar las ventajas y desventajas de los SLM y elegir casos de uso adecuados para agentes locales.
- Ejecutar un modelo Qwen localmente con Foundry Local y conectarte a él mediante el endpoint compatible con OpenAI.
- Crear un agente con llamadas a herramientas que se ejecute completamente en tu estación de trabajo.
- Añadir RAG local sobre tus propios documentos mediante una base de datos vectorial local (Chroma).
- Conectar el agente a un servidor MCP local y razonar sobre diseños híbridos locales y en la nube.

## Requisitos previos

Esta lección supone que has completado las lecciones anteriores y que te sientes cómodo con:

- [Uso de herramientas](../04-tool-use/README.md) (Lección 4) y [RAG agéntico](../05-agentic-rag/README.md) (Lección 5).
- [Protocolos agénticos / MCP](../11-agentic-protocols/README.md) (Lección 11).
- [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lección 14).

También necesitarás:

- Una estación de trabajo para desarrolladores. **8 GB de RAM es un mínimo realista**; 16 GB o más es lo recomendable. Una GPU o NPU ayuda, pero no es obligatoria.
- **Microsoft Foundry Local** instalado (consulta la sección de configuración más abajo).
- Python 3.12+ y los paquetes del repositorio [`requirements.txt`](../../../requirements.txt), además de `foundry-local-sdk` (2.x), `openai` y `chromadb` para esta lección.

## Modelos de lenguaje pequeños: la herramienta adecuada para el trabajo local

Un modelo de vanguardia en la nube tiene cientos de miles de millones de parámetros y cuenta con un centro de datos. Un SLM tiene unos pocos miles de millones de parámetros y debe caber en la RAM de tu portátil. Esa diferencia establece expectativas claras.

**Los SLM son buenos para:**

- Tareas estructuradas y acotadas: clasificación, extracción y resumen de un documento conocido.
- **Llamadas a herramientas** — decidir qué función llamar y con qué argumentos.
- Iteraciones rápidas, económicas y privadas con tus propios datos.

**Los SLM son menos eficaces para:**

- Razonamiento abierto de varios pasos sobre un contexto amplio.
- Conocimiento general del mundo (han visto menos y olvidan más).

Por lo tanto, la estrategia ganadora para los agentes locales es: **deja que el SLM coordine y que las herramientas hagan el trabajo pesado.** El modelo no necesita *conocer* tu base de código: necesita saber cuándo llamar a `read_file` y `search_docs`. Eso aprovecha directamente las fortalezas de un SLM.

```mermaid
flowchart LR
    U[Developer] --> A[Local SLM Agent]
    A -->|decides which tool| T1[read_file]
    A -->|decides which tool| T2[search_docs RAG]
    A -->|decides which tool| T3[analyze_code]
    T1 --> A
    T2 --> A
    T3 --> A
    A --> R[Answer, fully on-device]
```

## Microsoft Foundry Local

**Microsoft Foundry Local** es un entorno de ejecución ligero que descarga, administra y sirve modelos completamente en tu máquina. Su característica más importante para nosotros es que expone un **endpoint HTTP compatible con OpenAI**, lo que significa que el SDK de OpenAI y el cliente OpenAI de Microsoft Agent Framework funcionan con él cambiando solo `base_url`. Todo lo que aprendiste sobre la creación de agentes se transfiere directamente; solo cambia el endpoint: de la nube a `localhost`.

Foundry Local también elige automáticamente la versión más adecuada de un modelo para tu hardware —una versión para CPU, CUDA/GPU o NPU—, así que no tienes que optimizar manualmente cada máquina.

### Configuración

Instala Foundry Local (consulta la [documentación](https://learn.microsoft.com/azure/foundry-local/get-started) para tu sistema operativo) y luego confirma que funciona:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Una vez que el servicio esté en ejecución, tendrás un endpoint local compatible con OpenAI (normalmente `http://localhost:PORT/v1`). El cuaderno usa `foundry-local-sdk` para descargar y cargar el modelo e iniciar el propio endpoint; luego obtiene la URL del SDK, así que no tienes que fijar el puerto en el código.

## Llamada a funciones de Qwen: por qué importa

Un agente solo es un agente si puede llamar a herramientas. Muchos SLM pueden chatear, pero generan llamadas a herramientas poco fiables y mal formadas. Los modelos **Qwen** están entrenados para llamar a funciones y generan estructuras de llamadas a herramientas bien formadas de manera consistente; eso es precisamente lo que convierte un modelo de chat local en un *agente* local.

El flujo es el ciclo estándar de llamadas a herramientas que ya conoces, solo que se ejecuta en el dispositivo:

```mermaid
sequenceDiagram
    participant U as User
    participant A as Qwen Agent (local)
    participant T as Local Tool
    U->>A: "What does auth.py do?"
    A->>A: Decide: call read_file
    A->>T: read_file("auth.py")
    T-->>A: file contents
    A->>A: Reason over contents
    A-->>U: Explanation
```

## RAG local

La búsqueda en la documentación es donde los agentes locales demuestran su utilidad. En lugar de esperar que el SLM haya memorizado la documentación de tu framework, insertas esa documentación en una **base de datos vectorial local** y permites que el agente recupere los fragmentos pertinentes cuando los necesite.

Usamos **Chroma**, un almacén vectorial integrado que se ejecuta dentro del proceso y no requiere administrar un servidor. La canalización es completamente local: modelo de incrustación local → vectores locales → recuperación local → SLM local.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Este es el mismo patrón de RAG agéntico de la Lección 5; el único cambio es que todos los componentes se ejecutan en tu máquina.

## Servidores MCP locales

[MCP](../11-agentic-protocols/README.md) es un protocolo de transporte, no un servicio en la nube. Un servidor MCP puede ejecutarse como proceso local en `stdio` y exponer herramientas al agente mediante el protocolo estándar. Esto te permite reutilizar el creciente ecosistema de servidores MCP —acceso al sistema de archivos, operaciones de git y consultas a bases de datos— completamente sin conexión.

La postura de seguridad es distinta a la de la nube, pero no inexistente: un servidor MCP local sigue ejecutándose con los permisos de tu usuario, así que limita lo que puede tocar (un directorio de proyecto, no toda tu carpeta personal) y trata sus resultados como datos de entrada que hay que validar.

## Patrones híbridos entre la nube y el entorno local

Priorizar lo local no significa que todo deba ser local. Los sistemas maduros enrutan las tareas según su sensibilidad y dificultad:

| Situación | Dónde se ejecuta |
| --- | --- |
| Código/datos sensibles o sin conexión | **SLM local** |
| Tarea sencilla y acotada | **SLM local** (económico y rápido) |
| Razonamiento complejo de varios pasos con datos no sensibles | **Modelo en la nube** |
| Todo, durante una interrupción del servicio | **SLM local** (degradación controlada) |

Esto refleja la idea de **enrutamiento de modelos** de la Lección 16, salvo que ahora uno de los «modelos» es tu propia máquina. Un diseño robusto recurre al entorno local cuando la nube no está disponible, de modo que la calidad del agente disminuye en lugar de que este deje de funcionar.

```mermaid
flowchart LR
    Q[Request] --> S{Sensitive or offline?}
    S -->|yes| L[Local SLM]
    S -->|no| C{Needs deep reasoning?}
    C -->|no| L
    C -->|yes| Cloud[Cloud model]
    L --> Out[Response]
    Cloud --> Out
```

## Laboratorio práctico: un asistente de ingeniería local

Abre [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) y sigue sus instrucciones. Crearás un **asistente de ingeniería local** que se ejecuta completamente en tu estación de trabajo y puede:

1. **Llamar a herramientas** — mediante las llamadas a funciones de Qwen a través de Foundry Local.
2. **Realizar operaciones locales con archivos** — listar y leer archivos en un directorio de proyecto.
3. **Analizar código** — generar métricas básicas de un archivo de código fuente.
4. **Buscar documentación** — RAG local sobre una carpeta de documentación con Chroma.
5. **Usar MCP** — conectarse a un servidor MCP local (con una omisión controlada si no hay ninguno configurado).

No se usa inferencia en la nube en ningún momento.

### Guía paso a paso

El asistente se conecta a Foundry Local mediante el endpoint compatible con OpenAI, así que el código del agente es casi idéntico al de las lecciones sobre la nube: solo cambia el cliente:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialise the SDK, then download (first run only) and load the model from the catalog.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen2.5-7b")
if not model.is_cached:
    model.download()
model.load()

# Start the built-in OpenAI-compatible web service and point the OpenAI SDK at it.
manager.start_web_service()
client = OpenAI(base_url=manager.urls[0].rstrip("/") + "/v1", api_key="not-required")  # api_key is a local placeholder
```

Las herramientas son funciones normales de Python limitadas a un directorio de proyecto:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Observa la comprobación del entorno aislado: incluso en local, una herramienta que lee rutas arbitrarias supone un riesgo. El cuaderno limita todas las herramientas a una única raíz de proyecto.

## Comprobación de conocimientos

Comprueba lo que has aprendido antes de pasar a la tarea.

**1. Da dos motivos concretos para ejecutar un agente localmente en lugar de en la nube.**

<details>
<summary>Respuesta</summary>

Cualquiera de estos dos: **privacidad** (el código y los datos nunca salen de la máquina), **coste** (no hay cargos de inferencia por token) y **capacidad sin conexión** (funciona sin red: en un avión, en una instalación segura o durante una interrupción del servicio). Las restricciones normativas o de cumplimiento que prohíben enviar datos fuera del dispositivo son un motivo frecuente relacionado con la privacidad.
</details>

**2. ¿Cuál es la división del trabajo recomendada entre un SLM y sus herramientas en un agente local, y por qué?**

<details>
<summary>Respuesta</summary>

Deja que el SLM **coordine** (decida qué herramienta llamar y con qué argumentos) y que las **herramientas hagan el trabajo pesado** (leer archivos, recuperar documentación y calcular resultados). Los SLM son buenos para tomar decisiones acotadas, como elegir herramientas, pero son menos eficaces con el conocimiento general y el razonamiento extenso de varios pasos; apoyarse en herramientas aprovecha sus fortalezas.
</details>

**3. ¿Qué permite reutilizar el código de agentes en la nube con Foundry Local?**

<details>
<summary>Respuesta</summary>

Foundry Local expone un **endpoint HTTP compatible con OpenAI**. El SDK de OpenAI y el cliente OpenAI de Agent Framework funcionan con él cambiando solo `base_url` (y usando una clave de API local de marcador de posición). Todo lo demás del código del agente permanece igual.
</details>

**4. ¿Por qué usamos específicamente un modelo Qwen con llamada a funciones en lugar de cualquier SLM?**

<details>
<summary>Respuesta</summary>

Porque un agente debe generar **llamadas a herramientas** fiables y bien formadas. Muchos SLM pueden chatear, pero generan estructuras de llamadas a herramientas mal formadas o incoherentes. Los modelos Qwen están entrenados para llamar a funciones y generan llamadas a herramientas consistentes, lo que convierte un modelo de chat local en un agente local funcional.
</details>

**5. En la canalización de RAG local, ¿qué componentes se ejecutan en la máquina?**

<details>
<summary>Respuesta</summary>

Todos: el modelo de incrustación, la base de datos vectorial (Chroma, en disco), el paso de recuperación y el SLM. Los documentos se convierten en incrustaciones localmente, se almacenan localmente, se recuperan localmente y un modelo local razona sobre ellos; ningún componente interactúa con la nube.
</details>

**6. Un servidor MCP local se ejecuta en tu máquina. ¿Eso lo hace automáticamente seguro? ¿Qué precaución debes tomar de todos modos?**

<details>
<summary>Respuesta</summary>

No. Un servidor MCP local se ejecuta con los permisos de tu usuario, así que puede acceder a todo aquello a lo que tú puedes acceder. Limita su alcance a lo que necesite (por ejemplo, un solo directorio de proyecto en lugar de toda tu carpeta personal) y trata sus resultados como datos de entrada que debes validar antes de actuar.
</details>

**7. Describe una regla de enrutamiento híbrido sensata que incluya un modelo local.**

<details>
<summary>Respuesta</summary>

Enruta las solicitudes sensibles o sin conexión al SLM local; enruta las tareas sencillas y acotadas al SLM local por su rapidez y bajo coste; enruta el razonamiento complejo de varios pasos con datos no sensibles a un modelo en la nube; y recurre al SLM local si la nube no está disponible, para que el agente se degrade de forma controlada en lugar de dejar de funcionar. Esto es enrutamiento de modelos (Lección 16) con la máquina local como uno de los modelos.
</details>

**8. ¿Cuál es una cantidad mínima realista de RAM para ejecutar el agente local de esta lección y qué ventajas aporta tener más RAM?**

<details>
<summary>Respuesta</summary>

Alrededor de **8 GB** es un mínimo realista; 16 GB o más es lo recomendable. Más RAM permite ejecutar modelos más grandes y capaces, y mantener más contexto en memoria. Una GPU o NPU acelera la inferencia, pero no es obligatoria: Foundry Local elige una versión para CPU cuando no hay ningún acelerador disponible.
</details>

## Tarea

Amplía el asistente de ingeniería local para convertirlo en un **revisor de documentación local** para un proyecto pequeño de tu elección (si quieres, usa una de las carpetas de lecciones de este repositorio).

Tu entrega debe:

1. **Indexar una carpeta real de documentación o código** en Chroma (al menos cinco archivos).
2. **Añade una herramienta `find_todos`** que busque comentarios `TODO`/`FIXME` en el proyecto y los devuelva con el archivo y el número de línea — manteniendo la misma comprobación del entorno aislado que `read_file`.
3. **Hazle tres preguntas al agente** que lo obliguen a combinar herramientas: una pregunta de RAG puro, una que requiera leer un archivo específico y una que requiera buscar tareas pendientes (TODO).
4. **Mídelo**: cronometra cada una de las tres respuestas y anota los tiempos en una celda Markdown. Comenta si la latencia es aceptable para el flujo de trabajo que tienes en mente.

Luego escribe un párrafo breve sobre **qué trasladarías a la nube y qué mantendrías en local** para este revisor, y por qué. Se evaluará si los componentes locales están conectados correctamente y si tu razonamiento híbrido es sólido, no la calidad del modelo.

## Resumen

En esta lección creaste un agente que se ejecuta completamente en tu propia máquina:

- Los **SLM** sacrifican amplitud a cambio de privacidad, menor costo y funcionamiento sin conexión, y destacan cuando **orquestan herramientas** en lugar de contener todos los conocimientos.
- **Foundry Local** sirve modelos en el dispositivo a través de un **punto de conexión compatible con OpenAI**, por lo que tu código de agente en la nube se puede trasladar con un cambio de una sola línea.
- Los **modelos Qwen con llamadas a funciones** hacen posibles las llamadas fiables a herramientas en local y, por tanto, los *agentes* locales.
- El **RAG local** (Chroma) y el **MCP local** dotan al agente de capacidades sin salir de la máquina.
- Los **patrones híbridos** permiten enrutar según la sensibilidad y la dificultad, con una alternativa local que entra en acción sin problemas.

Esto completa el recorrido de implementación: la Lección 16 amplió los agentes con Microsoft Foundry, y esta lección los redujo a una sola estación de trabajo. La próxima lección se centra en mantener seguros los agentes implementados.

## Recursos adicionales

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Documentación de Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Documentación de Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Documentación de llamadas a funciones de Qwen</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Protocolo de contexto de modelo (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Base de datos vectorial Chroma</a>

## Lección anterior

[Implementación de agentes escalables](../16-deploying-scalable-agents/README.md)

## Próxima lección

[Protección de agentes de IA](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->