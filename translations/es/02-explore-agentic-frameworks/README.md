[![Explorando Frameworks para Agentes de IA](../../../translated_images/es/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Haga clic en la imagen de arriba para ver el video de esta lección)_

# Explorar Frameworks para Agentes de IA

Los frameworks para agentes de IA son plataformas de software diseñadas para simplificar la creación, implementación y gestión de agentes de IA. Estos frameworks proporcionan a los desarrolladores componentes preconstruidos, abstracciones y herramientas que agilizan el desarrollo de sistemas de IA complejos.

Estos frameworks ayudan a los desarrolladores a centrarse en los aspectos únicos de sus aplicaciones al ofrecer enfoques estandarizados para desafíos comunes en el desarrollo de agentes de IA. Mejoran la escalabilidad, accesibilidad y eficiencia en la construcción de sistemas de IA.

## Introducción 

Esta lección cubrirá:

- ¿Qué son los Frameworks para Agentes de IA y qué permiten lograr a los desarrolladores?
- ¿Cómo pueden los equipos usar estos para prototipar rápidamente, iterar y mejorar las capacidades de su agente?
- ¿Cuáles son las diferencias entre los frameworks y herramientas creados por Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> y el <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- ¿Puedo integrar mis herramientas existentes del ecosistema Azure directamente, o necesito soluciones independientes?
- ¿Qué es Microsoft Foundry Agent Service y cómo me está ayudando?
- ¿Qué tipos de agentes de Microsoft se ajustan a sus necesidades y cómo cambia el runtime el Microsoft Copilot harness (vista previa)?

## Objetivos de aprendizaje

Los objetivos de esta lección son ayudarte a entender:

- El papel de los Frameworks para Agentes de IA en el desarrollo de IA.
- Cómo aprovechar los Frameworks para Agentes de IA para construir agentes inteligentes.
- Capacidades clave habilitadas por los Frameworks para Agentes de IA.
- Las diferencias entre el Microsoft Agent Framework y Microsoft Foundry Agent Service.
- Cómo elegir tipos de agentes de Microsoft según quién posee la orquestación y el runtime, y diferenciar un tipo de agente del Microsoft Copilot harness (vista previa).

## ¿Qué son los Frameworks para Agentes de IA y qué permiten hacer a los desarrolladores?

Los Frameworks tradicionales de IA pueden ayudarte a integrar IA en tus aplicaciones y hacer que estas sean mejores de las siguientes maneras:

- **Personalización**: La IA puede analizar el comportamiento y preferencias del usuario para proporcionar recomendaciones, contenido y experiencias personalizadas.
Ejemplo: Servicios de streaming como Netflix usan IA para sugerir películas y programas basados en el historial de visualización, mejorando el compromiso y satisfacción del usuario.
- **Automatización y Eficiencia**: La IA puede automatizar tareas repetitivas, optimizar flujos de trabajo y mejorar la eficiencia operativa.
Ejemplo: Aplicaciones de servicio al cliente usan chatbots impulsados por IA para manejar consultas comunes, reduciendo tiempos de respuesta y liberando agentes humanos para cuestiones más complejas.
- **Mejora de la Experiencia del Usuario**: La IA puede mejorar la experiencia general del usuario proporcionando funciones inteligentes como reconocimiento de voz, procesamiento de lenguaje natural y texto predictivo.
Ejemplo: Asistentes virtuales como Siri y Google Assistant usan IA para entender y responder a comandos de voz, facilitando la interacción del usuario con sus dispositivos.

### Suena genial, ¿entonces por qué necesitamos el Framework para Agentes de IA?

Los frameworks para agentes de IA representan algo más que simplemente frameworks de IA. Están diseñados para permitir la creación de agentes inteligentes que pueden interactuar con usuarios, otros agentes y el entorno para alcanzar metas específicas. Estos agentes pueden exhibir comportamiento autónomo, tomar decisiones y adaptarse a condiciones cambiantes. Veamos algunas capacidades clave habilitadas por los Frameworks para Agentes de IA:

- **Colaboración y Coordinación de Agentes**: Permiten la creación de múltiples agentes de IA que pueden trabajar juntos, comunicarse y coordinarse para resolver tareas complejas.
- **Automatización y Gestión de Tareas**: Proporcionan mecanismos para automatizar flujos de trabajo de múltiples pasos, delegación de tareas y gestión dinámica de tareas entre agentes.
- **Comprensión Contextual y Adaptación**: Equipan a los agentes con la habilidad de entender el contexto, adaptarse a entornos cambiantes y tomar decisiones basadas en información en tiempo real.

En resumen, los agentes te permiten hacer más, llevar la automatización al siguiente nivel, y crear sistemas más inteligentes que pueden adaptarse y aprender de su entorno.

## ¿Cómo prototipar rápidamente, iterar y mejorar las capacidades del agente?

Este es un ámbito de rápido movimiento, pero hay algunos aspectos comunes en la mayoría de los Frameworks para Agentes de IA que pueden ayudarte a prototipar y iterar rápidamente, tales como componentes modulares, herramientas colaborativas y aprendizaje en tiempo real. Veamos estos:

- **Usa Componentes Modulares**: Los SDKs de IA ofrecen componentes preconstruidos como conectores de IA y memoria, llamadas a funciones usando lenguaje natural o complementos de código, plantillas de prompts y más.
- **Aprovecha Herramientas Colaborativas**: Diseña agentes con roles y tareas específicas, permitiéndoles probar y refinar flujos de trabajo colaborativos.
- **Aprende en Tiempo Real**: Implementa bucles de retroalimentación donde los agentes aprenden de las interacciones y ajustan su comportamiento dinámicamente.

### Usa Componentes Modulares

SDKs como el Microsoft Agent Framework ofrecen componentes preconstruidos como conectores de IA, definiciones de herramientas y gestión de agentes.

**Cómo los equipos pueden usar esto**: Los equipos pueden ensamblar rápidamente estos componentes para crear un prototipo funcional sin empezar desde cero, permitiendo experimentación e iteración rápida.

**Cómo funciona en la práctica**: Puedes usar un parser preconstruido para extraer información de la entrada del usuario, un módulo de memoria para almacenar y recuperar datos, y un generador de prompts para interactuar con los usuarios, todo sin tener que construir estos componentes desde cero.

**Código de ejemplo**. Veamos un ejemplo de cómo puedes usar el Microsoft Agent Framework con `FoundryChatClient` para que el modelo responda a la entrada del usuario con llamadas a herramientas:

``` python
# Microsoft Agent Framework Python Example

import asyncio
import os

from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential


# Define a sample tool function to book travel
@tool(approval_mode="never_require")
def book_flight(date: str, location: str) -> str:
    """Book travel given location and date."""
    return f"Travel was booked to {location} on {date}"


async def main():
    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="travel_agent",
        instructions="Help the user book travel. Use the book_flight tool when ready.",
        tools=[book_flight],
    )

    response = await agent.run("I'd like to go to New York on January 1, 2025")
    print(response)
    # Example output: Your flight to New York on January 1, 2025, has been successfully booked. Safe travels! ✈️🗽


if __name__ == "__main__":
    asyncio.run(main())
```

Lo que puedes ver en este ejemplo es cómo aprovechar un parser preconstruido para extraer información clave de la entrada del usuario, como el origen, destino y fecha de una solicitud de reserva de vuelo. Este enfoque modular te permite centrarte en la lógica de alto nivel.

### Aprovecha Herramientas Colaborativas

Frameworks como el Microsoft Agent Framework facilitan la creación de múltiples agentes que pueden trabajar juntos.

**Cómo los equipos pueden usar esto**: Los equipos pueden diseñar agentes con roles y tareas específicas, permitiéndoles probar y refinar flujos de trabajo colaborativos y mejorar la eficiencia general del sistema.

**Cómo funciona en la práctica**: Puedes crear un equipo de agentes donde cada uno tenga una función especializada, como recuperación de datos, análisis o toma de decisiones. Estos agentes pueden comunicarse y compartir información para lograr un objetivo común, como responder a una consulta de usuario o completar una tarea.

**Código de ejemplo (Microsoft Agent Framework)**:

```python
# Creating multiple agents that work together using the Microsoft Agent Framework

import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Data Retrieval Agent
agent_retrieve = provider.as_agent(
    name="dataretrieval",
    instructions="Retrieve relevant data using available tools.",
    tools=[retrieve_tool],
)

# Data Analysis Agent
agent_analyze = provider.as_agent(
    name="dataanalysis",
    instructions="Analyze the retrieved data and provide insights.",
    tools=[analyze_tool],
)

# Run agents in sequence on a task
retrieval_result = await agent_retrieve.run("Retrieve sales data for Q4")
analysis_result = await agent_analyze.run(f"Analyze this data: {retrieval_result}")
print(analysis_result)
```

Lo que ves en el código anterior es cómo crear una tarea que involucra a múltiples agentes trabajando juntos para analizar datos. Cada agente realiza una función específica, y la tarea se ejecuta coordinando a los agentes para alcanzar el resultado deseado. Al crear agentes dedicados con roles especializados, puedes mejorar la eficiencia y el desempeño de la tarea.

### Aprende en Tiempo Real

Frameworks avanzados ofrecen capacidades para la comprensión del contexto en tiempo real y adaptación.

**Cómo los equipos pueden usar esto**: Los equipos pueden implementar bucles de retroalimentación donde los agentes aprenden de las interacciones y ajustan su comportamiento dinámicamente, conduciendo a mejoras continuas y refinamiento de capacidades.

**Cómo funciona en la práctica**: Los agentes pueden analizar retroalimentación del usuario, datos del entorno y resultados de tareas para actualizar su base de conocimiento, ajustar algoritmos de toma de decisiones y mejorar el rendimiento con el tiempo. Este proceso iterativo de aprendizaje permite a los agentes adaptarse a condiciones cambiantes y preferencias del usuario, mejorando la eficacia general del sistema.

## ¿Cuáles son las diferencias entre Microsoft Agent Framework y Microsoft Foundry Agent Service?

Hay muchas formas de comparar estos enfoques, pero veamos algunas diferencias clave en términos de diseño, capacidades y casos de uso objetivo:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework ofrece un SDK simplificado para construir agentes de IA usando `FoundryChatClient`. Permite a los desarrolladores crear agentes que aprovechan modelos Azure OpenAI con llamadas a herramientas incorporadas, gestión de conversaciones y seguridad empresarial a través de la identidad de Azure.

**Casos de Uso**: Construcción de agentes de IA listos para producción con uso de herramientas, flujos de trabajo multi-etapas e integración empresarial.

Aquí algunos conceptos centrales importantes del Microsoft Agent Framework:

- **Agentes**. Un agente se crea vía `FoundryChatClient` y se configura con un nombre, instrucciones y herramientas. El agente puede:
  - **Procesar mensajes de usuario** y generar respuestas usando modelos Azure OpenAI.
  - **Llamar herramientas** automáticamente basadas en el contexto de la conversación.
  - **Mantener el estado de la conversación** a través de múltiples interacciones.

  Aquí hay un fragmento de código que muestra cómo crear un agente:

    ```python
    import os
    from agent_framework.foundry import FoundryChatClient
    from azure.identity import AzureCliCredential

    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="my_agent",
        instructions="You are a helpful assistant.",
    )

    response = await agent.run("Hello, World!")
    print(response)
    ```

- **Herramientas**. El framework soporta definir herramientas como funciones Python que el agente puede invocar automáticamente. Las herramientas se registran al crear el agente:

    ```python
    def get_weather(location: str) -> str:
        """Get the current weather for a location."""
        return f"The weather in {location} is sunny, 72\u00b0F."

    agent = provider.as_agent(
        name="weather_agent",
        instructions="Help users check the weather.",
        tools=[get_weather],
    )
    ```

- **Coordinación Multi-Agentes**. Puedes crear múltiples agentes con diferentes especializaciones y coordinar su trabajo:

    ```python
    planner = provider.as_agent(
        name="planner",
        instructions="Break down complex tasks into steps.",
    )

    executor = provider.as_agent(
        name="executor",
        instructions="Execute the planned steps using available tools.",
        tools=[execute_tool],
    )

    plan = await planner.run("Plan a trip to Paris")
    result = await executor.run(f"Execute this plan: {plan}")
    ```

- **Integración de Identidad Azure**. El framework usa `AzureCliCredential` (o `DefaultAzureCredential`) para autenticación segura sin claves, eliminando la necesidad de gestionar claves API directamente.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (antes Azure AI Agent Service) es una plataforma gestionada para construir, desplegar y escalar agentes. Soporta agentes de prompt, agentes basados en voz y agentes alojados, con modelos y herramientas soportados por Microsoft Foundry.

Foundry proporciona identidad, escalabilidad y observabilidad. Tu elección del tipo de agente determina si Foundry gestiona la orquestación o ejecuta tu propio código de agente.

Este curso usa Microsoft Agent Framework con Foundry Agent Service V2. Despliega tu código de framework como un agente alojado cuando desees hosting gestionado por Foundry.

El estado de vista previa depende de la capacidad. El Microsoft Copilot harness (vista previa) es un runtime opcional, no el estado de todo el servicio.

Los fragmentos de SDK y conceptos de hilo/ejecución a continuación ilustran la API antigua de Agent Service, no el stack de la API V2 Responses del curso. Usa la documentación vinculada [prompt-agent actual](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents) para ese modelo. El ejemplo antiguo crea un agente con una herramienta definida por el usuario:

```python
import asyncio
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

# Define tool functions
def get_specials() -> str:
    """Provides a list of specials from the menu."""
    return """
    Special Soup: Clam Chowder
    Special Salad: Cobb Salad
    Special Drink: Chai Tea
    """

def get_item_price(menu_item: str) -> str:
    """Provides the price of the requested menu item."""
    return "$9.99"


async def main() -> None:
    credential = DefaultAzureCredential()
    project_client = AIProjectClient.from_connection_string(
        credential=credential,
        conn_str="your-connection-string",
    )

    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="Host",
        instructions="Answer questions about the menu.",
        tools=[get_specials, get_item_price],
    )

    thread = project_client.agents.create_thread()

    user_inputs = [
        "Hello",
        "What is the special soup?",
        "How much does that cost?",
        "Thank you",
    ]

    for user_input in user_inputs:
        print(f"# User: '{user_input}'")
        message = project_client.agents.create_message(
            thread_id=thread.id,
            role="user",
            content=user_input,
        )
        run = project_client.agents.create_and_process_run(
            thread_id=thread.id, agent_id=agent.id
        )
        messages = project_client.agents.list_messages(thread_id=thread.id)
        print(f"# Agent: {messages.data[0].content[0].text.value}")


if __name__ == "__main__":
    asyncio.run(main())
```

### Conceptos centrales

Microsoft Foundry Agent Service tiene los siguientes conceptos centrales:

- **Agente**. Microsoft Foundry Agent Service se integra con Microsoft Foundry. Dentro de Microsoft Foundry, un Agente de IA actúa como un microservicio "inteligente" que puede usarse para responder preguntas (RAG), realizar acciones o automatizar completamente flujos de trabajo. Lo logra combinando el poder de modelos generativos de IA con herramientas que le permiten acceder e interactuar con fuentes de datos del mundo real. Aquí hay un ejemplo de un agente:

    ```python
    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="my-agent",
        instructions="You are helpful agent",
        tools=code_interpreter.definitions,
        tool_resources=code_interpreter.resources,
    )
    ```

    En este ejemplo, se crea un agente con el modelo `gpt-5-mini`, un nombre `my-agent`, y las instrucciones `You are helpful agent`. El agente está equipado con herramientas y recursos para realizar tareas de interpretación de código.

- **Hilo y mensajes**. El hilo es otro concepto importante. Representa una conversación o interacción entre un agente y un usuario. Los hilos pueden usarse para hacer seguimiento del progreso de una conversación, almacenar información de contexto y gestionar el estado de la interacción. Aquí hay un ejemplo de un hilo:

    ```python
    thread = project_client.agents.create_thread()
    message = project_client.agents.create_message(
        thread_id=thread.id,
        role="user",
        content="Could you please create a bar chart for the operating profit using the following data and provide the file to me? Company A: $1.2 million, Company B: $2.5 million, Company C: $3.0 million, Company D: $1.8 million",
    )
    
    # Ask the agent to perform work on the thread
    run = project_client.agents.create_and_process_run(thread_id=thread.id, agent_id=agent.id)
    
    # Fetch and log all messages to see the agent's response
    messages = project_client.agents.list_messages(thread_id=thread.id)
    print(f"Messages: {messages}")
    ```

    En el código anterior, se crea un hilo. Luego, se envía un mensaje al hilo. Al llamar a `create_and_process_run`, se solicita al agente realizar trabajo en el hilo. Finalmente, los mensajes son obtenidos y registrados para ver la respuesta del agente. Los mensajes indican el progreso de la conversación entre el usuario y el agente. También es importante entender que los mensajes pueden ser de diferentes tipos como texto, imagen o archivo, lo que significa que el trabajo del agente ha resultado en, por ejemplo, una imagen o respuesta de texto. Como desarrollador, puedes usar esta información para procesar más la respuesta o presentarla al usuario.

- **Se integra con Microsoft Agent Framework**. Microsoft Foundry Agent Service funciona perfectamente con Microsoft Agent Framework, lo que significa que puedes construir agentes usando `FoundryChatClient` y desplegarlos a través del Agent Service para escenarios de producción.

**Casos de Uso**: Microsoft Foundry Agent Service está diseñado para aplicaciones empresariales que requieren implementación de agentes de IA segura, escalable y flexible.

## ¿Cuál es la diferencia entre estos enfoques?
 
Parece que hay superposición, pero hay diferencias clave en términos de diseño, capacidades y casos de uso objetivo:
 
- **Microsoft Agent Framework (MAF)**: Es un SDK listo para producción para construir agentes de IA. Proporciona una API simplificada para crear agentes con llamadas a herramientas, gestión de conversaciones e integración de identidad Azure.
- **Microsoft Foundry Agent Service**: Es una plataforma y servicio de despliegue en Microsoft Foundry para agentes. Ofrece conectividad integrada a servicios como Azure OpenAI, Azure AI Search, Bing Search y ejecución de código.
 
¿Aún no estás seguro cuál elegir?

### Casos de Uso
 
Veamos si podemos ayudarte repasando algunos casos de uso comunes:
 
> P: Estoy construyendo aplicaciones de agentes de IA para producción y quiero comenzar rápido
>

> R: Microsoft Agent Framework es una excelente opción. Proporciona una API simple y pythonica vía `FoundryChatClient` que te permite definir agentes con herramientas e instrucciones en solo unas pocas líneas de código.

>P: Necesito despliegue empresarial con integraciones Azure como Search y ejecución de código
>
> R: Microsoft Foundry Agent Service es la mejor opción. Es un servicio de plataforma que provee capacidades integradas para múltiples modelos, Azure AI Search, Bing Search y Azure Functions. Facilita construir tus agentes en el Portal Foundry y desplegarlos a escala.
 
> P: Todavía estoy confundido, solo dame una opción
>
> R: Comienza con Microsoft Agent Framework para construir tus agentes, y luego usa Microsoft Foundry Agent Service cuando necesites desplegarlos y escalarlos en producción. Este enfoque te permite iterar rápido sobre la lógica de tu agente mientras tienes un camino claro hacia el despliegue empresarial.
 
Resumamos las diferencias clave en una tabla:

| Framework | Enfoque | Conceptos Clave | Casos de Uso |
| --- | --- | --- | --- |
| Microsoft Agent Framework | SDK de agentes optimizado con llamada a herramientas | Agentes, Herramientas, Identidad de Azure | Creación de agentes de IA, uso de herramientas, flujos de trabajo de múltiples pasos |
| Microsoft Foundry Agent Service | Modelos flexibles, seguridad empresarial, generación de código, llamada a herramientas | Modularidad, Colaboración, Orquestación de procesos | Implementación segura, escalable y flexible de agentes de IA |

## Tipos de agentes de Microsoft en un vistazo

Microsoft clasifica los agentes por plataforma, por lo que la misma palabra puede describir diferentes opciones. Comienza con una pregunta: **¿quién controla la orquestación y el tiempo de ejecución — Microsoft o tú?** Orquestación significa decidir qué pasa a continuación: llamar a un modelo, usar una herramienta o delegar el trabajo. El tiempo de ejecución es el entorno que lleva a cabo esos pasos.

Mantén esta pregunta separada de los tipos de agentes basados en comportamiento de la Lección 01. Un asistente de viaje basado en un objetivo podría usar varias plataformas de Microsoft diferentes. Aquí, estás eligiendo cómo construirlo y ejecutarlo, no cambiando su objetivo. Primero decide cuánto de la ejecución del agente necesitas controlar, luego compara las opciones de plataforma.

### Microsoft 365 Copilot

Si tus usuarios trabajan en Microsoft 365 Copilot, elige entre extender el motor de Copilot o conectar un agente con su propio motor. Ambos enfoques pueden poner un agente donde las personas trabajan; la diferencia importante es quién controla sus modelos y la orquestación.

| Tipo | Qué es | Quién lo ejecuta | Construir con |
| --- | --- | --- | --- |
| Agente declarativo | Añade tus instrucciones, conocimientos y acciones al orquestador y modelos de Copilot. Hereda los requisitos de seguridad, cumplimiento y IA responsable de Microsoft 365. | Microsoft ejecuta el motor en Microsoft 365. No se requiere alojamiento extra del agente. | Agent Builder o Copilot Studio; Work IQ Dev Tools es la recomendación actual para escenarios pro-código soportados. |
| Agente con motor personalizado | Permite elegir modelos, orquestación, conocimientos y habilidades para escenarios complejos, autónomos o de agente a agente. | El motor elegido se ejecuta fuera de la orquestación integrada en Copilot. Las soluciones personalizadas requieren alojamiento fuera de Microsoft 365; Copilot Studio ofrece una opción gestionada. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

No elijas solo por la aplicación donde aparece el agente. Una experiencia en Teams o Outlook no significa automáticamente un agente declarativo. Si necesitas tus propios modelos y orquestación detrás de esa experiencia, considera un agente con motor personalizado. Con un motor personalizado, también eres responsable de asegurar que tu solución cumple con sus requisitos de seguridad, cumplimiento y IA responsable.

### Microsoft Foundry Agent Service

En Azure, Foundry Agent Service ofrece una elección similar entre configuración y código. Elige un agente prompt cuando instrucciones, modelo y herramientas describen lo que necesitas. Elige un agente alojado cuando tu aplicación necesite proveer el marco y la orquestación.

| Tipo | Qué es | Quién lo ejecuta | Cuándo elegirlo |
| --- | --- | --- | --- |
| Agente prompt | Una configuración versionada de modelo, instrucciones y herramientas, invocada mediante la API Responses. | Foundry ejecuta la orquestación y el tiempo de ejecución. | Quieres el camino más rápido sin desplegar código de orquestación. |
| Agente prompt basado en voz | Un agente de voz en tiempo real conectado mediante Voice Live. | Foundry gestiona la orquestación de voz. | Necesitas interacciones habladas sin alojar la orquestación de voz. |
| Agente alojado | Tu código y marco, como Microsoft Agent Framework o LangGraph, ejecutándose en un contenedor. | Tú controlas la lógica del agente; Foundry provee el endpoint, identidad, escalado y observabilidad. | Necesitas tu propio marco, estado, middleware o orquestación multi-agente. Esta es la vía de implementación para el código de Agent Framework del curso. |

Llamar a Foundry no requiere un agente guardado. Llama directamente a la API Responses si tu aplicación provee el modelo, instrucciones y herramientas en cada petición. Mantén esta opción distinta de un agente prompt guardado: la definición del agente vive en tu aplicación en vez de en un recurso de agente versionado de Foundry.

> [!NOTE]
> Los flujos declarativos de Foundry (vista previa) se retiraron el 1 de diciembre de 2026. Usa orquestación basada en código con Microsoft Agent Framework en su lugar. Este retiro no afecta la orquestación basada en código en agentes alojados. Consulta la [guía de migración de flujos de trabajo](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — un tiempo de ejecución, no un nuevo tipo de agente

Un harness es el motor que rodea al modelo y ejecuta el ciclo del agente. El **harness Microsoft Copilot (vista previa)** decide el próximo paso en tiempo de ejecución, llama herramientas, aplica habilidades, trabaja con archivos en un sandbox y delega tareas a subagentes. Microsoft ejecuta ese ciclo y sandbox; tú provees el conocimiento, habilidades y herramientas.

**En Foundry (vista previa pública)**, anunciado el 28 de octubre de 2026, el harness es un tiempo de ejecución opcional para agentes prompt. Tu recurso sigue siendo un agente prompt y aún lo invocas mediante la API Responses. Seleccionar este tiempo de ejecución no convierte tu agente en un agente alojado.

Añade herramientas incorporadas para sistema de archivos, shell, web-fetch y subagentes, junto con herramientas MCP soportadas y habilidades reutilizables empaquetadas como carpetas con `SKILL.md`. Cada conversación recibe un espacio de trabajo sandbox separado. Conecta esta idea con [ingeniería de contexto en la Lección 12](../12-context-engineering/README.md): las habilidades dan al agente procedimientos reutilizables y contexto de soporte para su trabajo.

**En Copilot Studio (vista previa)**, el harness es una alternativa al harness estándar. Describe el agente en lenguaje natural en lugar de crear temas de conversación explícitos. Las habilidades reemplazan herramientas prompt, ganchos reemplazan temas y el intérprete de código está incorporado. La memoria (vista previa) añade contexto de interacciones previas; revisa [Lección 13](../13-agent-memory/README.md) para los conceptos subyacentes de memoria. Construir, probar, evaluar y usar estos agentes puede consumir Créditos Copilot mediante facturación basada en uso.

Verifica los límites de la vista previa antes de elegirlo. En Foundry, selecciona el harness solo al crear el agente; no puedes cambiar un agente existente, y no se soporta traer tu propio modelo. En Copilot Studio también eliges en la creación, pero la documentación actual soporta crear un agente con harness a partir de un agente con harness estándar; regresar no está soportado. No asumas que ambas plataformas tienen opciones de migración idénticas. Microsoft no recomienda la vista previa del harness Foundry para cargas de trabajo de producción.

### ¿Cuál debo elegir?

> P: Mi agente vive en Teams o Outlook, y quiero que Microsoft ejecute todo.
>
> R: Elige un agente declarativo usando el motor de Microsoft 365 Copilot.

> P: Quiero el agente gobernado más rápido en Azure.
>
> R: Empieza con un agente prompt de Foundry.

> P: Mi agente prompt necesita trabajo de múltiples pasos con archivos, herramientas y habilidades, y la vista previa es aceptable.
>
> R: Considera un agente prompt con el harness Microsoft Copilot (vista previa).

> P: Necesito mi propio marco, estado, middleware o orquestación multi-agente.
>
> R: Elige un agente alojado de Foundry.

> P: Necesito mis propios modelos y orquestación, pero los usuarios conocen el agente en Microsoft 365 Copilot.
>
> R: Elige un agente con motor personalizado.

Regla general: **¿Quieres que Microsoft ejecute el cerebro? Agente declarativo o prompt. ¿Necesitas controlar el cerebro? Agente con motor personalizado o alojado.** Aquí, "cerebro" significa orquestación, no solo selección de modelos.

### Comprobación de conocimientos

**1. ¿Es el harness Microsoft Copilot un nuevo tipo de agente?**

<details>
<summary>Respuesta</summary>

No. Es una elección de tiempo de ejecución; un agente prompt de Foundry sigue siendo un agente prompt.
</details>

**2. ¿Qué tipo de agente Foundry despliega código de Microsoft Agent Framework?**

<details>
<summary>Respuesta</summary>

Un agente alojado.
</details>

**3. ¿Qué tipo de agente Microsoft 365 usa el orquestador propio de Copilot?**

<details>
<summary>Respuesta</summary>

Un agente declarativo.
</details>

## ¿Puedo integrar mis herramientas existentes del ecosistema Azure directamente o necesito soluciones independientes?

La respuesta es sí, puedes integrar tus herramientas existentes del ecosistema Azure directamente con Microsoft Foundry Agent Service especialmente, ya que ha sido diseñado para trabajar sin problemas con otros servicios de Azure. Por ejemplo, podrías integrar Bing, Azure AI Search y Azure Functions. También hay una integración profunda con Microsoft Foundry.

Microsoft Agent Framework también se integra con servicios de Azure mediante `FoundryChatClient` e identidad Azure, permitiendo llamar servicios Azure directamente desde las herramientas de tu agente.

## Códigos de muestra

- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## ¿Tienes más preguntas sobre los frameworks de agentes de IA?

Únete al [Discord de Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conocer a otros estudiantes, asistir a horas de oficina y resolver tus dudas sobre agentes de IA.

## Referencias

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Descripción general de Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Comparación de agentes declarativos y con motor personalizado en Microsoft 365 Copilot</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Descripción general de Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Agentes prompt en Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Uso del harness Microsoft Copilot con agentes prompt (vista previa)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Anuncio del harness Microsoft Copilot en Foundry (28 de octubre de 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Harness Microsoft Copilot en Copilot Studio (vista previa)</a>

## Lección anterior

[Introducción a agentes de IA y casos de uso de agentes](../01-intro-to-ai-agents/README.md)

## Próxima lección

[Comprendiendo patrones de diseño ágente](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->