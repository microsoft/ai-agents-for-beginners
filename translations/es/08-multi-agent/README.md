[![Diseño multiagente](../../../translated_images/es/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Haz clic en la imagen de arriba para ver el video de esta lección)_

# Patrones de diseño multiagente

En cuanto empieces a trabajar en un proyecto que involucre varios agentes, tendrás que considerar el patrón de diseño multiagente. Sin embargo, quizá no esté claro de inmediato cuándo cambiar a varios agentes ni cuáles son las ventajas.

## Introducción

El [cuaderno multiagente](./code_samples/08-python-agent-framework.ipynb) utiliza una implementación de Foundry para todos los agentes. Completa la [configuración del curso](../00-course-setup/README.md#verify-your-setup); no se necesita una conexión con Bing para este cuaderno.

En esta lección, buscaremos responder las siguientes preguntas:

- ¿En qué situaciones se pueden aplicar varios agentes?
- ¿Qué ventajas tiene usar varios agentes en lugar de un solo agente que realice varias tareas?
- ¿Cuáles son los componentes básicos para implementar el patrón de diseño multiagente?
- ¿Cómo podemos ver cómo interactúan entre sí los distintos agentes?

## Objetivos de aprendizaje

Al terminar esta lección, podrás:

- Identificar situaciones en las que se pueden aplicar varios agentes
- Reconocer las ventajas de usar varios agentes en lugar de un solo agente.
- Comprender los componentes básicos para implementar el patrón de diseño multiagente.

¿Cuál es el panorama general?

*Los sistemas multiagente son un patrón de diseño que permite que varios agentes trabajen juntos para alcanzar un objetivo común*.

Este patrón se utiliza ampliamente en diversos campos, como la robótica, los sistemas autónomos y la computación distribuida.

## Situaciones en las que se pueden aplicar varios agentes

Entonces, ¿en qué situaciones conviene usar varios agentes? Hay muchas situaciones en las que resulta beneficioso utilizar varios agentes, especialmente en los siguientes casos:

- **Grandes cargas de trabajo**: Las grandes cargas de trabajo se pueden dividir en tareas más pequeñas y asignar a distintos agentes, lo que permite procesarlas en paralelo y completarlas más rápido. Un ejemplo sería una tarea de procesamiento de grandes cantidades de datos.
- **Tareas complejas**: Al igual que las grandes cargas de trabajo, las tareas complejas se pueden dividir en subtareas más pequeñas y asignar a distintos agentes, cada uno especializado en un aspecto específico de la tarea. Un buen ejemplo son los vehículos autónomos, donde distintos agentes se encargan de la navegación, la detección de obstáculos y la comunicación con otros vehículos.
- **Conocimientos especializados diversos**: Los distintos agentes pueden tener conocimientos especializados diversos, lo que les permite manejar diferentes aspectos de una tarea con más eficacia que un solo agente. Un buen ejemplo es el ámbito de la salud, donde los agentes pueden encargarse de los diagnósticos, los planes de tratamiento y el seguimiento de los pacientes.

## Ventajas de usar varios agentes en lugar de uno solo

Un sistema con un solo agente puede funcionar bien para tareas sencillas, pero para tareas más complejas, usar varios agentes puede ofrecer varias ventajas:

- **Especialización**: Cada agente puede especializarse en una tarea concreta. Si un solo agente no está especializado, podrá hacer de todo, pero podría confundirse sobre qué hacer ante una tarea compleja. Por ejemplo, podría terminar realizando una tarea para la que no es el más adecuado.
- **Escalabilidad**: Es más fácil escalar los sistemas agregando más agentes que sobrecargando a uno solo.
- **Tolerancia a fallos**: Si un agente falla, los demás pueden seguir funcionando, lo que garantiza la fiabilidad del sistema.

Veamos un ejemplo: reservar un viaje para un usuario. Un sistema con un solo agente tendría que encargarse de todos los aspectos del proceso de reserva, desde encontrar vuelos hasta reservar hoteles y autos de alquiler. Para lograrlo, el agente necesitaría herramientas para realizar todas esas tareas. Esto podría dar lugar a un sistema complejo y monolítico, difícil de mantener y escalar. En cambio, un sistema multiagente podría tener distintos agentes especializados en encontrar vuelos, reservar hoteles y alquilar autos. Esto haría que el sistema fuera más modular, fácil de mantener y escalable.

Compáralo con una agencia de viajes familiar frente a una franquicia de agencias de viajes. En la agencia familiar, un solo agente se encargaría de todos los aspectos del proceso de reserva, mientras que en la franquicia distintos agentes se encargarían de diferentes aspectos del proceso.

## Componentes básicos para implementar el patrón de diseño multiagente

Antes de implementar el patrón de diseño multiagente, debes comprender los componentes básicos que lo conforman.

Para concretar la idea, volvamos al ejemplo de reservar un viaje para un usuario. En este caso, los componentes básicos incluirían:

- **Comunicación entre agentes**: Los agentes que buscan vuelos, reservan hoteles y alquilan autos deben comunicarse y compartir información sobre las preferencias y restricciones del usuario. Debes decidir qué protocolos y métodos se usarán para esta comunicación. En concreto, el agente que busca vuelos debe comunicarse con el agente que reserva hoteles para asegurarse de que el hotel se reserve para las mismas fechas que el vuelo. Esto significa que los agentes deben compartir información sobre las fechas del viaje del usuario; es decir, debes decidir *qué agentes comparten información y cómo la comparten*.
- **Mecanismos de coordinación**: Los agentes deben coordinar sus acciones para garantizar que se respeten las preferencias y restricciones del usuario. Por ejemplo, el usuario podría preferir un hotel cerca del aeropuerto, mientras que una restricción podría ser que los autos de alquiler solo estén disponibles en el aeropuerto. Esto significa que el agente que reserva hoteles debe coordinarse con el agente que alquila autos para garantizar que se respeten las preferencias y restricciones del usuario. Esto significa que debes decidir *cómo coordinan sus acciones los agentes*.
- **Arquitectura de los agentes**: Los agentes deben tener una estructura interna que les permita tomar decisiones y aprender de sus interacciones con el usuario. Esto significa que el agente que busca vuelos debe contar con una estructura interna para decidir qué vuelos recomendarle al usuario. Por lo tanto, debes decidir *cómo toman decisiones los agentes y cómo aprenden de sus interacciones con el usuario*. Un ejemplo de cómo un agente aprende y mejora sería que el agente que busca vuelos utilizara un modelo de aprendizaje automático para recomendarle vuelos al usuario en función de sus preferencias anteriores.
- **Visibilidad de las interacciones entre agentes**: Debes poder ver cómo interactúan entre sí los distintos agentes. Para ello, necesitas herramientas y técnicas para hacer un seguimiento de sus actividades e interacciones. Estas pueden incluir herramientas de registro y supervisión, herramientas de visualización y métricas de rendimiento.
- **Patrones multiagente**: Existen distintos patrones para implementar sistemas multiagente, como las arquitecturas centralizadas, descentralizadas e híbridas. Debes elegir el patrón que mejor se adapte a tu caso de uso.
- **Participación humana**: En la mayoría de los casos, habrá una persona que participe en el proceso, y tendrás que indicar a los agentes cuándo deben solicitar su intervención. Por ejemplo, un usuario podría pedir un hotel o un vuelo específico que los agentes no hayan recomendado, o solicitar una confirmación antes de reservar un vuelo o un hotel.

## Visibilidad de las interacciones entre agentes

Es importante poder ver cómo interactúan entre sí los distintos agentes. Esta visibilidad es esencial para depurar y optimizar el sistema, y para garantizar su eficacia general. Para lograrlo, necesitas herramientas y técnicas para hacer un seguimiento de las actividades e interacciones de los agentes. Estas pueden incluir herramientas de registro y supervisión, herramientas de visualización y métricas de rendimiento.

Por ejemplo, al reservar un viaje para un usuario, podrías tener un panel que muestre el estado de cada agente, las preferencias y restricciones del usuario y las interacciones entre los agentes. En el panel podrían aparecer las fechas del viaje, los vuelos recomendados por el agente de vuelos, los hoteles recomendados por el agente de hoteles y los autos de alquiler recomendados por el agente de alquiler de autos. Así podrías ver claramente cómo interactúan los agentes y si se respetan las preferencias y restricciones del usuario.

Veamos cada uno de estos aspectos con más detalle.

- **Herramientas de registro y supervisión**: Conviene registrar cada acción que realice un agente. Una entrada del registro podría guardar información sobre el agente que realizó la acción, la acción realizada, cuándo se realizó y cuál fue el resultado. Esta información puede utilizarse para depurar, optimizar y mucho más.

- **Herramientas de visualización**: Las herramientas de visualización pueden ayudarte a ver las interacciones entre los agentes de una forma más intuitiva. Por ejemplo, podrías tener un gráfico que muestre el flujo de información entre ellos. Esto podría ayudarte a identificar cuellos de botella, ineficiencias y otros problemas del sistema.

- **Métricas de rendimiento**: Las métricas de rendimiento pueden ayudarte a hacer un seguimiento de la eficacia del sistema multiagente. Por ejemplo, podrías medir cuánto se tarda en completar una tarea, cuántas tareas se completan por unidad de tiempo y la precisión de las recomendaciones de los agentes. Esta información puede ayudarte a identificar aspectos que se pueden mejorar y a optimizar el sistema.

## Patrones multiagente

Exploremos algunos patrones concretos que podemos usar para crear aplicaciones multiagente. Estos son algunos patrones interesantes que vale la pena considerar:

### Chat grupal

Este patrón es útil cuando quieres crear una aplicación de chat grupal en la que varios agentes puedan comunicarse entre sí. Entre los casos de uso habituales de este patrón se encuentran la colaboración en equipo, la atención al cliente y las redes sociales.

En este patrón, cada agente representa a un usuario del chat grupal y los mensajes se intercambian entre los agentes mediante un protocolo de mensajería. Los agentes pueden enviar mensajes al chat grupal, recibir mensajes de este y responder a los mensajes de otros agentes.

Este patrón se puede implementar mediante una arquitectura centralizada, en la que todos los mensajes pasan por un servidor central, o una arquitectura descentralizada, en la que los mensajes se intercambian directamente.

![Chat grupal](../../../translated_images/es/multi-agent-group-chat.ec10f4cde556babd.webp)

### Transferencia

Este patrón es útil cuando quieres crear una aplicación en la que varios agentes puedan transferirse tareas entre sí.

Entre los casos de uso habituales de este patrón se encuentran la atención al cliente, la gestión de tareas y la automatización de flujos de trabajo.

En este patrón, cada agente representa una tarea o un paso de un flujo de trabajo, y los agentes pueden transferir tareas a otros agentes según reglas predefinidas.

![Transferencia](../../../translated_images/es/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Filtrado colaborativo

Este patrón es útil cuando quieres crear una aplicación en la que varios agentes colaboren para hacer recomendaciones a los usuarios.

La colaboración entre varios agentes es útil porque cada uno puede tener conocimientos especializados distintos y contribuir de diferentes maneras al proceso de recomendación.

Veamos el ejemplo de un usuario que quiere recibir una recomendación sobre qué acción comprar en la bolsa.

- **Experto del sector**:. Un agente podría ser experto en un sector específico.
- **Análisis técnico**: Otro agente podría ser experto en análisis técnico.
- **Análisis fundamental**: Y otro agente podría ser experto en análisis fundamental. Al colaborar, estos agentes pueden ofrecer al usuario una recomendación más completa.

![Recomendación](../../../translated_images/es/multi-agent-filtering.d959cb129dc9f608.webp)

## Situación: proceso de reembolso

Considera la situación de un cliente que intenta obtener el reembolso de un producto. En este proceso podrían intervenir bastantes agentes, pero dividámoslos en agentes específicos para este proceso y agentes generales que puedan utilizarse en otros procesos.

**Agentes específicos para el proceso de reembolso**:

Estos son algunos agentes que podrían participar en el proceso de reembolso:

- **Agente del cliente**: Este agente representa al cliente y se encarga de iniciar el proceso de reembolso.
- **Agente del vendedor**: Este agente representa al vendedor y se encarga de procesar el reembolso.
- **Agente de pagos**: Este agente representa el proceso de pago y se encarga de reembolsar el pago del cliente.
- **Agente de resolución**: Este agente representa el proceso de resolución y se encarga de resolver cualquier problema que surja durante el proceso de reembolso.
- **Agente de cumplimiento normativo**: Este agente representa el proceso de cumplimiento normativo y se encarga de garantizar que el proceso de reembolso cumpla con las normativas y políticas.

**Agentes generales**:

Estos agentes pueden utilizarse en otras áreas de tu empresa.

- **Agente de envíos**: Este agente representa el proceso de envío y se encarga de enviar el producto de vuelta al vendedor. Se puede utilizar tanto para el proceso de reembolso como para los envíos generales de productos, por ejemplo, tras una compra.
- **Agente de comentarios**: Este agente representa el proceso de recopilación de comentarios y se encarga de recoger las opiniones del cliente. Se pueden solicitar comentarios en cualquier momento, no solo durante el proceso de reembolso.
- **Agente de escalamiento**: Este agente representa el proceso de escalamiento y se encarga de derivar los problemas a un nivel superior de asistencia. Puedes utilizar este tipo de agente en cualquier proceso en el que necesites escalar un problema.
- **Agente de notificaciones**: Este agente representa el proceso de notificación y se encarga de enviar notificaciones al cliente en las distintas etapas del proceso de reembolso.
- **Agente de análisis**: Este agente representa el proceso de análisis y se encarga de analizar los datos relacionados con el proceso de reembolso.
- **Agente de auditoría**: Este agente representa el proceso de auditoría y se encarga de auditar el proceso de reembolso para garantizar que se lleve a cabo correctamente.
- **Agente de informes**: Este agente representa el proceso de generación de informes y se encarga de crear informes sobre el proceso de reembolso.
- **Agente de conocimiento**: Este agente representa el proceso de gestión del conocimiento y se encarga de mantener una base de conocimientos con información relacionada con el proceso de reembolso. También podría conocer otros aspectos de tu empresa, además de los reembolsos.
- **Agente de seguridad**: Este agente representa el proceso de seguridad y se encarga de garantizar la seguridad del proceso de reembolso.
- **Agente de calidad**: Este agente representa el proceso de calidad y se encarga de garantizar la calidad del proceso de reembolso.

Antes se enumeraron bastantes agentes, tanto para el proceso específico de reembolso como agentes generales que pueden utilizarse en otras áreas de tu empresa. Esperamos que esto te dé una idea de cómo decidir qué agentes usar en tu sistema multiagente.

## Tarea

Diseña un sistema multiagente para un proceso de atención al cliente. Identifica los agentes que participan en el proceso, sus funciones y responsabilidades, y cómo interactúan entre sí. Considera tanto los agentes específicos del proceso de atención al cliente como los agentes generales que pueden usarse en otras áreas de tu empresa.

> Reflexiona un poco antes de leer la siguiente solución; quizá necesites más agentes de los que piensas.

> CONSEJO: Piensa en las distintas etapas del proceso de atención al cliente y considera también los agentes que se necesitan para cualquier sistema.

## Solución

[Solución](./solution/solution.md)

## Comprobaciones de conocimientos

### Pregunta 1

¿Qué escenario es el más adecuado para un sistema multiagente?

- [ ] A1: Un bot de soporte responde preguntas frecuentes usando una base de conocimientos y un pequeño conjunto de herramientas.
- [ ] A2: Un flujo de trabajo de reembolsos requiere funciones distintas para fraude, pagos y cumplimiento normativo, cada una con sus propias herramientas, y es necesario coordinar sus resultados.
- [ ] A3: La misma solicitud sencilla de clasificación llega miles de veces por hora.

### Pregunta 2

¿Cuándo suele ser mejor optar por un único agente?

- [ ] A1: La tarea se puede realizar con un conjunto de instrucciones y herramientas, sin derivaciones a especialistas.
- [ ] A2: El agente tiene acceso a más de una herramienta.
- [ ] A3: El flujo de trabajo requiere funciones separadas con permisos distintos y registros de auditoría independientes.

[Solución del cuestionario](./solution/solution-quiz.md)

## Resumen

En esta lección, hemos visto el patrón de diseño multiagente, incluidos los escenarios en los que resulta aplicable, las ventajas de usar varios agentes en lugar de uno solo, los componentes básicos para implementar este patrón de diseño y cómo obtener visibilidad de las interacciones entre los distintos agentes.

### ¿Tienes más preguntas sobre el patrón de diseño multiagente?

Únete a [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) para conocer a otros estudiantes, asistir a horas de consulta y obtener respuestas a tus preguntas sobre agentes de IA.

## Recursos adicionales

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Documentación de Microsoft Agent Framework</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Patrones de diseño agéntico</a>


## Lección anterior

[Diseño de planificación](../07-planning-design/README.md)

## Lección siguiente

[Metacognición en agentes de IA](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->