[![Introducción a los Agentes de IA](../../../translated_images/es/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Haz clic en la imagen de arriba para ver el video de esta lección)_

# Introducción a los Agentes de IA y Casos de Uso de Agentes

¡Bienvenido al curso **Agentes de IA para Principiantes**! Este curso te ofrece el conocimiento fundamental — y código real funcional — para comenzar a construir Agentes de IA desde cero.

Ven a saludar en la <a href="https://discord.gg/kzRShWzttr" target="_blank">Comunidad de Discord Azure AI</a> — está llena de estudiantes y creadores de IA que están felices de responder preguntas.

Antes de comenzar a construir, asegurémonos de que realmente entendemos qué es un Agente de IA y cuándo tiene sentido usar uno.

---

## Introducción

Esta lección cubre:

- Qué son los Agentes de IA y los diferentes tipos que existen
- Para qué tipos de tareas son más adecuados los Agentes de IA
- Los bloques básicos que usarás al diseñar una solución Agente

## Objetivos de aprendizaje

Al final de esta lección, deberías ser capaz de:

- Explicar qué es un Agente de IA y cómo se diferencia de una solución de IA común
- Saber cuándo recurrir a un Agente de IA (y cuándo no)
- Esbozar un diseño básico de solución Agente para un problema del mundo real

---

## Definición de Agentes de IA y Tipos de Agentes de IA

### ¿Qué son los Agentes de IA?

Aquí hay una forma sencilla de pensarlo:

> **Los Agentes de IA son sistemas que permiten a los Modelos de Lenguaje Grandes (LLMs) realmente *hacer cosas* — dándoles herramientas y conocimiento para actuar en el mundo, no solo responder a indicaciones.**

Desglosemos un poco eso:

- **Sistema** — Un Agente de IA no es solo una cosa. Es una colección de partes que trabajan juntas. En su núcleo, cada agente tiene tres componentes:
  - **Entorno** — El espacio en el que trabaja el agente. Para un agente de reservaciones de viajes, este sería la plataforma de reservaciones misma.
  - **Sensores** — Cómo el agente lee el estado actual de su entorno. Nuestro agente de viajes podría verificar la disponibilidad de hoteles o precios de vuelos.
  - **Actuadores** — Cómo el agente toma acción. El agente de viajes podría reservar una habitación, enviar una confirmación o cancelar una reserva.

![¿Qué son los Agentes de IA?](../../../translated_images/es/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Modelos de Lenguaje Grandes** — Los agentes existían antes de los LLMs, pero los LLMs son lo que hacen que los agentes modernos sean tan poderosos. Pueden entender lenguaje natural, razonar sobre el contexto y convertir una solicitud vaga del usuario en un plan concreto de acción.

- **Ejecutar Acciones** — Sin un sistema de agente, un LLM solo genera texto. Dentro de un sistema de agente, el LLM puede realmente *ejecutar* pasos — buscar en una base de datos, llamar a una API, enviar un mensaje.

- **Acceso a Herramientas** — Las herramientas que el agente puede usar dependen de (1) el entorno donde se ejecuta y (2) lo que el desarrollador decidió darle. Un agente de viajes podría buscar vuelos pero no editar registros de clientes — todo depende de lo que conectes.

- **Memoria + Conocimiento** — Los agentes pueden tener memoria a corto plazo (la conversación actual) y memoria a largo plazo (una base de datos de clientes, interacciones pasadas). El agente de viajes podría "recordar" que prefieres asientos junto a la ventana.

---

### Los Diferentes Tipos de Agentes de IA

No todos los agentes se construyen igual. Aquí tienes un desglose de los principales tipos, usando un agente de reservaciones de viajes como ejemplo continuo:

| **Tipo de Agente** | **Qué Hace** | **Ejemplo con Agente de Viajes** |
|---|---|---|
| **Agentes de Reflejo Simple** | Sigue reglas codificadas — sin memoria, sin planificación. | Ve un correo de queja → lo reenvía al servicio al cliente. Eso es todo. |
| **Agentes de Reflejo Basados en Modelo** | Mantiene un modelo interno del mundo y lo actualiza a medida que cambian las cosas. | Lleva el control de precios históricos de vuelos y señala rutas que de repente son caras. |
| **Agentes Basados en Metas** | Tiene una meta en mente y descubre cómo alcanzarla paso a paso. | Reserva un viaje completo (vuelos, auto, hotel) partiendo de tu ubicación actual para llevarte a tu destino. |
| **Agentes Basados en Utilidad** | No solo encuentra *una* solución — encuentra la *mejor* sopesando compensaciones. | Equilibra costo vs. conveniencia para encontrar el viaje que mejor se ajuste a tus preferencias. |
| **Agentes de Aprendizaje** | Mejora con el tiempo aprendiendo de retroalimentación. | Ajusta recomendaciones de reserva futuras basándose en resultados de encuestas post-viaje. |
| **Agentes Jerárquicos** | Un agente de alto nivel descompone trabajo en subtareas y delega a agentes de nivel inferior. | Una solicitud de "cancelar viaje" se divide en: cancelar vuelo, cancelar hotel, cancelar alquiler de auto — cada una manejada por un subagente. |
| **Sistemas Multiagente (MAS)** | Múltiples agentes independientes trabajando juntos (o compitiendo). | Cooperativo: agentes separados manejan hoteles, vuelos y entretenimiento. Competitivo: múltiples agentes compiten para llenar habitaciones de hotel al mejor precio. |

Las plataformas de Microsoft también clasifican agentes según quién ejecuta la orquestación — la lógica que decide qué paso ocurre después. Estas opciones de plataforma son independientes de los tipos basados en comportamiento arriba mencionados: tu asistente de viajes podría usar la orquestación de Microsoft o tu propio código. Compara las opciones en [Tipos de agentes de Microsoft en resumen en la Lección 02](../02-explore-agentic-frameworks/README.md#tipos-de-agentes-de-microsoft-en-un-vistazo).

---

## Cuándo Usar Agentes de IA

Solo porque *puedes* usar un Agente de IA no significa que siempre *debas* hacerlo. Aquí están las situaciones donde los agentes realmente destacan:

![¿Cuándo usar Agentes de IA?](../../../translated_images/es/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Problemas Abiertos** — Cuando los pasos para resolver un problema no pueden ser preprogramados. Necesitas que el LLM descubra el camino dinámicamente.
- **Procesos de Múltiples Pasos** — Tareas que requieren usar herramientas a lo largo de varias interacciones, no solo una consulta o generación única.
- **Mejora con el Tiempo** — Cuando quieres que el sistema se vuelva más inteligente basado en retroalimentación de usuarios o señales del entorno.

Profundizaremos más en cuándo (y cuándo *no*) usar Agentes de IA en la lección **Construyendo Agentes de IA Confiables** más adelante en el curso.

---

## Conceptos Básicos de Soluciones Agentes

### Desarrollo de Agentes

Lo primero que haces cuando construyes un agente es definir *qué puede hacer* — sus herramientas, acciones y comportamientos.

En este curso, usamos el **Microsoft Foundry Agent Service** como nuestra plataforma principal. Soporta:

- Modelos de proveedores como OpenAI, Mistral y Meta (Llama)
- Datos licenciados de proveedores como Tripadvisor
- Definiciones estandarizadas de herramientas OpenAPI 3.0

### Patrones Agentes

Comunicas con los LLMs mediante indicaciones. Con agentes, no siempre puedes crear cada indicación manualmente — el agente necesita tomar acción a través de varios pasos. Ahí es donde entran los **Patrones Agentes**. Son estrategias reutilizables para solicitar y orquestar LLMs de forma más escalable y confiable.

Este curso está estructurado en torno a los patrones agentes más comunes y útiles.

### Frameworks Agentes

Los Frameworks Agentes brindan a los desarrolladores plantillas, herramientas e infraestructura preparadas para construir agentes. Facilitan:

- Conectar herramientas y capacidades
- Observar qué está haciendo el agente (y depurarlo cuando falla)
- Colaborar entre múltiples agentes

En este curso, nos enfocamos en el **Microsoft Agent Framework (MAF)** para construir agentes listos para producción.

---

## Ejemplos de Código

¿Listo para verlo en acción? Aquí están los ejemplos de código para esta lección:

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## ¿Tienes Preguntas?

Únete al [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) para conectarte con otros estudiantes, asistir a horas de oficina y obtener respuestas a tus preguntas sobre Agentes de IA por parte de la comunidad.


---

## Prueba Rápida de Este Agente (Opcional)

Una vez aprendas a desplegar agentes en la [Lección 16](../16-deploying-scalable-agents/README.md), puedes añadir una verificación rápida de salud post-despliegue para el `TravelAgent` de esta lección con el catálogo prehecho [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Consulta [`tests/README.md`](../tests/README.md) para saber cómo ejecutarlo.

---

## Lección Anterior

[Configuración del Curso](../00-course-setup/README.md)

## Siguiente Lección

[Explorando Frameworks Agentes](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->