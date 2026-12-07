[![Introducción a los agentes de IA](../../../translated_images/es/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Haz clic en la imagen de arriba para ver el video de esta lección)_

# Introducción a los agentes de IA y casos de uso de los agentes

¡Te damos la bienvenida al curso **Agentes de IA para principiantes**! Este curso te proporciona los conocimientos fundamentales —y código funcional— para empezar a crear agentes de IA desde cero.

Ven a saludar en la <a href="https://discord.gg/kzRShWzttr" target="_blank">comunidad de Discord de Azure AI</a>: está llena de estudiantes y desarrolladores de IA que estarán encantados de responder tus preguntas.

Antes de empezar a crear, asegurémonos de entender bien qué *es* un agente de IA y cuándo tiene sentido usar uno.

---

## Introducción

En esta lección se explica:

- Qué son los agentes de IA y qué tipos existen
- Para qué tipos de tareas son más adecuados los agentes de IA
- Los componentes básicos que usarás al diseñar una solución agéntica

## Objetivos de aprendizaje

Al final de esta lección, deberías poder:

- Explicar qué es un agente de IA y en qué se diferencia de una solución de IA habitual
- Saber cuándo recurrir a un agente de IA (y cuándo no)
- Esbozar el diseño de una solución agéntica básica para un problema del mundo real

---

## Definición de los agentes de IA y tipos de agentes de IA

### ¿Qué son los agentes de IA?

Aquí tienes una forma sencilla de entenderlo:

> **Los agentes de IA son sistemas que permiten que los modelos de lenguaje grandes (LLM) realmente *hagan cosas*, al proporcionarles herramientas y conocimientos para actuar en el mundo, no solo responder a instrucciones.**

Analicemos esto un poco:

- **Sistema** — Un agente de IA no es una sola cosa. Es un conjunto de componentes que trabajan en conjunto. En esencia, todo agente tiene tres partes:
  - **Entorno** — El espacio en el que trabaja el agente. Para un agente de reservas de viajes, sería la propia plataforma de reservas.
  - **Sensores** — Cómo lee el agente el estado actual de su entorno. Nuestro agente de viajes podría consultar la disponibilidad de hoteles o los precios de los vuelos.
  - **Actuadores** — Cómo actúa el agente. El agente de viajes podría reservar una habitación, enviar una confirmación o cancelar una reserva.

![¿Qué son los agentes de IA?](../../../translated_images/es/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Modelos de lenguaje grandes** — Los agentes existían antes de los LLM, pero los LLM son lo que hace que los agentes modernos sean tan potentes. Pueden entender el lenguaje natural, razonar sobre el contexto y convertir una solicitud vaga del usuario en un plan de acción concreto.

- **Realizar acciones** — Sin un sistema de agentes, un LLM solo genera texto. Dentro de un sistema de agentes, el LLM puede *ejecutar* pasos de verdad: buscar en una base de datos, llamar a una API o enviar un mensaje.

- **Acceso a herramientas** — Las herramientas que puede usar el agente dependen de (1) el entorno en el que se ejecuta y (2) lo que el desarrollador haya decidido proporcionarle. Un agente de viajes podría buscar vuelos, pero no editar los registros de clientes: todo depende de lo que configures.

- **Memoria + conocimientos** — Los agentes pueden tener memoria a corto plazo (la conversación actual) y memoria a largo plazo (una base de datos de clientes, interacciones anteriores). El agente de viajes podría «recordar» que prefieres los asientos de ventanilla.

---

### Los distintos tipos de agentes de IA

No todos los agentes se crean de la misma manera. Aquí tienes un desglose de los tipos principales, usando como ejemplo recurrente un agente de reservas de viajes:

| **Tipo de agente** | **Qué hace** | **Ejemplo de agente de viajes** |
|---|---|---|
| **Agentes de reflejo simple** | Siguen reglas codificadas de forma rígida: sin memoria ni planificación. | Recibe un correo electrónico de queja → lo reenvía al servicio de atención al cliente. Y eso es todo. |
| **Agentes de reflejo basados en modelos** | Mantienen un modelo interno del mundo y lo actualizan a medida que cambian las cosas. | Registran los precios históricos de los vuelos y señalan las rutas que de repente se encarecen. |
| **Agentes basados en objetivos** | Tienen un objetivo en mente y determinan paso a paso cómo alcanzarlo. | Reservan un viaje completo (vuelos, coche y hotel) desde tu ubicación actual para llevarte a tu destino. |
| **Agentes basados en utilidad** | No solo encuentran *una* solución: encuentran la *mejor* al sopesar las ventajas y desventajas. | Equilibran el costo y la comodidad para encontrar el viaje que mejor se ajuste a tus preferencias. |
| **Agentes de aprendizaje** | Mejoran con el tiempo al aprender de los comentarios. | Ajustan las recomendaciones de futuras reservas en función de los resultados de las encuestas posteriores al viaje. |
| **Agentes jerárquicos** | Un agente de alto nivel divide el trabajo en subtareas y las delega a agentes de nivel inferior. | Una solicitud para «cancelar el viaje» se divide en: cancelar el vuelo, cancelar el hotel y cancelar el alquiler de coche; cada tarea la gestiona un subagente. |
| **Sistemas multiagente (MAS)** | Varios agentes independientes trabajan juntos (o compiten). | Cooperativo: distintos agentes se encargan de hoteles, vuelos y entretenimiento. Competitivo: varios agentes compiten para llenar habitaciones de hotel al mejor precio. |

Las plataformas de Microsoft también clasifican los agentes según quién ejecuta la orquestación, es decir, la lógica que decide qué paso se realiza a continuación. Estas opciones de plataforma son distintas de los tipos basados en el comportamiento anteriores: tu asistente de viajes podría usar la orquestación de Microsoft o tu propio código. Compara las opciones en [Tipos de agentes de Microsoft de un vistazo en la lección 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Cuándo usar agentes de IA

El hecho de que *puedas* usar un agente de IA no significa que siempre *debas* hacerlo. Estas son las situaciones en las que los agentes realmente destacan:

![¿Cuándo usar agentes de IA?](../../../translated_images/es/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Problemas abiertos** — Cuando los pasos para resolver un problema no se pueden programar de antemano. Necesitas que el LLM determine el camino de forma dinámica.
- **Procesos de varios pasos** — Tareas que requieren usar herramientas durante varios turnos, no solo una búsqueda o generación puntual.
- **Mejora continua** — Cuando quieres que el sistema se vuelva más inteligente a partir de los comentarios de los usuarios o las señales del entorno.

Profundizaremos en cuándo (y cuándo *no*) usar agentes de IA en la lección **Creación de agentes de IA confiables**, más adelante en el curso.

---

## Conceptos básicos de las soluciones agénticas

### Desarrollo de agentes

Lo primero que haces al crear un agente es definir *qué puede hacer*: sus herramientas, acciones y comportamientos.

En este curso, usamos **Microsoft Foundry Agent Service** como nuestra plataforma principal. Es compatible con:

- Modelos de proveedores como OpenAI, Mistral y Meta (Llama)
- Datos con licencia de proveedores como Tripadvisor
- Definiciones de herramientas OpenAPI 3.0 estandarizadas

### Patrones agénticos

Te comunicas con los LLM mediante instrucciones. Con los agentes, no siempre puedes redactar manualmente cada instrucción: el agente debe actuar a lo largo de muchos pasos. Ahí es donde entran en juego los **patrones agénticos**. Son estrategias reutilizables para indicar instrucciones y orquestar LLM de una manera más escalable y fiable.

Este curso está estructurado en torno a los patrones agénticos más comunes y útiles.

### Marcos agénticos

Los marcos agénticos ofrecen a los desarrolladores plantillas, herramientas e infraestructura listas para usar, para crear agentes. Facilitan:

- Conectar herramientas y funcionalidades
- Observar lo que hace el agente (y depurarlo cuando algo sale mal)
- Colaborar entre varios agentes

En este curso, nos centramos en **Microsoft Agent Framework (MAF)** para crear agentes listos para producción.

---

## Ejemplos de código

Antes de ejecutar el cuaderno de Python, completa [la configuración del curso y las comprobaciones de inicio de sesión](../00-course-setup/README.md#verify-your-setup). Basta con tener una cuenta personal de Microsoft con acceso al proyecto Foundry.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## ¿Tienes preguntas?

Únete a [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) para conectar con otros estudiantes, asistir a horas de consulta y obtener respuestas de la comunidad a tus preguntas sobre agentes de IA.


---

## Prueba de humo de este agente (opcional)

Cuando aprendas a implementar agentes en la [lección 16](../16-deploying-scalable-agents/README.md), podrás añadir una comprobación rápida del estado tras la implementación para el `TravelAgent` de esta lección usando el catálogo prediseñado [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Consulta [`tests/README.md`](../tests/README.md) para saber cómo ejecutarla.

---

## Lección anterior

[Configuración del curso](../00-course-setup/README.md)

## Lección siguiente

[Exploración de los marcos agénticos](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->