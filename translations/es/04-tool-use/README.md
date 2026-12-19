[![Cómo diseñar buenos agentes de IA](../../../translated_images/es/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Haz clic en la imagen de arriba para ver el video de esta lección)_

# Patrón de diseño de uso de herramientas

Las herramientas son interesantes porque permiten que los agentes de IA tengan una gama más amplia de capacidades. En lugar de que el agente tenga un conjunto limitado de acciones que puede realizar, al añadir una herramienta puede realizar una amplia variedad de acciones. En este capítulo, veremos el patrón de diseño de uso de herramientas, que describe cómo los agentes de IA pueden usar herramientas específicas para alcanzar sus objetivos.

## Introducción

En esta lección, buscamos responder las siguientes preguntas:

- ¿Qué es el patrón de diseño de uso de herramientas?
- ¿En qué casos de uso se puede aplicar?
- ¿Cuáles son los elementos/bloques fundamentales necesarios para implementar el patrón de diseño?
- ¿Qué consideraciones especiales hay que tener en cuenta al usar el patrón de diseño de uso de herramientas para crear agentes de IA confiables?

## Objetivos de aprendizaje

Al completar esta lección, podrás:

- Definir el patrón de diseño de uso de herramientas y su propósito.
- Identificar los casos de uso en los que se puede aplicar el patrón de diseño de uso de herramientas.
- Comprender los elementos clave necesarios para implementar el patrón de diseño.
- Reconocer las consideraciones necesarias para garantizar la confiabilidad de los agentes de IA que usan este patrón de diseño.

## ¿Qué es el patrón de diseño de uso de herramientas?

El **patrón de diseño de uso de herramientas** se centra en dar a los LLM la capacidad de interactuar con herramientas externas para alcanzar objetivos específicos. Las herramientas son código que un agente puede ejecutar para realizar acciones. Una herramienta puede ser una función simple, como una calculadora, o una llamada a una API de un servicio de terceros, como una consulta del precio de las acciones o un pronóstico del tiempo. En el contexto de los agentes de IA, las herramientas están diseñadas para que los agentes las ejecuten en respuesta a **llamadas a funciones generadas por el modelo**.

## ¿En qué casos de uso se puede aplicar?

Los agentes de IA pueden aprovechar las herramientas para completar tareas complejas, recuperar información o tomar decisiones. El patrón de diseño de uso de herramientas suele utilizarse en situaciones que requieren una interacción dinámica con sistemas externos, como bases de datos, servicios web o intérpretes de código. Esta capacidad resulta útil en diversos casos de uso, entre ellos:

- **Recuperación dinámica de información:** Los agentes pueden consultar API o bases de datos externas para obtener datos actualizados (por ejemplo, consultar una base de datos SQLite para analizar datos, obtener precios de acciones o información meteorológica).
- **Ejecución e interpretación de código:** Los agentes pueden ejecutar código o scripts para resolver problemas matemáticos, generar informes o realizar simulaciones.
- **Automatización de flujos de trabajo:** Automatizar flujos de trabajo repetitivos o de varios pasos mediante la integración de herramientas como programadores de tareas, servicios de correo electrónico o canalizaciones de datos.
- **Atención al cliente:** Los agentes pueden interactuar con sistemas CRM, plataformas de tickets o bases de conocimiento para resolver las consultas de los usuarios.
- **Generación y edición de contenido:** Los agentes pueden aprovechar herramientas como correctores gramaticales, resumidores de texto o evaluadores de seguridad de contenido para ayudar con las tareas de creación de contenido.

## ¿Cuáles son los elementos/bloques fundamentales necesarios para implementar el patrón de diseño de uso de herramientas?

Estos bloques fundamentales permiten que el agente de IA realice una amplia variedad de tareas. Veamos los elementos clave necesarios para implementar el patrón de diseño de uso de herramientas:

- **Esquemas de/funciones y herramientas**: Definiciones detalladas de las herramientas disponibles, incluidos el nombre de la función, su propósito, los parámetros obligatorios y los resultados esperados. Estos esquemas permiten que el LLM comprenda qué herramientas están disponibles y cómo construir solicitudes válidas.

- **Lógica de ejecución de funciones**: Determina cómo y cuándo se invocan las herramientas según la intención del usuario y el contexto de la conversación. Esto puede incluir módulos de planificación, mecanismos de enrutamiento o flujos condicionales que determinan dinámicamente el uso de las herramientas.

- **Sistema de gestión de mensajes**: Componentes que gestionan el flujo de la conversación entre las entradas del usuario, las respuestas del LLM, las llamadas a herramientas y los resultados de las herramientas.

- **Marco de integración de herramientas**: Infraestructura que conecta el agente con diversas herramientas, ya sean funciones simples o servicios externos complejos.

- **Gestión de errores y validación**: Mecanismos para gestionar los fallos en la ejecución de herramientas, validar parámetros y manejar respuestas inesperadas.

- **Gestión del estado**: Realiza un seguimiento del contexto de la conversación, las interacciones previas con herramientas y los datos persistentes para garantizar la coherencia en interacciones de varios turnos.

A continuación, veamos las/llamadas a funciones y herramientas con más detalle.
 
### Llamadas a/funciones y herramientas

La llamada a funciones es la principal forma de permitir que los modelos de lenguaje grandes (LLM) interactúen con herramientas. A menudo verás que «función» y «herramienta» se usan indistintamente porque las «funciones» (bloques de código reutilizables) son las «herramientas» que los agentes usan para realizar tareas. Para invocar el código de una función, un LLM debe comparar la solicitud del usuario con la descripción de la función. Para ello, se envía al LLM un esquema que contiene las descripciones de todas las funciones disponibles. Luego, el LLM selecciona la función más adecuada para la tarea y devuelve su nombre y sus argumentos. Se invoca la función seleccionada y su respuesta se envía al LLM, que usa la información para responder a la solicitud del usuario.

Para implementar llamadas a funciones en agentes, los desarrolladores necesitarán:

1. Un modelo LLM que admita llamadas a funciones
2. Un esquema que contenga las descripciones de las funciones
3. El código de cada función descrita

Veamos el ejemplo de cómo obtener la hora actual en una ciudad:

1. **Inicializar un LLM que admita llamadas a funciones:**

    No todos los modelos admiten llamadas a funciones, así que es importante comprobar que el LLM que estás usando sí las admita.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> admite llamadas a funciones. Podemos empezar inicializando el cliente de OpenAI para Azure OpenAI **Responses API** (el estable `/openai/v1/` punto de conexión, sin necesidad de `api_version` ningún). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Crear un esquema de función**:

    A continuación, definiremos un esquema JSON que contenga el nombre de la función, una descripción de lo que hace y los nombres y las descripciones de sus parámetros.
    Después, tomaremos este esquema y se lo pasaremos al cliente creado anteriormente, junto con la solicitud del usuario para encontrar la hora en San Francisco. Es importante tener en cuenta que se devuelve una **llamada a herramienta,** y **no** la respuesta final a la pregunta. Como se mencionó antes, el LLM devuelve el nombre de la función que seleccionó para la tarea y los argumentos que se le pasarán.

    ```python
    # Function description for the model to read (Responses API flat tool format)
    tools = [
        {
            "type": "function",
            "name": "get_current_time",
            "description": "Get the current time in a given location",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "The city name, e.g. San Francisco",
                    },
                },
                "required": ["location"],
            },
        }
    ]
    ```
   
    ```python
  
    # Initial user message
    messages = [{"role": "user", "content": "What's the current time in San Francisco"}]

    # First API call: Ask the model to use the function
    response = client.responses.create(
        model=deployment_name,
        input=messages,
        tools=tools,
        tool_choice="auto",
        store=False,
    )

    # The Responses API returns tool calls as function_call items in response.output.
    # Append them to the conversation so the model has full context on the next turn.
    messages += response.output

    print("Model's response:")
    print(response.output)
  
    ```

    ```bash
    Model's response:
    [ResponseFunctionToolCall(arguments='{"location":"San Francisco"}', call_id='call_pOsKdUlqvdyttYB67MOj434b', name='get_current_time', type='function_call')]
    ```
  
1. **El código de la función necesario para realizar la tarea:**

    Ahora que el LLM ha elegido qué función ejecutar, es necesario implementar y ejecutar el código que realiza la tarea.
    Podemos implementar el código para obtener la hora actual en Python. También tendremos que escribir el código para extraer el nombre y los argumentos de response_message para obtener el resultado final.

    ```python
      def get_current_time(location):
        """Get the current time for a given location"""
        print(f"get_current_time called with location: {location}")  
        location_lower = location.lower()
        
        for key, timezone in TIMEZONE_DATA.items():
            if key in location_lower:
                print(f"Timezone found for {key}")  
                current_time = datetime.now(ZoneInfo(timezone)).strftime("%I:%M %p")
                return json.dumps({
                    "location": location,
                    "current_time": current_time
                })
      
        print(f"No timezone data found for {location_lower}")  
        return json.dumps({"location": location, "current_time": "unknown"})
    ```

     ```python
    # Handle function calls
    tool_calls = [item for item in response.output if item.type == "function_call"]
    if tool_calls:
        for tool_call in tool_calls:
            if tool_call.name == "get_current_time":

                function_args = json.loads(tool_call.arguments)

                time_response = get_current_time(
                    location=function_args.get("location")
                )

                # Return the tool result as a function_call_output item
                messages.append({
                    "type": "function_call_output",
                    "call_id": tool_call.call_id,
                    "output": time_response,
                })
    else:
        print("No tool calls were made by the model.")

    # Second API call: Get the final response from the model
    final_response = client.responses.create(
        model=deployment_name,
        input=messages,
        tools=tools,
        store=False,
    )

    return final_response.output_text
     ```

     ```bash
      get_current_time called with location: San Francisco
      Timezone found for san francisco
      The current time in San Francisco is 09:24 AM.
     ```

Las llamadas a funciones son el núcleo de la mayoría de los diseños de uso de herramientas en agentes, si no de todos; sin embargo, implementarlas desde cero a veces puede ser complicado.
Como aprendimos en la [Lección 2](../../../02-explore-agentic-frameworks) los marcos de trabajo para agentes nos ofrecen bloques fundamentales ya creados para implementar el uso de herramientas.
 
## Ejemplos de uso de herramientas con marcos de trabajo para agentes

Estos son algunos ejemplos de cómo implementar el patrón de diseño de uso de herramientas con distintos marcos de trabajo para agentes:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> es un marco de trabajo de IA de código abierto para crear agentes de IA. Simplifica el proceso de uso de llamadas a funciones al permitirte definir herramientas como funciones de Python con el `@tool` decorador. El marco de trabajo gestiona la comunicación de ida y vuelta entre el modelo y tu código. También proporciona acceso a herramientas prediseñadas, como File Search y Code Interpreter, mediante `FoundryChatClient`.

El siguiente diagrama ilustra el proceso de llamadas a funciones con Microsoft Agent Framework:

![llamadas a funciones](../../../translated_images/es/functioncalling-diagram.a84006fc287f6014.webp)

En Microsoft Agent Framework, las herramientas se definen como funciones decoradas. Podemos convertir la `get_current_time` función que vimos antes en una herramienta usando el `@tool` decorador. El marco de trabajo serializa automáticamente la función y sus parámetros, y crea el esquema que se envía al LLM.

```python
import os
from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

@tool(approval_mode="never_require")
def get_current_time(location: str) -> str:
    """Get the current time for a given location"""
    ...

# Create the client
provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Create an agent and run with the tool
agent = provider.as_agent(name="TimeAgent", instructions="Use available tools to answer questions.", tools=get_current_time)
response = await agent.run("What time is it?")
```

#### Herramientas de un servidor MCP

Las herramientas no tienen que ser funciones de tu propio código. Un servidor que implementa el Model Context Protocol (MCP, que se explica en la [Lección 11](../11-agentic-protocols/README.md)) publica sus herramientas junto con sus esquemas, y el marco de trabajo puede cargarlas del mismo modo que serializa una función decorada. `MCPStreamableHTTPTool` se conecta a un servidor de este tipo mediante HTTP, lee los esquemas de las herramientas y las ofrece al modelo junto con las herramientas locales.

El siguiente ejemplo utiliza el servidor de búsqueda web alojado por <a href="https://keenable.ai" target="_blank">Keenable</a>. Su uso es gratuito y no requiere cuenta ni clave de API (las solicitudes tienen un límite de frecuencia por dirección IP), así que las únicas credenciales que necesitas son las de tu modelo. Como ocurre con cualquier herramienta remota, las consultas que redacta el modelo se envían a ese servidor.

```python
from agent_framework import MCPStreamableHTTPTool

web_search = MCPStreamableHTTPTool(
    name="Keenable web search",
    url="https://api.keenable.ai/mcp",
)

# Connecting loads the server's tool schemas; the agent decides when to call them
async with web_search:
    agent = provider.as_agent(
        name="ResearchAgent",
        instructions="Use available tools to answer questions.",
        tools=[web_search],
    )
    response = await agent.run("What is new in the latest Python release?")
    print(response.text)
```

El servidor publica dos herramientas: `search_web_pages` y `fetch_page_content`. Cuando una pregunta requiere información actual, el modelo llama a `search_web_pages`, recibe títulos, URL y fragmentos de texto, y redacta su respuesta a partir de ellos; es el mismo ciclo que en el `get_current_time` ejemplo anterior.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) es un servicio administrado, no un segundo marco de trabajo para agentes. Es importante dónde se ejecuta una herramienta: Foundry ejecuta herramientas hospedadas, como Code Interpreter, mientras que tu aplicación debe ejecutar las llamadas a funciones personalizadas y devolver sus resultados. Una conversación puede almacenar el historial entre turnos; no se necesita la API clásica de/ejecución de subprocesos.

