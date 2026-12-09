# Crear un agente en Microsoft Foundry

En este ejercicio, crearás un agente de prompts en un proyecto de Microsoft Foundry y lo probarás con información ficticia sobre vuelos. Foundry almacena una versión del modelo, las instrucciones y las herramientas, y luego ejecuta el ciclo del agente de prompts cuando lo invocas. Este ejercicio no se conecta con una aerolínea real ni reserva vuelos.

## Requisitos previos

- Una suscripción de Azure y un proyecto de Microsoft Foundry con un modelo de chat implementado.
- El rol **Foundry User** en el proyecto. Sigue [Configuración del curso](../00-course-setup/README.md) para iniciar sesión y verificar el acceso.
- Una implementación de modelo disponible en la región de tu proyecto. Las llamadas al modelo pueden generar cargos.

## Crear un agente de prompts

1. Abre [Microsoft Foundry](https://ai.azure.com) y selecciona tu proyecto.
2. En la página principal del proyecto, en **Crear un agente**, selecciona **Crear un agente**.
3. Escribe un nombre único para el agente, como `flight-assistant-demo`.
4. Elige un modelo implementado.
5. Añade instrucciones como:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Selecciona **Crear** para abrir el área de juegos del agente. Revisa y guarda la definición del agente si se te solicita.

## Probar una conversación de varios turnos

1. Pregunta: `What time does Northstar 204 depart?`
2. Haz una pregunta de seguimiento: `Which cities does it connect?`
3. Confirma que el agente responda basándose en las instrucciones ficticias y que entienda la pregunta de seguimiento dentro de la misma conversación.

El agente no dispone de datos de vuelos en tiempo real. Sus respuestas muestran cómo se comporta un agente de indicaciones respaldado por instrucciones; no son información de viajes.

## Prueba la versión preliminar del arnés de Microsoft Copilot

El harness de Microsoft Copilot es un entorno de ejecución opcional para un **nuevo agente de indicaciones**, no un tipo de agente independiente. Para probarlo en el portal, crea otro agente de indicaciones y selecciona **Usar el harness de Microsoft Copilot** durante la creación. No puedes cambiar un agente existente a este entorno de ejecución en la versión preliminar actual.

El proyecto debe estar en una región compatible y tener un modelo que admita razonamiento y llamadas a herramientas. La versión preliminar habilita de forma predeterminada las herramientas de espacio de trabajo aislado, sujetas a las políticas del servicio y de la organización. Prueba con datos ficticios, consulta las limitaciones de la versión preliminar en la [guía del entorno de pruebas de Copilot](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness) y no uses esta versión preliminar para cargas de trabajo de producción.

Para la ruta del SDK, consulta el [ejemplo ejecutable del entorno de prueba del agente de prompts](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py). Crea un agente con un nombre único, lo invoca a través de un endpoint de Responses con alcance de agente y elimina la conversación y el agente.

## Elige un agente alojado cuando necesites tu propio código

Un agente alojado es una ruta de implementación diferente: tú proporcionas el código de la aplicación y el framework, y Foundry ejecuta el servicio resultante. La implementación requiere permisos adicionales en el proyecto y la configuración del servicio; una definición de agente de solicitudes o un `ResponsesHostServer` local por sí solos no implementan código.

Sigue la [guía de inicio rápido actual del agente alojado](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) y su [ejemplo de Responses de Microsoft Agent Framework](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Documenta los permisos del proyecto, los requisitos previos del modelo y el seguimiento, la implementación, la invocación y la limpieza. Para conocer la diferencia entre los agentes locales del framework y los agentes implementados, consulta la [Lección 16](../16-deploying-scalable-agents/README.md).

## Limpiar

Elimina solo el agente de demostración que creaste si ya no lo necesitas. Conserva el proyecto compartido y la implementación del modelo si otros cursos o estudiantes los utilizan. El ejemplo del entorno de pruebas del SDK elimina automáticamente la versión y la conversación que creó.

## Lecturas adicionales

- [Crear un agente de prompts](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Agentes de prompts en Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [Usar el harness de Microsoft Copilot con agentes de prompts (versión preliminar)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Implementar un agente hospedado](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Control de acceso basado en roles de Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->