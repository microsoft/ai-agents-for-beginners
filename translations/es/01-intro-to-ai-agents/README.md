[![Introducción a los agentes de IA](../../../translated_images/es/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Haz clic en la imagen de arriba para ver el video de esta lección)_

# Introducción a los agentes de IA y casos de uso de los agentes

Te damos la bienvenida al **Agentes de IA para principiantes** curso! Este curso te proporciona los conocimientos básicos —y código funcional— para empezar a crear agentes de IA desde cero.

Ven a saludar en la <a href="https://discord.gg/kzRShWzttr" target="_blank">comunidad de Discord de Azure AI</a> — está llena de estudiantes y desarrolladores de IA que estarán encantados de responder tus preguntas.

Antes de empezar a crear, asegurémonos de que realmente entendemos qué *es* un agente de IA y cuándo tiene sentido usarlo.

---

## Introducción

En esta lección veremos:

- Qué son los agentes de IA y qué tipos existen
- Qué tipos de tareas son más adecuados para los agentes de IA
- Los componentes básicos que usarás al diseñar una solución agéntica

## Objetivos de aprendizaje

Al finalizar esta lección, podrás:

- Explicar qué es un agente de IA y en qué se diferencia de una solución de IA convencional
- Saber cuándo recurrir a un agente de IA (y cuándo no)
- Esbozar el diseño de una solución agéntica básica para un problema del mundo real

---

## Definición de los agentes de IA y tipos de agentes de IA

### ¿Qué son los agentes de IA?

Una forma sencilla de entenderlo es la siguiente:

> **Los agentes de IA son sistemas que permiten que los modelos de lenguaje grandes (MLG) realmente *hagan cosas* — al proporcionarles herramientas y conocimientos para actuar en el mundo, no solo responder a instrucciones.**

Veámoslo con un poco más de detalle:

- **Sistema** — Un agente de IA no es una sola cosa. Es un conjunto de componentes que trabajan en equipo. En esencia, todo agente tiene tres elementos:
  - **Entorno** — El espacio en el que trabaja el agente. En el caso de un agente de reservas de viajes, sería la propia plataforma de reservas.
  - **Sensores** — La manera en que el agente lee el estado actual de su entorno. Nuestro agente de viajes podría consultar la disponibilidad de hoteles o los precios de los vuelos.
  - **Actuadores** — La manera en que el agente actúa. El agente de viajes podría reservar una habitación, enviar una confirmación o cancelar una reserva.

![¿Qué son los agentes de IA?](../../../translated_images/es/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Modelos de lenguaje grandes** — Los agentes existían antes de los MLG, pero estos son los que hacen tan potentes a los agentes modernos. Pueden entender el lenguaje natural, razonar teniendo en cuenta el contexto y convertir una solicitud imprecisa del usuario en un plan de acción concreto.

- **Realizar acciones** — Sin un sistema de agentes, un MLG solo genera texto. Dentro de un sistema de agentes, el MLG puede realmente *ejecutar* pasos: buscar en una base de datos, llamar a una API o enviar un mensaje.

- **Acceso a herramientas** — Las herramientas que puede usar el agente dependen del (1) entorno en el que se ejecuta y de (2) lo que el desarrollador haya decidido proporcionarle. Un agente de viajes podría buscar vuelos, pero no editar los registros de clientes: todo depende de lo que conectes.

- **Memoria + conocimientos** — Los agentes pueden tener memoria a corto plazo (la conversación actual) y memoria a largo plazo (una base de datos de clientes, interacciones anteriores). El agente de viajes podría «recordar» que prefieres los asientos de ventanilla.

---

### Los distintos tipos de agentes de IA

No todos los agentes se crean de la misma manera. A continuación, presentamos los tipos principales usando como ejemplo continuo un agente de reservas de viajes:

| **Tipo de agente** | **Qué hace** | **Ejemplo de agente de viajes** |
|---|---|---|
| **Agentes de reflejo simples** | Siguen reglas codificadas de forma fija: sin memoria ni planificación. | Recibe un correo electrónico de queja → lo reenvía al servicio de atención al cliente. Eso es todo. |
| **Agentes de reflejo basados en modelos** | Mantienen un modelo interno del mundo y lo actualizan a medida que cambian las cosas. | Registran los precios históricos de los vuelos y señalan las rutas cuyos precios suben repentinamente. |
| **Agentes basados en objetivos** | Tienen un objetivo en mente y determinan paso a paso cómo alcanzarlo. | Reserva un viaje completo (vuelos, coche y hotel) desde tu ubicación actual hasta tu destino. |
| **Agentes basados en utilidad** | No solo encuentran *una* solución, sino que encuentran la *mejor* sopesando las ventajas y desventajas. | Equilibran el costo y la comodidad para encontrar el viaje que mejor se ajuste a tus preferencias. |
| **Agentes de aprendizaje** | Mejoran con el tiempo al aprender de los comentarios. | Ajustan futuras recomendaciones de reservas según los resultados de las encuestas posteriores al viaje. |
| **Agentes jerárquicos** | Un agente de alto nivel divide el trabajo en subtareas y las delega a agentes de nivel inferior. | Una solicitud para «cancelar el viaje» se divide en: cancelar el vuelo, cancelar el hotel y cancelar el alquiler del coche; cada tarea la gestiona un subagente. |
| **Sistemas multiagente (SMA)** | Varios agentes independientes que trabajan en equipo (o compiten). | Cooperativo: agentes distintos se encargan de hoteles, vuelos y entretenimiento. Competitivo: varios agentes compiten por reservar habitaciones de hotel al mejor precio. |

Las plataformas de Microsoft también clasifican a los agentes según quién ejecuta la orquestación, es decir, la lógica que decide qué paso se realiza a continuación. Estas opciones de plataforma son distintas de los tipos basados en el comportamiento descritos arriba: tu asistente de viajes podría usar la orquestación de Microsoft o tu propio código. Compara las opciones en [Resumen de los tipos de agentes de Microsoft en la lección 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Cuándo usar agentes de IA

Que *puedas* usar un agente de IA no significa que siempre *debas*. Estas son las situaciones en las que los agentes realmente destacan:

![¿Cuándo usar agentes de IA?](../../../translated_images/es/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Problemas abiertos** — Cuando los pasos para resolver un problema no se pueden programar de antemano. Necesitas que el MLG determine la ruta dinámicamente.
- **Procesos de varios pasos** — Tareas que requieren usar herramientas en varios turnos, no solo una búsqueda o generación.
- **Mejora con el tiempo** — Cuando quieres que el sistema se vuelva más inteligente a partir de los comentarios de los usuarios o de señales del entorno.

Analizaremos con más detalle cuándo (y cuándo *no*) usar agentes de IA en la lección **Creación de agentes de IA confiables** más adelante en el curso.

---

## Fundamentos de las soluciones agénticas

### Desarrollo de agentes

Lo primero que haces al crear un agente es definir *qué puede hacer* — sus herramientas, acciones y comportamientos.

En este curso, usamos **Microsoft Foundry Agent Service** como nuestra plataforma principal. Es compatible con:

- Modelos de proveedores como OpenAI, Mistral y Meta (Llama)
- Datos con licencia de proveedores como Tripadvisor
- Definiciones de herramientas estandarizadas de OpenAPI 3.0

### Patrones agénticos

Te comunicas con los MLG mediante instrucciones. Con los agentes, no siempre puedes redactar manualmente cada instrucción: el agente necesita actuar a lo largo de muchos pasos. Ahí es donde entran en juego los **patrones agénticos** . Son estrategias reutilizables para instruir y orquestar MLG de una forma más escalable y confiable.

Este curso se estructura en torno a los patrones agénticos más comunes y útiles.

### Marcos de trabajo agénticos

Los marcos de trabajo agénticos proporcionan a los desarrolladores plantillas, herramientas e infraestructura listas para crear agentes. Facilitan lo siguiente:

- Conectar herramientas y capacidades
- Observar lo que está haciendo el agente (y depurarlo cuando algo falla)
- Colaborar entre varios agentes

En este curso, nos centraremos en **Microsoft Agent Framework (MAF)** para crear agentes listos para producción.

---

## Ejemplos de código

Antes de ejecutar el cuaderno de Python, completa las [comprobaciones de configuración del curso e inicio de sesión](../00-course-setup/README.md#verify-your-setup). Basta con una cuenta personal de Microsoft que tenga acceso al proyecto de Foundry.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## ¿Tienes preguntas?

Únete al [Discord de Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conectar con otros estudiantes, asistir a horas de consulta y obtener respuestas de la comunidad a tus preguntas sobre agentes de IA.


---

## Prueba rápida de este agente (Opcional)

Una vez que aprendas a implementar agentes en la [Lección 16](../16-deploying-scalable-agents/README.md), puedes añadir una comprobación rápida del estado tras la implementación para el agente de esta lección `TravelAgent` con el catálogo listo para usar [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Consulta [`tests/README.md`](../tests/README.md) para saber cómo ejecutarla.

---

## Lección anterior

[Configuración del curso](../00-course-setup/README.md)

## Siguiente lección

[Exploración de los marcos de trabajo agénticos](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->