Imagina a un analista de ventas de Contoso. Una función local podría recuperar cifras de ventas autorizadas. Después, una herramienta hospedada podría analizar esas cifras sin ejecutar código generado por el modelo en la estación de trabajo del analista.

![El servicio para agentes en acción](../../../translated_images/es/agent-service-in-action.34fb465c9a84659e.webp)

El siguiente ejemplo aísla el paso de análisis mediante cifras sintéticas. Llama directamente a la Responses API del proyecto, sin crear un agente persistente. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) requiere un modelo y una región compatibles, y puede generar un cargo adicional por el contenedor. No es **obligatorio** para el cuaderno de la lección.

```python
import os

from azure.ai.projects import AIProjectClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
credential = AzureCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID") or "")
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    with project.get_openai_client() as client:
        response = client.responses.create(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            tools=[{"type": "code_interpreter", "container": {"type": "auto"}}],
            input="Use Python to calculate the mean of these quarterly sales figures: 120, 135, 128, 157.",
        )
        print(response.output_text)
```

## ¿Qué consideraciones especiales hay que tener en cuenta al usar el patrón de diseño de uso de herramientas para crear agentes de IA confiables?

Una preocupación común respecto al SQL generado dinámicamente por los LLM es la seguridad, en particular el riesgo de inyección SQL o de acciones malintencionadas, como eliminar o alterar la base de datos. Aunque estas preocupaciones son válidas, pueden mitigarse eficazmente configurando correctamente los permisos de acceso a la base de datos. En la mayoría de las bases de datos, esto implica configurarla como de solo lectura. En servicios de bases de datos como PostgreSQL o Azure SQL, se debe asignar a la aplicación un rol (SELECT) de solo lectura.

