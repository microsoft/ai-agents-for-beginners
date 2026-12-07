[![Exploración de marcos de trabajo de agentes de IA](../../../translated_images/es/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Haz clic en la imagen de arriba para ver el video de esta lección)_

# Explora los marcos de trabajo de agentes de IA

Los marcos de trabajo de agentes de IA son plataformas de software diseñadas para simplificar la creación, implementación y administración de agentes de IA. Estos marcos proporcionan a los desarrolladores componentes, abstracciones y herramientas prediseñados que agilizan el desarrollo de sistemas de IA complejos.

Estos marcos ayudan a los desarrolladores a centrarse en los aspectos únicos de sus aplicaciones al proporcionar enfoques estandarizados para los desafíos habituales del desarrollo de agentes de IA. Mejoran la escalabilidad, la accesibilidad y la eficiencia al crear sistemas de IA.

## Introducción 

Esta lección cubrirá:

- ¿Qué son los marcos de trabajo de agentes de IA y qué permiten lograr a los desarrolladores?
- ¿Cómo pueden los equipos usarlos para crear prototipos, iterar y mejorar rápidamente las capacidades de sus agentes?
- ¿Cuáles son las diferencias entre los marcos de trabajo y las herramientas creados por Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> y <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- ¿Puedo integrar directamente mis herramientas del ecosistema de Azure existentes o necesito soluciones independientes?
- ¿Qué es Microsoft Foundry Agent Service y cómo me ayuda?
- ¿Qué tipos de agentes de Microsoft se adaptan a tus necesidades y cómo cambia el entorno de ejecución con el arnés de Microsoft Copilot (versión preliminar)?

## Objetivos de aprendizaje

Los objetivos de esta lección son ayudarte a comprender:

- La función de los marcos de trabajo de agentes de IA en el desarrollo de IA.
- Cómo aprovechar los marcos de trabajo de agentes de IA para crear agentes inteligentes.
- Las capacidades clave que habilitan los marcos de trabajo de agentes de IA.
- Las diferencias entre Microsoft Agent Framework y Microsoft Foundry Agent Service.
- Cómo elegir tipos de agentes de Microsoft según quién controla la orquestación y el entorno de ejecución, y distinguir un tipo de agente del arnés de Microsoft Copilot (versión preliminar).

## ¿Qué son los marcos de trabajo de agentes de IA y qué permiten hacer a los desarrolladores?

Los marcos de trabajo de IA tradicionales pueden ayudarte a integrar la IA en tus aplicaciones y mejorarlas de las siguientes maneras:

- **Personalización**: la IA puede analizar el comportamiento y las preferencias de los usuarios para ofrecer recomendaciones, contenido y experiencias personalizados.
Ejemplo: los servicios de streaming como Netflix usan la IA para sugerir películas y series basándose en el historial de visualización, lo que aumenta la participación y la satisfacción de los usuarios.
- **Automatización y eficiencia**: la IA puede automatizar tareas repetitivas, agilizar los flujos de trabajo y mejorar la eficiencia operativa.
Ejemplo: las aplicaciones de atención al cliente usan chatbots con IA para responder consultas habituales, reducir los tiempos de respuesta y liberar a los agentes humanos para que se ocupen de asuntos más complejos.
- **Mejora de la experiencia del usuario**: la IA puede mejorar la experiencia general del usuario al ofrecer funciones inteligentes como el reconocimiento de voz, el procesamiento del lenguaje natural y el texto predictivo.
Ejemplo: los asistentes virtuales como Siri y Google Assistant usan la IA para comprender y responder a comandos de voz, lo que facilita la interacción de los usuarios con sus dispositivos.

### Todo eso suena muy bien, ¿verdad? Entonces, ¿por qué necesitamos el marco de trabajo de agentes de IA?

Los marcos de trabajo de agentes de IA representan algo más que simples marcos de trabajo de IA. Están diseñados para permitir la creación de agentes inteligentes que puedan interactuar con los usuarios, otros agentes y el entorno para alcanzar objetivos específicos. Estos agentes pueden exhibir un comportamiento autónomo, tomar decisiones y adaptarse a condiciones cambiantes. Veamos algunas capacidades clave que habilitan los marcos de trabajo de agentes de IA:

- **Colaboración y coordinación entre agentes**: permiten crear varios agentes de IA que pueden trabajar juntos, comunicarse y coordinarse para resolver tareas complejas.
- **Automatización y administración de tareas**: proporcionan mecanismos para automatizar flujos de trabajo de varios pasos, delegar tareas y administrar dinámicamente las tareas entre agentes.
- **Comprensión contextual y adaptación**: dotan a los agentes de la capacidad de comprender el contexto, adaptarse a entornos cambiantes y tomar decisiones basadas en información en tiempo real.

En resumen, los agentes te permiten hacer más, llevar la automatización al siguiente nivel y crear sistemas más inteligentes que puedan adaptarse y aprender de su entorno.

## ¿Cómo crear prototipos, iterar y mejorar rápidamente las capacidades del agente?

Este es un entorno en rápida evolución, pero hay algunos elementos comunes a la mayoría de los marcos de trabajo de agentes de IA que pueden ayudarte a crear prototipos e iterar rápidamente, concretamente, componentes modulares, herramientas colaborativas y aprendizaje en tiempo real. Veámoslos:

- **Usa componentes modulares**: los SDK de IA ofrecen componentes prediseñados, como conectores de IA y memoria, llamadas a funciones mediante lenguaje natural o complementos de código, plantillas de indicaciones y mucho más.
- **Aprovecha las herramientas colaborativas**: diseña agentes con roles y tareas específicos para que puedan probar y perfeccionar flujos de trabajo colaborativos.
- **Aprende en tiempo real**: implementa ciclos de retroalimentación en los que los agentes aprendan de las interacciones y ajusten su comportamiento dinámicamente.

### Usa componentes modulares

Los SDK como Microsoft Agent Framework ofrecen componentes prediseñados, como conectores de IA, definiciones de herramientas y administración de agentes.

**Cómo pueden usarlos los equipos**: los equipos pueden ensamblar rápidamente estos componentes para crear un prototipo funcional sin empezar desde cero, lo que permite experimentar e iterar rápidamente.

**Cómo funciona en la práctica**: puedes usar un analizador prediseñado para extraer información de la entrada del usuario, un módulo de memoria para almacenar y recuperar datos y un generador de indicaciones para interactuar con los usuarios, todo ello sin tener que crear estos componentes desde cero.

**Código de ejemplo**. Veamos un ejemplo de cómo puedes usar Microsoft Agent Framework con `FoundryChatClient` para que el modelo responda a las entradas del usuario mediante llamadas a herramientas:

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

En este ejemplo puedes ver cómo aprovechar un analizador prediseñado para extraer información clave de la entrada del usuario, como el origen, el destino y la fecha de una solicitud de reserva de vuelo. Este enfoque modular te permite centrarte en la lógica de alto nivel.

### Aprovecha las herramientas colaborativas

Los marcos de trabajo como Microsoft Agent Framework facilitan la creación de varios agentes que pueden trabajar juntos.

**Cómo pueden usarlos los equipos**: los equipos pueden diseñar agentes con roles y tareas específicos para probar y perfeccionar flujos de trabajo colaborativos, así como mejorar la eficiencia general del sistema.

**Cómo funciona en la práctica**: puedes crear un equipo de agentes donde cada agente tenga una función especializada, como recuperar datos, analizarlos o tomar decisiones. Estos agentes pueden comunicarse y compartir información para alcanzar un objetivo común, como responder a una consulta de un usuario o completar una tarea.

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

En el código anterior puedes ver cómo crear una tarea que implique que varios agentes trabajen juntos para analizar datos. Cada agente realiza una función específica y la tarea se ejecuta coordinando a los agentes para lograr el resultado deseado. Al crear agentes dedicados con roles especializados, puedes mejorar la eficiencia y el rendimiento de las tareas.

### Aprende en tiempo real

Los marcos de trabajo avanzados ofrecen capacidades de comprensión contextual y adaptación en tiempo real.

**Cómo pueden usarlos los equipos**: los equipos pueden implementar ciclos de retroalimentación en los que los agentes aprendan de las interacciones y ajusten su comportamiento dinámicamente, lo que permite mejorar y perfeccionar continuamente sus capacidades.

**Cómo funciona en la práctica**: los agentes pueden analizar los comentarios de los usuarios, los datos del entorno y los resultados de las tareas para actualizar su base de conocimientos, ajustar sus algoritmos de toma de decisiones y mejorar su rendimiento con el tiempo. Este proceso de aprendizaje iterativo permite que los agentes se adapten a las condiciones cambiantes y a las preferencias de los usuarios, lo que aumenta la eficacia general del sistema.

## ¿Cuáles son las diferencias entre Microsoft Agent Framework y Microsoft Foundry Agent Service?

Hay muchas formas de comparar estos enfoques, pero veamos algunas diferencias clave en cuanto a su diseño, capacidades y casos de uso previstos:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework proporciona SDK para crear agentes y flujos de trabajo multiagente. `FoundryChatClient` conecta tu aplicación con una implementación de modelo en un proyecto de Foundry; no crea ni publica un agente administrado por Foundry. El código y las herramientas se ejecutan en el proceso que realiza la llamada, y la identidad de Azure proporciona acceso sin claves.

**Casos de uso**: crear agentes de IA listos para producción que usen herramientas, flujos de trabajo de varios pasos y escenarios de integración empresarial.

Estos son algunos conceptos fundamentales importantes de Microsoft Agent Framework:

- **Agentes**. `FoundryChatClient` es el cliente del modelo. Al llamar a `provider.as_agent()`, se crea un agente de Agent Framework en tu aplicación, configurado con un nombre, instrucciones y herramientas. El agente puede:
  - **Procesar mensajes de los usuarios** y generar respuestas usando una implementación de modelo en tu proyecto de Foundry.
  - **Llamar a herramientas** automáticamente según el contexto de la conversación.
  - **Continuar una conversación** cuando tu aplicación reutiliza el mismo hilo.

  Aquí tienes un fragmento de código que muestra cómo crear un agente:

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

    thread = agent.get_new_thread()
    response = await agent.run("Hello, World!", thread=thread)
    print(response.text)

    follow_up = await agent.run("Can you expand on that?", thread=thread)
    print(follow_up.text)
    ```

- **Herramientas**. El marco de trabajo admite definir herramientas como funciones de Python que el agente puede invocar automáticamente. Las herramientas se registran al crear el agente:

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

- **Coordinación multiagente**. Puedes crear varios agentes con distintas especializaciones y coordinar su trabajo:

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

- **Integración de identidad de Azure**. El marco de trabajo usa `AzureCliCredential` (o `DefaultAzureCredential`) para una autenticación segura y sin claves, lo que elimina la necesidad de administrar directamente las claves de API.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (antes Azure AI Agent Service) es una plataforma administrada para crear, implementar y escalar agentes. Admite agentes de indicaciones, agentes de indicaciones basados en voz y agentes hospedados, con modelos y herramientas compatibles de Microsoft Foundry.

Foundry proporciona identidad, escalado y observabilidad. El tipo de agente que elijas determina si Foundry administra la orquestación o ejecuta tu propio código de agente.

El cuaderno principal de Python ejecuta el agente en tu kernel y envía solicitudes a la API Responses del proyecto. Para ejecutar el agente en Foundry, crea un agente de indicaciones administrado o implementa el código de tu marco de trabajo como agente hospedado.

### Crea un agente de indicaciones administrado

A diferencia de `provider.as_agent()`, `project.agents.create_version()` guarda una definición con versiones en tu proyecto. Este ejemplo usa la configuración de [Configuración del curso](../00-course-setup/README.md). Le hace dos preguntas a un asistente de menú en la misma conversación y, a continuación, elimina la conversación y la versión que creó.

```python
import os
from uuid import uuid4

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import PromptAgentDefinition
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
tenant_id = os.getenv("AZURE_TENANT_ID", "").strip()
credential = AzureCliCredential(tenant_id=tenant_id) if tenant_id else AzureCliCredential()
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    agent = project.agents.create_version(
        agent_name=f"menu-host-{uuid4().hex[:8]}",
        definition=PromptAgentDefinition(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            instructions="Answer questions about today's menu: clam chowder, Cobb salad and chai tea.",
        ),
    )
    try:
        with project.get_openai_client(agent_name=agent.name) as client:
            conversation = client.conversations.create()
            try:
                for question in ("What is today's soup?", "Which drink goes with it?"):
                    reply = client.responses.create(
                        input=question,
                        conversation=conversation.id,
                    )
                    print(reply.output_text)
            finally:
                client.conversations.delete(conversation.id)
    finally:
        project.agents.delete(agent_name=agent.name)
```

### Crea un agente de indicaciones con el arnés de Microsoft Copilot (versión preliminar)

El arnés es un entorno de ejecución opcional para un **nuevo agente de indicaciones**, no otro tipo de agente. Ejecuta el [ejemplo de creación e invocación del arnés](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) desde la raíz del repositorio después de completar la [Configuración del curso](../00-course-setup/README.md). Usa el punto de conexión del proyecto y la implementación del modelo en `.env`, crea un agente de indicaciones con un nombre único, lo invoca mediante un cliente de Responses específico del agente y, después, elimina la conversación y el agente.

El ejemplo le pide al arnés que cree y lea un itinerario ficticio en su espacio de trabajo aislado. Las herramientas integradas del espacio de trabajo están habilitadas de forma predeterminada, pero la disponibilidad de modelos y herramientas depende de la región del proyecto y de las directivas del servicio. El proyecto necesita el rol **Foundry User**, y el modelo debe admitir el razonamiento y las llamadas a herramientas en una región compatible con el arnés. Las características en versión preliminar pueden cambiar, y Microsoft no recomienda el uso en producción de la versión preliminar del arnés de Foundry. El arnés requiere una conversación explícita y el punto de conexión específico del agente; no lo sustituyas por el punto de conexión Responses del proyecto ni por `previous_response_id`.

### Implementa un agente hospedado

Un agente hospedado ejecuta el código de tu marco de trabajo en Foundry. A diferencia del ejemplo del agente de indicaciones anterior, esta opción empaqueta e implementa código de aplicación, y requiere el rol **Foundry Project Manager**, un proyecto/modelo compatible y requisitos previos para agentes hospedados, como Application Insights. Sigue la [guía de inicio rápido para agentes hospedados](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) y su [ejemplo de Microsoft Agent Framework Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) para ver un flujo de trabajo actualizado de principio a fin que incluya creación, implementación, invocación y limpieza.

El [host de LangGraph Responses de la lección 14](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) muestra cómo el código de un marco de trabajo puede servir el protocolo Responses localmente; por sí solo, no es una implementación en Foundry. Consulta la [lección 16](../16-deploying-scalable-agents/README.md) para ver patrones de implementación en producción.

### Conceptos fundamentales

- **Versión del agente**: el modelo, las instrucciones y las herramientas almacenados en Foundry. Hacer referencia al agente por su nombre permite que el servicio use esa definición en cada turno.
- **Conversación**: el historial del lado del servicio que comparten ambas llamadas. Reutilizar su ID permite que el asistente de menú comprenda a qué se refiere «eso».
- **Respuesta**: el resultado de un turno, que puede incluir texto y llamadas a herramientas. Lee `output_text` para obtener una respuesta de texto.

Consulta la [guía de inicio rápido para agentes de indicaciones de Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) para conocer el ciclo de vida del servicio y ver ejemplos en otros lenguajes.

**Casos de uso**: Microsoft Foundry Agent Service está diseñado para aplicaciones empresariales que requieren una implementación de agentes de IA segura, escalable y flexible.

## ¿Cuál es la diferencia entre estos enfoques?
 
Parece que hay cierto solapamiento, pero existen algunas diferencias clave en cuanto a su diseño, capacidades y casos de uso previstos:
 
- **Microsoft Agent Framework (MAF)**: es un SDK listo para producción para crear agentes de IA. Proporciona una API simplificada para crear agentes con llamadas a herramientas, administración de conversaciones e integración con la identidad de Azure.
- **Microsoft Foundry Agent Service**: es una plataforma y un servicio de implementación de agentes en Microsoft Foundry. Ofrece conectividad integrada con servicios como Azure OpenAI, Azure AI Search, Bing Search y la ejecución de código.
 
¿Aún no sabes cuál elegir?

### Casos de uso
 
Veamos si podemos ayudarte repasando algunos casos de uso habituales:
 
> P: Estoy creando aplicaciones de agentes de IA para producción y quiero empezar rápidamente
>

>R: Microsoft Agent Framework es una excelente opción. Proporciona una API sencilla e idiomática de Python mediante `FoundryChatClient` que te permite definir agentes con herramientas e instrucciones en solo unas pocas líneas de código.

>P: Necesito una implementación de nivel empresarial con integraciones de Azure como Search y ejecución de código
>
> R: Microsoft Foundry Agent Service es la opción más adecuada. Es un servicio de plataforma que ofrece capacidades integradas para varios modelos, Azure AI Search, Bing Search y Azure Functions. Facilita la creación de agentes en Foundry Portal y su implementación a escala.
 
> P: Sigo confundido, dame solo una opción
>
> R: Empieza con Microsoft Agent Framework para crear tus agentes y, luego, usa Microsoft Foundry Agent Service cuando necesites implementarlos y escalarlos en producción. Este enfoque te permite iterar rápidamente en la lógica de tus agentes y, al mismo tiempo, tener una ruta clara para la implementación empresarial.
 
Resumamos las diferencias clave en una tabla:

| Marco de trabajo | Enfoque | Conceptos principales | Casos de uso |
| --- | --- | --- | --- |
| Microsoft Agent Framework | SDK de agentes simplificado con llamadas a herramientas | Agentes, herramientas, Azure Identity | Creación de agentes de IA, uso de herramientas, flujos de trabajo de varios pasos |
| Microsoft Foundry Agent Service | Modelos flexibles, seguridad empresarial, generación de código, llamadas a herramientas | Modularidad, colaboración, orquestación de procesos | Implementación segura, escalable y flexible de agentes de IA |

## Tipos de agentes de Microsoft de un vistazo

Microsoft clasifica los agentes por plataforma, por lo que una misma palabra puede describir distintas opciones. Empieza con una pregunta: **¿quién es responsable de la orquestación y el entorno de ejecución: Microsoft o tú?** La orquestación significa decidir qué ocurre después: llamar a un modelo, usar una herramienta o delegar trabajo. El entorno de ejecución es el entorno que lleva a cabo esos pasos.

Mantén esa pregunta separada de los tipos de agentes basados en el comportamiento de la Lección 01. Un asistente de viajes basado en objetivos podría usar varias plataformas diferentes de Microsoft. Aquí, eliges cómo crearlo y ejecutarlo, no cambias su objetivo. Primero decide cuánto de la ejecución del agente necesitas controlar y, luego, compara las opciones de plataforma.

### Microsoft 365 Copilot

Si tus usuarios trabajan en Microsoft 365 Copilot, elige entre ampliar el propio motor de Copilot y conectar un agente con su propio motor. Ambos enfoques pueden poner un agente donde trabaja la gente; la diferencia importante es quién controla sus modelos y su orquestación.

| Tipo | Qué es | Quién lo ejecuta | Crear con |
| --- | --- | --- | --- |
| Agente declarativo | Añade tus instrucciones, conocimientos y acciones al orquestador y los modelos de Copilot. Hereda los requisitos de seguridad, cumplimiento y de IA responsable de Microsoft 365. | Microsoft ejecuta el motor en Microsoft 365. No se necesita alojamiento adicional para el agente. | Agent Builder o Copilot Studio; Work IQ Dev Tools es la recomendación actual para los escenarios de desarrollo profesional admitidos. |
| Agente de motor personalizado | Te permite elegir modelos, orquestación, conocimientos y habilidades para escenarios complejos, autónomos o entre agentes. | El motor que elijas se ejecuta fuera de la orquestación integrada de Copilot. Las soluciones personalizadas requieren alojamiento fuera de Microsoft 365; Copilot Studio ofrece una opción administrada. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

No elijas solo según la aplicación donde aparece el agente. Una experiencia en Teams o Outlook no significa automáticamente que sea un agente declarativo. Si necesitas tus propios modelos y orquestación detrás de esa experiencia, considera en su lugar un agente de motor personalizado. Con un motor personalizado, también eres responsable de asegurarte de que tu solución cumpla sus requisitos de seguridad, cumplimiento e IA responsable.

### Microsoft Foundry Agent Service

En Azure, Foundry Agent Service ofrece una opción similar entre configuración y código. Elige un agente de indicaciones cuando las instrucciones, un modelo y las herramientas describan lo que necesitas. Elige un agente hospedado cuando tu aplicación necesite proporcionar el marco de trabajo y la orquestación.

| Tipo | Qué es | Quién lo ejecuta | Elígelo cuando |
| --- | --- | --- | --- |
| Agente de indicaciones | Una configuración versionada de modelo, instrucciones y herramientas, invocada mediante la Responses API. | Foundry ejecuta la orquestación y el entorno de ejecución. | Quieres la ruta más rápida sin implementar código de orquestación. |
| Agente de indicaciones con Microsoft Copilot harness (versión preliminar) | El mismo tipo de agente de indicaciones, con un entorno de ejecución de harness administrado opcional. | Foundry ejecuta el harness y su espacio de trabajo aislado. | Necesitas trabajo admitido de varios pasos con archivos, herramientas o habilidades, y aceptas las limitaciones de la versión preliminar. |
| Agente de indicaciones basado en voz | Un agente de voz en tiempo real conectado mediante Voice Live. | Foundry administra la orquestación de voz. | Necesitas interacciones por voz sin hospedar la orquestación de voz. |
| Agente hospedado | Tu código y marco de trabajo, como Microsoft Agent Framework o LangGraph, ejecutándose en un contenedor. | Tú eres responsable de la lógica del agente; Foundry proporciona el punto de conexión, la identidad, el escalado y la observabilidad. | Necesitas tu propio marco de trabajo, estado, middleware u orquestación multiagente. Esta es la ruta de implementación para el código de Agent Framework del curso. |

Llamar a Foundry no requiere un agente guardado. Llama directamente a Responses API si tu aplicación proporciona el modelo, las instrucciones y las herramientas en cada solicitud. Distingue esta opción de un agente de indicaciones guardado: la definición del agente reside en tu aplicación, no en un recurso de agente versionado de Foundry.

> [!NOTE]
> Los flujos de trabajo declarativos de Foundry (versión preliminar) se retiraron el 1 de diciembre de 2026. En su lugar, usa la orquestación basada en código con Microsoft Agent Framework. Esta retirada no afecta a la orquestación basada en código en agentes hospedados. Consulta la [guía de migración de flujos de trabajo](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness: un entorno de ejecución, no un nuevo tipo de agente

Un harness es el motor que rodea al modelo y ejecuta el ciclo del agente. **Microsoft Copilot harness (versión preliminar)** decide el siguiente paso en tiempo de ejecución, llama a herramientas, aplica habilidades, trabaja con archivos en un entorno aislado y delega tareas en subagentes. Microsoft ejecuta ese ciclo y ese entorno aislado; tú proporcionas los conocimientos, las habilidades y las herramientas.

**En Foundry (versión preliminar pública)**, anunciado el 28 de octubre de 2026, el harness es un entorno de ejecución opcional para los agentes de indicaciones. Tu recurso sigue siendo un agente de indicaciones y sigues invocándolo mediante Responses API. Seleccionar este entorno de ejecución no convierte tu agente en un agente hospedado.

Añade herramientas integradas de sistema de archivos, shell, obtención de contenido web y subagentes, además de herramientas MCP compatibles y habilidades reutilizables empaquetadas como carpetas con `SKILL.md`. Cada conversación tiene un espacio de trabajo aislado independiente. Relaciona esta idea con la [ingeniería de contexto de la Lección 12](../12-context-engineering/README.md): las habilidades proporcionan al agente procedimientos reutilizables y contexto de apoyo para su trabajo.

**En Copilot Studio (versión preliminar)**, el harness es una alternativa al harness estándar. Describe el agente en lenguaje natural en lugar de crear temas de conversación explícitos. Las habilidades reemplazan las herramientas de indicaciones, los hooks reemplazan los temas y el intérprete de código está integrado. La memoria (versión preliminar) añade contexto de interacciones anteriores; consulta la [Lección 13](../13-agent-memory/README.md) para conocer los conceptos de memoria subyacentes. La creación, prueba, evaluación y uso de estos agentes pueden consumir créditos de Copilot mediante la facturación basada en el uso.

Comprueba las limitaciones de la versión preliminar antes de elegirla. En Foundry, selecciona el harness solo al crear el agente; no puedes cambiar uno existente y no se admite el uso de tu propio modelo. En Copilot Studio, también lo eliges al crear el agente, pero la documentación actual permite crear un agente con harness a partir de un agente con harness estándar; no se admite la transferencia en sentido contrario. No des por sentado que las dos plataformas tienen las mismas opciones de migración. Microsoft no recomienda el harness de Foundry en versión preliminar para cargas de trabajo de producción.

### ¿Cuál debería elegir?

> P: Mi agente está en Teams o Outlook y quiero que Microsoft lo ejecute todo.
>
> R: Elige un agente declarativo que use el motor de Microsoft 365 Copilot.

> P: Quiero el agente gobernado más rápido en Azure.
>
> R: Empieza con un agente de indicaciones de Foundry.

> P: Mi agente de indicaciones necesita trabajo de varios pasos con archivos, herramientas y habilidades, y me parece bien que sea una versión preliminar.
>
> R: Considera un agente de indicaciones con Microsoft Copilot harness (versión preliminar).

> P: Necesito mi propio marco de trabajo, estado, middleware u orquestación multiagente.
>
> R: Elige un agente hospedado de Foundry.

> P: Necesito mis propios modelos y orquestación, pero los usuarios interactúan con el agente en Microsoft 365 Copilot.
>
> R: Elige un agente de motor personalizado.

Regla general: **¿Quieres que Microsoft ejecute el cerebro? Agente declarativo o de indicaciones. ¿Necesitas controlar el cerebro? Motor personalizado o agente hospedado.** Aquí, «cerebro» significa orquestación, no solo selección de modelos.

### Comprueba tus conocimientos

**1. ¿Microsoft Copilot harness es un nuevo tipo de agente?**

<details>
<summary>Respuesta</summary>

No. Es una opción de entorno de ejecución; un agente de indicaciones de Foundry sigue siendo un agente de indicaciones.
</details>

**2. ¿Qué tipo de agente de Foundry implementa código de Microsoft Agent Framework?**

<details>
<summary>Respuesta</summary>

Un agente hospedado.
</details>

**3. ¿Qué tipo de agente de Microsoft 365 usa el propio orquestador de Copilot?**

<details>
<summary>Respuesta</summary>

Un agente declarativo.
</details>

## ¿Puedo integrar directamente las herramientas de mi ecosistema de Azure existente o necesito soluciones independientes?

La respuesta es sí: puedes integrar directamente las herramientas de tu ecosistema de Azure existente, especialmente con Microsoft Foundry Agent Service, ya que se ha creado para funcionar sin problemas con otros servicios de Azure. Por ejemplo, podrías integrar Bing, Azure AI Search y Azure Functions. También cuenta con una integración profunda con Microsoft Foundry.

Microsoft Agent Framework también se integra con los servicios de Azure mediante `FoundryChatClient` y Azure identity, lo que te permite llamar directamente a los servicios de Azure desde las herramientas de tu agente.

## Códigos de ejemplo

Para el cuaderno de Foundry, completa las [comprobaciones de configuración e inicio de sesión del curso](../00-course-setup/README.md#verify-your-setup). El cuaderno independiente de Azure OpenAI llama directamente a un modelo; que se ejecute correctamente no comprueba el acceso a tu proyecto de Foundry.

- Ejercicio en el portal: [Crear un agente en Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Crear e invocar un agente de indicaciones de Foundry con Copilot harness (versión preliminar)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Implementar un agente hospedado de Agent Framework](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## ¿Tienes más preguntas sobre los marcos de trabajo de agentes de IA?

Únete a [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) para conocer a otros estudiantes, asistir a las sesiones de consulta y obtener respuestas a tus preguntas sobre agentes de IA.

## Referencias

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Introducción a Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Comparar los agentes declarativos y de motor personalizado de Microsoft 365 Copilot</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Introducción a Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Agentes de indicaciones en Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Implementar un agente hospedado</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Ejemplo de agente hospedado de Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Usar Microsoft Copilot harness con agentes de indicaciones (versión preliminar)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Anuncio de Microsoft Copilot harness en Foundry (28 de octubre de 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness en Copilot Studio (versión preliminar)</a>

## Lección anterior

[Introducción a los agentes de IA y casos de uso de agentes](../01-intro-to-ai-agents/README.md)

## Lección siguiente

[Comprender los patrones de diseño agéntico](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->