Ejecutar la aplicación en un entorno seguro mejora aún más la protección. En entornos empresariales, los datos suelen extraerse y transformarse de los sistemas operativos a una base de datos de solo lectura o un almacén de datos con un esquema fácil de usar. Este enfoque garantiza que los datos estén protegidos y optimizados para el rendimiento y la accesibilidad, y que la aplicación tenga acceso restringido de solo lectura.

## Códigos de ejemplo

Completa la configuración del [cuaderno de Foundry](../00-course-setup/README.md#verify-your-setup). El cuaderno de Python usa funciones de herramientas locales; no necesita un servidor de herramientas remoto ni una clave de API del modelo.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## ¿Tienes más preguntas sobre los patrones de diseño de uso de herramientas?

Únete al [Discord de Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conocer a otros estudiantes, asistir a horas de consulta y obtener respuestas a tus preguntas sobre agentes de IA.

## Recursos adicionales

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Taller de Azure AI Agents Service</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Taller multiagente Contoso Creative Writer</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Introducción a Microsoft Agent Framework</a>

## Prueba rápida de este agente (Opcional)

Después de aprender a implementar agentes en la [Lección 16](../16-deploying-scalable-agents/README.md), puedes hacer una prueba rápida de esta lección para comprobar `TravelToolAgent` (si sigue llamando a sus herramientas y respondiendo,) con [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Consulta [`tests/README.md`](../tests/README.md) cómo ejecutarlo.

## Lección anterior

[Comprender los patrones de diseño agéntico](../03-agentic-design-patterns/README.md)

## Lección siguiente

[RAG agéntico](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->