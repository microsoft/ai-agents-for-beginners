[![Diseño multiagente](../../../translated_images/es/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(Haz clic en la imagen de arriba para ver el video de esta lección)_
# Metacognición en agentes de IA

## Introducción

El [cuaderno de Python](./code_samples/09-python-agent-framework.ipynb) se ejecuta en un proyecto de Foundry usando el inicio de sesión de tu CLI. Sigue la [configuración del curso](../00-course-setup/README.md#verify-your-setup); la clave de API que se muestra en un ejemplo aparte más abajo no es necesaria para el cuaderno.

Te damos la bienvenida a la lección sobre metacognición en agentes de IA! Este capítulo está pensado para principiantes interesados en cómo los agentes de IA pueden reflexionar sobre sus propios procesos de pensamiento. Al final de esta lección, comprenderás conceptos clave y contarás con ejemplos prácticos que podrás aplicar al diseño de agentes de IA.

## Objetivos de aprendizaje

Al completar esta lección, podrás:

1. Comprender las implicaciones de los bucles de razonamiento en las definiciones de agentes.
2. Usar técnicas de planificación y evaluación para ayudar a los agentes a corregirse por sí mismos.
3. Crear tus propios agentes capaces de manipular código para realizar tareas.

## Introducción a la metacognición

La metacognición se refiere a los procesos cognitivos de orden superior que implican pensar en el propio pensamiento. En los agentes de IA, esto significa poder evaluar y ajustar sus acciones basándose en la autoconciencia y las experiencias pasadas. La metacognición, o «pensar sobre el pensamiento», es un concepto importante en el desarrollo de sistemas de IA agéntica. Implica que los sistemas de IA sean conscientes de sus propios procesos internos y puedan supervisar, regular y adaptar su comportamiento en consecuencia. Es muy parecido a lo que hacemos cuando percibimos el ambiente o analizamos un problema. Esta autoconciencia puede ayudar a los sistemas de IA a tomar mejores decisiones, identificar errores y mejorar su rendimiento con el tiempo; esto vuelve a vincularse con la prueba de Turing y el debate sobre si la IA acabará tomando el control.

En el contexto de los sistemas de IA agéntica, la metacognición puede ayudar a abordar varios desafíos, como:
- Transparencia: garantizar que los sistemas de IA puedan explicar su razonamiento y sus decisiones.
- Razonamiento: mejorar la capacidad de los sistemas de IA para sintetizar información y tomar decisiones acertadas.
- Adaptación: permitir que los sistemas de IA se ajusten a nuevos entornos y condiciones cambiantes.
- Percepción: mejorar la precisión de los sistemas de IA al reconocer e interpretar datos de su entorno.

### ¿Qué es la metacognición?

La metacognición, o «pensar sobre el pensamiento», es un proceso cognitivo de orden superior que implica la autoconciencia y la autorregulación de los propios procesos cognitivos. En el ámbito de la IA, la metacognición permite a los agentes evaluar y adaptar sus estrategias y acciones, lo que mejora su capacidad para resolver problemas y tomar decisiones. Al comprender la metacognición, puedes diseñar agentes de IA que no solo sean más inteligentes, sino también más adaptables y eficientes. En una metacognición auténtica, verías a la IA razonar explícitamente sobre su propio razonamiento.

Ejemplo: «Di prioridad a los vuelos más baratos porque… quizá me esté perdiendo vuelos directos, así que lo comprobaré de nuevo».
Llevar un registro de cómo o por qué eligió una ruta determinada.
- Observar que cometió errores por depender demasiado de las preferencias del usuario de la última vez y, por ello, modificar su estrategia de toma de decisiones, no solo la recomendación final.
- Diagnosticar patrones como: «Cuando veo que el usuario menciona “demasiada gente”, no solo debería quitar ciertas atracciones, sino también reconocer que mi método para elegir las “principales atracciones” falla si siempre las clasifico por popularidad».

### Importancia de la metacognición en los agentes de IA

La metacognición desempeña un papel fundamental en el diseño de agentes de IA por varias razones:

![Importancia de la metacognición](../../../translated_images/es/importance-of-metacognition.b381afe9aae352f7.webp)

- Autorreflexión: los agentes pueden evaluar su propio rendimiento e identificar aspectos que deben mejorar.
- Adaptabilidad: los agentes pueden modificar sus estrategias según las experiencias pasadas y los cambios del entorno.
- Corrección de errores: los agentes pueden detectar y corregir errores de forma autónoma, lo que permite obtener resultados más precisos.
- Gestión de recursos: los agentes pueden optimizar el uso de recursos, como el tiempo y la potencia de cálculo, mediante la planificación y evaluación de sus acciones.

## Componentes de un agente de IA

Antes de profundizar en los procesos metacognitivos, es fundamental comprender los componentes básicos de un agente de IA. Un agente de IA suele constar de:

- Personalidad: la personalidad y las características del agente, que definen cómo interactúa con los usuarios.
- Herramientas: las capacidades y funciones que puede realizar el agente.
- Habilidades: los conocimientos y la experiencia que posee el agente.

Estos componentes trabajan conjuntamente para crear una «unidad de conocimiento especializado» capaz de realizar tareas específicas.

**Ejemplo**:
Considera un agente de viajes, un servicio que no solo planifica tus vacaciones, sino que también adapta su ruta según datos en tiempo real y las experiencias de viajes anteriores de los clientes.

### Ejemplo: metacognición en un servicio de agente de viajes

Imagina que estás diseñando un servicio de agente de viajes impulsado por IA. Este agente, «Travel Agent», ayuda a los usuarios a planificar sus vacaciones. Para incorporar la metacognición, Travel Agent debe evaluar y ajustar sus acciones basándose en la autoconciencia y las experiencias pasadas. Así es como podría intervenir la metacognición:

#### Tarea actual

La tarea actual consiste en ayudar a un usuario a planificar un viaje a París.

#### Pasos para completar la tarea

1. **Recopilar las preferencias del usuario**: Preguntarle al usuario por las fechas del viaje, el presupuesto y sus intereses (por ejemplo, museos, gastronomía, compras)y cualquier requisito específico.
2. **Recuperar información**: Buscar opciones de vuelos, alojamientos, atracciones y restaurantes que coincidan con las preferencias del usuario.
3. **Generar recomendaciones**: Proporcionar un itinerario personalizado con detalles de los vuelos, reservas de hotel y actividades sugeridas.
4. **Ajustar según los comentarios**: Pedirle al usuario su opinión sobre las recomendaciones y realizar los ajustes necesarios.

#### Recursos necesarios

- Acceso a bases de datos de reservas de vuelos y hoteles.
- Información sobre atracciones y restaurantes de París.
- Datos de comentarios de usuarios de interacciones anteriores.

#### Experiencia y autorreflexión

Travel Agent emplea la metacognición para evaluar su rendimiento y aprender de experiencias pasadas. Por ejemplo:

1. **Analizar los comentarios de los usuarios**: Travel Agent revisa los comentarios de los usuarios para determinar qué recomendaciones fueron bien recibidas y cuáles no. Ajusta sus sugerencias futuras en consecuencia.
2. **Adaptabilidad**: Si un usuario ha mencionado anteriormente que no le gustan los lugares concurridos, Travel Agent evitará recomendar lugares turísticos populares durante las horas de mayor afluencia.
3. **Corrección de errores**: Si Travel Agent cometió un error en una reserva anterior, como sugerir un hotel sin disponibilidad, aprende a verificar la disponibilidad con mayor rigor antes de hacer recomendaciones.

#### Ejemplo práctico para desarrolladores

A continuación se muestra un ejemplo simplificado de cómo podría ser el código de Travel Agent al incorporar la metacognición:

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        # Search for flights, hotels, and attractions based on preferences
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        itinerary = create_itinerary(flights, hotels, attractions)
        return itinerary

    def adjust_based_on_feedback(self, feedback):
        self.experience_data.append(feedback)
        # Analyze feedback and adjust future recommendations
        self.user_preferences = adjust_preferences(self.user_preferences, feedback)

# Example usage
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
travel_agent.adjust_based_on_feedback(feedback)
```

#### Por qué importa la metacognición

- **Autorreflexión**: Los agentes pueden analizar su rendimiento e identificar aspectos que deben mejorar.
- **Adaptabilidad**: Los agentes pueden modificar sus estrategias según los comentarios y las condiciones cambiantes.
- **Corrección de errores**: Los agentes pueden detectar y corregir errores de forma autónoma.
- **Gestión de recursos**: Los agentes pueden optimizar el uso de recursos, como el tiempo y la potencia de cálculo.

Al incorporar la metacognición, Travel Agent puede ofrecer recomendaciones de viaje más personalizadas y precisas, lo que mejora la experiencia general del usuario.

---

## 2. Planificación en agentes

La planificación es un componente fundamental del comportamiento de los agentes de IA. Consiste en definir los pasos necesarios para alcanzar un objetivo, teniendo en cuenta el estado actual, los recursos y los posibles obstáculos.

### Elementos de la planificación

- **Tarea actual**: Definir claramente la tarea.
- **Pasos para completar la tarea**: Dividir la tarea en pasos manejables.
- **Recursos necesarios**: Identificar los recursos necesarios.
- **Experiencia**: Usar experiencias pasadas para orientar la planificación.

**Ejemplo**:
Estos son los pasos que debe seguir Travel Agent para ayudar eficazmente a un usuario a planificar su viaje:

### Pasos para Travel Agent

1. **Recopilar las preferencias del usuario**
   - Pedirle al usuario detalles sobre las fechas del viaje, el presupuesto, sus intereses y cualquier requisito específico.
   - Ejemplos: «¿Cuándo tienes pensado viajar?», «¿Cuál es tu rango de presupuesto?», «¿Qué actividades disfrutas durante las vacaciones?».

2. **Recuperar información**
   - Buscar opciones de viaje pertinentes según las preferencias del usuario.
   - **Vuelos**: Buscar vuelos disponibles dentro del presupuesto del usuario y en las fechas de viaje que prefiere.
   - **Alojamientos**: Encontrar hoteles o alojamientos de alquiler que coincidan con las preferencias del usuario en cuanto a ubicación, precio y servicios.
   - **Atracciones y restaurantes**: Identificar atracciones populares, actividades y opciones gastronómicas que se ajusten a los intereses del usuario.

3. **Generar recomendaciones**
   - Reunir la información obtenida en un itinerario personalizado.
   - Proporcionar detalles como opciones de vuelos, reservas de hotel y actividades sugeridas, asegurándose de adaptar las recomendaciones a las preferencias del usuario.

4. **Presentar el itinerario al usuario**
   - Compartir con el usuario el itinerario propuesto para que lo revise.
   - Ejemplo: «Este es un itinerario sugerido para tu viaje a París. Incluye los detalles de los vuelos, las reservas de hotel y una lista de actividades y restaurantes recomendados. Dime qué te parece!"

5. **Recopilar comentarios**
   - Pedirle al usuario su opinión sobre el itinerario propuesto.
   - Ejemplos: «¿Te gustan las opciones de vuelos?», «¿El hotel se ajusta a tus necesidades?», «¿Hay alguna actividad que quieras añadir o quitar?».

6. **Ajustar según los comentarios**
   - Modificar el itinerario según los comentarios del usuario.
   - Realizar los cambios necesarios en las recomendaciones de vuelos, alojamientos y actividades para que se ajusten mejor a las preferencias del usuario.

7. **Confirmación final**
   - Presentar el itinerario actualizado al usuario para que lo confirme definitivamente.
   - Ejemplo: «He realizado los ajustes según tus comentarios. Este es el itinerario actualizado. ¿Te parece bien todo?».

8. **Reservar y confirmar las reservas**
   - Una vez que el usuario apruebe el itinerario, proceder a reservar los vuelos, los alojamientos y cualquier actividad planificada de antemano.
   - Enviar los datos de confirmación al usuario.

9. **Ofrecer asistencia continua**
   - Seguir disponible para ayudar al usuario con cualquier cambio o solicitud adicional antes del viaje y durante este.
   - Ejemplo: «Si necesitas más ayuda durante el viaje, no dudes en ponerte en contacto conmigo en cualquier momento!"

### Ejemplo de interacción

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        itinerary = create_itinerary(flights, hotels, attractions)
        return itinerary

    def adjust_based_on_feedback(self, feedback):
        self.experience_data.append(feedback)
        self.user_preferences = adjust_preferences(self.user_preferences, feedback)

# Example usage within a booing request
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
travel_agent.adjust_based_on_feedback(feedback)
```

## 3. Sistema RAG correctivo

Primero, empecemos por entender la diferencia entre la herramienta RAG y la carga preventiva de contexto

![RAG frente a la carga de contexto](../../../translated_images/es/rag-vs-context.9eae588520c00921.webp)

### Generación aumentada por recuperación (RAG)

RAG combina un sistema de recuperación con un modelo generativo. Cuando se realiza una consulta, el sistema de recuperación obtiene documentos o datos pertinentes de una fuente externa, y esa información recuperada se utiliza para ampliar la entrada del modelo generativo. Esto ayuda al modelo a generar respuestas más precisas y pertinentes para el contexto.

En un sistema RAG, el agente recupera información pertinente de una base de conocimientos y la utiliza para generar respuestas o acciones adecuadas.

### Enfoque RAG correctivo

El enfoque RAG correctivo se centra en utilizar técnicas RAG para corregir errores y mejorar la precisión de los agentes de IA. Esto implica:

1. **Técnica de indicaciones**: Utilizar indicaciones específicas para orientar al agente en la recuperación de información pertinente.
2. **Herramienta**: Implementar algoritmos y mecanismos que permitan al agente evaluar la pertinencia de la información recuperada y generar respuestas precisas.
3. **Evaluación**: Evaluar continuamente el rendimiento del agente y realizar ajustes para mejorar su precisión y eficiencia.

#### Ejemplo: RAG correctivo en un agente de búsqueda

Considera un agente de búsqueda que recupera información de la web para responder a las consultas de los usuarios. El enfoque RAG correctivo podría incluir:

1. **Técnica de indicaciones**: Formular consultas de búsqueda basadas en la información proporcionada por el usuario.
2. **Herramienta**: Utilizar procesamiento del lenguaje natural y algoritmos de aprendizaje automático para clasificar y filtrar los resultados de búsqueda.
3. **Evaluación**: Analizar los comentarios de los usuarios para identificar y corregir imprecisiones en la información recuperada.

### RAG correctivo en Travel Agent

RAG correctivo (Generación aumentada por recuperación) mejora la capacidad de una IA para recuperar y generar información, al tiempo que corrige cualquier imprecisión. Veamos cómo puede utilizar Travel Agent el enfoque RAG correctivo para ofrecer recomendaciones de viaje más precisas y pertinentes.

Esto implica:

- **Técnica de indicaciones:** Utilizar indicaciones específicas para orientar al agente en la recuperación de información pertinente.
- **Herramienta:** Implementar algoritmos y mecanismos que permitan al agente evaluar la pertinencia de la información recuperada y generar respuestas precisas.
- **Evaluación:** Evaluar continuamente el rendimiento del agente y realizar ajustes para mejorar su precisión y eficiencia.

#### Pasos para implementar RAG correctivo en Travel Agent

1. **Interacción inicial con el usuario**
   - Travel Agent recopila las preferencias iniciales del usuario, como el destino, las fechas del viaje, el presupuesto y sus intereses.
   - Ejemplo:

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. **Recuperación de información**
   - Travel Agent recupera información sobre vuelos, alojamientos, atracciones y restaurantes según las preferencias del usuario.
   - Ejemplo:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **Generación de recomendaciones iniciales**
   - Travel Agent utiliza la información recuperada para generar un itinerario personalizado.
   - Ejemplo:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **Recopilación de comentarios del usuario**
   - Travel Agent le pide al usuario su opinión sobre las recomendaciones iniciales.
   - Ejemplo:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **Proceso RAG correctivo**
   - **Técnica de indicaciones**: Travel Agent formula nuevas consultas de búsqueda basadas en los comentarios del usuario.
     - Ejemplo:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **Herramienta**: Travel Agent utiliza algoritmos para clasificar y filtrar los nuevos resultados de búsqueda, dando prioridad a la pertinencia según los comentarios del usuario.
     - Ejemplo:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **Evaluación**: Travel Agent evalúa continuamente la pertinencia y precisión de sus recomendaciones mediante el análisis de los comentarios del usuario y la realización de los ajustes necesarios.
     - Ejemplo:

       ```python
       def adjust_preferences(preferences, feedback):
           if "liked" in feedback:
               preferences["favorites"] = feedback["liked"]
           if "disliked" in feedback:
               preferences["avoid"] = feedback["disliked"]
           return preferences

       preferences = adjust_preferences(preferences, feedback)
       ```

#### Ejemplo práctico

A continuación se muestra un ejemplo simplificado de código Python que incorpora el enfoque RAG correctivo en Travel Agent:

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        itinerary = create_itinerary(flights, hotels, attractions)
        return itinerary

    def adjust_based_on_feedback(self, feedback):
        self.experience_data.append(feedback)
        self.user_preferences = adjust_preferences(self.user_preferences, feedback)
        new_itinerary = self.generate_recommendations()
        return new_itinerary

# Example usage
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
new_itinerary = travel_agent.adjust_based_on_feedback(feedback)
print("Updated Itinerary:", new_itinerary)
```

### Carga de contexto preventiva

La carga de contexto preventiva consiste en cargar información contextual o de referencia pertinente en el modelo antes de procesar una consulta. Esto significa que el modelo dispone de esta información desde el principio, lo que puede ayudarlo a generar respuestas mejor fundamentadas sin tener que recuperar datos adicionales durante el proceso.

Aquí tienes un ejemplo simplificado de cómo podría ser una carga de contexto preventiva para una aplicación de agente de viajes en Python:

```python
class TravelAgent:
    def __init__(self):
        # Pre-load popular destinations and their information
        self.context = {
            "Paris": {"country": "France", "currency": "Euro", "language": "French", "attractions": ["Eiffel Tower", "Louvre Museum"]},
            "Tokyo": {"country": "Japan", "currency": "Yen", "language": "Japanese", "attractions": ["Tokyo Tower", "Shibuya Crossing"]},
            "New York": {"country": "USA", "currency": "Dollar", "language": "English", "attractions": ["Statue of Liberty", "Times Square"]},
            "Sydney": {"country": "Australia", "currency": "Dollar", "language": "English", "attractions": ["Sydney Opera House", "Bondi Beach"]}
        }

    def get_destination_info(self, destination):
        # Fetch destination information from pre-loaded context
        info = self.context.get(destination)
        if info:
            return f"{destination}:\nCountry: {info['country']}\nCurrency: {info['currency']}\nLanguage: {info['language']}\nAttractions: {', '.join(info['attractions'])}"
        else:
            return f"Sorry, we don't have information on {destination}."

# Example usage
travel_agent = TravelAgent()
print(travel_agent.get_destination_info("Paris"))
print(travel_agent.get_destination_info("Tokyo"))
```

#### Explicación

1. **Inicialización (`__init__` método)**: La `TravelAgent` clase carga previamente un diccionario que contiene información sobre destinos populares, como París, Tokio, Nueva York y Sídney. Este diccionario incluye detalles como el país, la moneda, el idioma y las principales atracciones de cada destino.

2. **Recuperación de información (`get_destination_info` método)**: Cuando un usuario consulta sobre un destino específico, el `get_destination_info` método obtiene la información pertinente del diccionario de contexto precargado.

Al precargar el contexto, la aplicación del agente de viajes puede responder rápidamente a las consultas de los usuarios sin tener que recuperar esta información de una fuente externa en tiempo real. Esto hace que la aplicación sea más eficiente y receptiva.

### Preparar el plan con un objetivo antes de iterar

Preparar un plan con un objetivo implica comenzar con un propósito claro o un resultado deseado en mente. Al definir este objetivo de antemano, el modelo puede usarlo como principio rector durante todo el proceso iterativo. Esto ayuda a garantizar que cada iteración acerque más al resultado deseado, lo que hace que el proceso sea más eficiente y enfocado.

Aquí tienes un ejemplo de cómo podrías preparar un plan de viaje con un objetivo antes de iterar, para un agente de viajes en Python:

### Escenario

Un agente de viajes quiere planificar unas vacaciones personalizadas para un cliente. El objetivo es crear un itinerario de viaje que maximice la satisfacción del cliente según sus preferencias y presupuesto.

### Pasos

1. Definir las preferencias y el presupuesto del cliente.
2. Preparar el plan inicial según estas preferencias.
3. Iterar para perfeccionar el plan y optimizar la satisfacción del cliente.

#### Código de Python

```python
class TravelAgent:
    def __init__(self, destinations):
        self.destinations = destinations

    def bootstrap_plan(self, preferences, budget):
        plan = []
        total_cost = 0

        for destination in self.destinations:
            if total_cost + destination['cost'] <= budget and self.match_preferences(destination, preferences):
                plan.append(destination)
                total_cost += destination['cost']

        return plan

    def match_preferences(self, destination, preferences):
        for key, value in preferences.items():
            if destination.get(key) != value:
                return False
        return True

    def iterate_plan(self, plan, preferences, budget):
        for i in range(len(plan)):
            for destination in self.destinations:
                if destination not in plan and self.match_preferences(destination, preferences) and self.calculate_cost(plan, destination) <= budget:
                    plan[i] = destination
                    break
        return plan

    def calculate_cost(self, plan, new_destination):
        return sum(destination['cost'] for destination in plan) + new_destination['cost']

# Example usage
destinations = [
    {"name": "Paris", "cost": 1000, "activity": "sightseeing"},
    {"name": "Tokyo", "cost": 1200, "activity": "shopping"},
    {"name": "New York", "cost": 900, "activity": "sightseeing"},
    {"name": "Sydney", "cost": 1100, "activity": "beach"},
]

preferences = {"activity": "sightseeing"}
budget = 2000

travel_agent = TravelAgent(destinations)
initial_plan = travel_agent.bootstrap_plan(preferences, budget)
print("Initial Plan:", initial_plan)

refined_plan = travel_agent.iterate_plan(initial_plan, preferences, budget)
print("Refined Plan:", refined_plan)
```

#### Explicación del código

1. **Inicialización (`__init__` método)**: La `TravelAgent` clase se inicializa con una lista de posibles destinos, cada uno con atributos como el nombre, el costo y el tipo de actividad.

2. **Preparación del plan (`bootstrap_plan` método)**: Este método crea un plan de viaje inicial según las preferencias y el presupuesto del cliente. Itera por la lista de destinos y los añade al plan si coinciden con las preferencias del cliente y se ajustan al presupuesto.

3. **Coincidencia con las preferencias (`match_preferences` método)**: Este método comprueba si un destino coincide con las preferencias del cliente.

4. **Iteración del plan (`iterate_plan` método)**: Este método perfecciona el plan inicial intentando reemplazar cada destino del plan por otro más adecuado, teniendo en cuenta las preferencias y las limitaciones presupuestarias del cliente.

5. **Cálculo del costo (`calculate_cost` método)**: Este método calcula el costo total del plan actual, incluido el de un posible destino nuevo.

#### Ejemplo de uso

- **Plan inicial**: El agente de viajes crea un plan inicial según las preferencias del cliente por las visitas turísticas y un presupuesto de $2000.
- **Plan perfeccionado**: El agente de viajes itera el plan y lo optimiza según las preferencias y el presupuesto del cliente.

Al preparar el plan con un objetivo claro (por ejemplo, maximizar la satisfacción del cliente) e iterar para perfeccionarlo, el agente de viajes puede crear un itinerario de viaje personalizado y optimizado para el cliente. Este enfoque garantiza que el plan de viaje se ajuste a las preferencias y al presupuesto del cliente desde el principio y mejore con cada iteración.

### Aprovechar los LLM para volver a clasificar y asignar puntuaciones

Los modelos de lenguaje grandes (LLM) se pueden usar para volver a clasificar y asignar puntuaciones mediante la evaluación de la relevancia y la calidad de los documentos recuperados o de las respuestas generadas. Así es como funciona:

**Recuperación:** El paso inicial de recuperación obtiene un conjunto de documentos o respuestas candidatos según la consulta.

**Nueva clasificación:** El LLM evalúa estos candidatos y los vuelve a clasificar según su relevancia y calidad. Este paso garantiza que la información más pertinente y de mayor calidad se presente primero.

**Asignación de puntuaciones:** El LLM asigna puntuaciones a cada candidato que reflejan su relevancia y calidad. Esto ayuda a seleccionar la mejor respuesta o documento para el usuario.

Al aprovechar los LLM para volver a clasificar y asignar puntuaciones, el sistema puede proporcionar información más precisa y pertinente para el contexto, lo que mejora la experiencia general del usuario.

Aquí tienes un ejemplo de cómo un agente de viajes podría usar un modelo de lenguaje grande (LLM) para volver a clasificar destinos de viaje y asignarles puntuaciones según las preferencias del usuario en Python:

#### Escenario: viajes según las preferencias

Un agente de viajes quiere recomendar los mejores destinos a un cliente según sus preferencias. El LLM ayudará a volver a clasificar los destinos y asignarles puntuaciones para garantizar que se presenten las opciones más pertinentes.

#### Pasos:

1. Recopilar las preferencias del usuario.
2. Recuperar una lista de posibles destinos de viaje.
3. Usar el LLM para volver a clasificar los destinos y asignarles puntuaciones según las preferencias del usuario.

A continuación, se muestra cómo puedes actualizar el ejemplo anterior para usar Azure OpenAI Services:

#### Requisitos

1. Necesitas tener una suscripción de Azure.
2. Crea un recurso de Azure OpenAI y obtén tu clave de API.

#### Ejemplo de código en Python

```python
import requests
import json

class TravelAgent:
    def __init__(self, destinations):
        self.destinations = destinations

    def get_recommendations(self, preferences, api_key, endpoint):
        # Generate a prompt for the Azure OpenAI
        prompt = self.generate_prompt(preferences)
        
        # Define headers and payload for the request
        headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {api_key}'
        }
        payload = {
            "prompt": prompt,
            "max_tokens": 150,
            "temperature": 0.7
        }
        
        # Call the Azure OpenAI API to get the re-ranked and scored destinations
        response = requests.post(endpoint, headers=headers, json=payload)
        response_data = response.json()
        
        # Extract and return the recommendations
        recommendations = response_data['choices'][0]['text'].strip().split('\n')
        return recommendations

    def generate_prompt(self, preferences):
        prompt = "Here are the travel destinations ranked and scored based on the following user preferences:\n"
        for key, value in preferences.items():
            prompt += f"{key}: {value}\n"
        prompt += "\nDestinations:\n"
        for destination in self.destinations:
            prompt += f"- {destination['name']}: {destination['description']}\n"
        return prompt

# Example usage
destinations = [
    {"name": "Paris", "description": "City of lights, known for its art, fashion, and culture."},
    {"name": "Tokyo", "description": "Vibrant city, famous for its modernity and traditional temples."},
    {"name": "New York", "description": "The city that never sleeps, with iconic landmarks and diverse culture."},
    {"name": "Sydney", "description": "Beautiful harbour city, known for its opera house and stunning beaches."},
]

preferences = {"activity": "sightseeing", "culture": "diverse"}
api_key = 'your_azure_openai_api_key'
endpoint = 'https://your-endpoint.com/openai/deployments/your-deployment-name/completions?api-version=2022-12-01'

travel_agent = TravelAgent(destinations)
recommendations = travel_agent.get_recommendations(preferences, api_key, endpoint)
print("Recommended Destinations:")
for rec in recommendations:
    print(rec)
```

#### Explicación del código: Preference Booker

1. **Inicialización**: La `TravelAgent` clase se inicializa con una lista de posibles destinos de viaje, cada uno con atributos como el nombre y la descripción.

2. **Obtención de recomendaciones (`get_recommendations` método)**: Este método genera una solicitud para el servicio Azure OpenAI según las preferencias del usuario y realiza una solicitud HTTP POST a la API de Azure OpenAI para obtener destinos con nueva clasificación y puntuaciones.

3. **Generación de la solicitud (`generate_prompt` método)**: Este método construye una solicitud para Azure OpenAI, que incluye las preferencias del usuario y la lista de destinos. La solicitud guía al modelo para volver a clasificar los destinos y asignarles puntuaciones según las preferencias proporcionadas.

4. **Llamada a la API**: La `requests` biblioteca se usa para realizar una solicitud HTTP POST al punto de conexión de la API de Azure OpenAI. La respuesta contiene los destinos con nueva clasificación y puntuaciones.

5. **Ejemplo de uso**: El agente de viajes recopila las preferencias del usuario (por ejemplo, el interés por las visitas turísticas y las culturas diversas) y usa el servicio Azure OpenAI para obtener recomendaciones de destinos de viaje con nueva clasificación y puntuaciones.

Asegúrate de reemplazar `your_azure_openai_api_key` por tu clave de API real de Azure OpenAI y `https://your-endpoint.com/...` por la URL real del punto de conexión de tu implementación de Azure OpenAI.

Al aprovechar el LLM para volver a clasificar y asignar puntuaciones, el agente de viajes puede ofrecer a los clientes recomendaciones de viaje más personalizadas y pertinentes, lo que mejora su experiencia general.

### RAG: técnica de indicaciones frente a herramienta

La generación aumentada por recuperación (RAG) puede ser tanto una técnica de indicaciones como una herramienta en el desarrollo de agentes de IA. Comprender la diferencia entre ambas opciones puede ayudarte a aprovechar RAG de manera más eficaz en tus proyectos.

#### RAG como técnica de indicaciones

**¿Qué es??**

- Como técnica de indicaciones, RAG consiste en formular consultas o indicaciones específicas para orientar la recuperación de información pertinente de un corpus o una base de datos extensa. Luego, esta información se usa para generar respuestas o acciones.

**Cómo funciona:**

1. **Formular indicaciones**: Crear indicaciones o consultas bien estructuradas según la tarea en cuestión o los datos proporcionados por el usuario.
2. **Recuperar información**: Usar las indicaciones para buscar datos pertinentes en una base de conocimientos o un conjunto de datos preexistente.
3. **Generar una respuesta**: Combinar la información recuperada con modelos de IA generativa para producir una respuesta completa y coherente.

**Ejemplo en un agente de viajes**:

- Entrada del usuario: «Quiero visitar museos en París».
- Indicación: «Encuentra los mejores museos de París».
- Información recuperada: detalles sobre el Museo del Louvre, el Museo de Orsay, etc.
- Respuesta generada: «Estos son algunos de los mejores museos de París: el Museo del Louvre, el Museo de Orsay y el Centro Pompidou».

#### RAG como herramienta

**¿Qué es??**

- Como herramienta, RAG es un sistema integrado que automatiza el proceso de recuperación y generación, lo que facilita que los desarrolladores implementen funcionalidades complejas de IA sin tener que redactar indicaciones manualmente para cada consulta.

**Cómo funciona:**

1. **Integración**: Integrar RAG en la arquitectura del agente de IA para que gestione automáticamente las tareas de recuperación y generación.
2. **Automatización**: La herramienta gestiona todo el proceso, desde recibir los datos del usuario hasta generar la respuesta final, sin necesidad de indicaciones explícitas para cada paso.
3. **Eficiencia**: Mejora el rendimiento del agente al agilizar el proceso de recuperación y generación, lo que permite ofrecer respuestas más rápidas y precisas.

**Ejemplo en un agente de viajes**:

- Entrada del usuario: «Quiero visitar museos en París».
- Herramienta RAG: recupera automáticamente información sobre museos y genera una respuesta.
- Respuesta generada: «Estos son algunos de los mejores museos de París: el Museo del Louvre, el Museo de Orsay y el Centro Pompidou».

### Comparación

| Aspecto                 | Técnica de indicaciones                                        | Herramienta                                                  |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **Manual frente a automático**| Formulación manual de indicaciones para cada consulta.               | Proceso automatizado de recuperación y generación.       |
| **Control**            | Ofrece más control sobre el proceso de recuperación.             | Agiliza y automatiza la recuperación y la generación.|
| **Flexibilidad**        | Permite personalizar las indicaciones según necesidades específicas.      | Más eficiente para implementaciones a gran escala.       |
| **Complejidad**         | Requiere redactar y ajustar las indicaciones.                  | Más fácil de integrar en la arquitectura de un agente de IA. |

### Ejemplos prácticos

**Ejemplo de técnica de indicaciones:**

```python
def search_museums_in_paris():
    prompt = "Find top museums in Paris"
    search_results = search_web(prompt)
    return search_results

museums = search_museums_in_paris()
print("Top Museums in Paris:", museums)
```

**Ejemplo de herramienta:**

```python
class Travel_Agent:
    def __init__(self):
        self.rag_tool = RAGTool()

    def get_museums_in_paris(self):
        user_input = "I want to visit museums in Paris."
        response = self.rag_tool.retrieve_and_generate(user_input)
        return response

travel_agent = Travel_Agent()
museums = travel_agent.get_museums_in_paris()
print("Top Museums in Paris:", museums)
```

### Evaluación de la relevancia

La evaluación de la relevancia es un aspecto crucial del rendimiento de los agentes de IA. Garantiza que la información que el agente recupera y genera sea adecuada, precisa y útil para el usuario. Veamos cómo evaluar la relevancia en los agentes de IA, con ejemplos prácticos y técnicas.

#### Conceptos clave para evaluar la relevancia

1. **Conciencia del contexto**:
   - El agente debe comprender el contexto de la consulta del usuario para recuperar y generar información pertinente.
   - Ejemplo: Si un usuario pregunta por los «mejores restaurantes de París», el agente debe tener en cuenta sus preferencias, como el tipo de cocina y el presupuesto.

2. **Precisión**:
   - La información proporcionada por el agente debe ser objetivamente correcta y estar actualizada.
   - Ejemplo: Recomendar restaurantes que estén abiertos actualmente y tengan buenas reseñas, en lugar de opciones desactualizadas o cerradas.

3. **Intención del usuario**:
   - El agente debe inferir la intención del usuario detrás de la consulta para proporcionar la información más pertinente.
   - Ejemplo: Si un usuario pregunta por «hoteles económicos», el agente debe dar prioridad a las opciones asequibles.

4. **Ciclo de retroalimentación**:
   - Recopilar y analizar continuamente los comentarios de los usuarios ayuda al agente a perfeccionar su proceso de evaluación de la relevancia.
   - Ejemplo: Incorporar las calificaciones y los comentarios de los usuarios sobre recomendaciones anteriores para mejorar las respuestas futuras.

#### Técnicas prácticas para evaluar la relevancia

1. **Puntuación de relevancia**:
   - Asignar una puntuación de relevancia a cada elemento recuperado según el grado en que coincida con la consulta y las preferencias del usuario.
   - Ejemplo:

     ```python
     def relevance_score(item, query):
         score = 0
         if item['category'] in query['interests']:
             score += 1
         if item['price'] <= query['budget']:
             score += 1
         if item['location'] == query['destination']:
             score += 1
         return score
     ```

2. **Filtrado y clasificación**:
   - Filtrar los elementos irrelevantes y clasificar los restantes según sus puntuaciones de relevancia.
   - Ejemplo:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **Procesamiento del lenguaje natural (NLP)**:
   - Usar técnicas de NLP para comprender la consulta del usuario y recuperar información pertinente.
   - Ejemplo:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **Integración de los comentarios de los usuarios**:
   - Recopilar comentarios de los usuarios sobre las recomendaciones proporcionadas y usarlos para ajustar futuras evaluaciones de relevancia.
   - Ejemplo:

     ```python
     def adjust_based_on_feedback(feedback, items):
         for item in items:
             if item['name'] in feedback['liked']:
                 item['relevance'] += 1
             if item['name'] in feedback['disliked']:
                 item['relevance'] -= 1
         return items
     ```

#### Ejemplo: evaluación de la relevancia en un agente de viajes

Aquí tienes un ejemplo práctico de cómo Travel Agent puede evaluar la relevancia de las recomendaciones de viaje:

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        ranked_hotels = self.filter_and_rank(hotels, self.user_preferences)
        itinerary = create_itinerary(flights, ranked_hotels, attractions)
        return itinerary

    def filter_and_rank(self, items, query):
        ranked_items = sorted(items, key=lambda item: self.relevance_score(item, query), reverse=True)
        return ranked_items[:10]  # Return top 10 relevant items

    def relevance_score(self, item, query):
        score = 0
        if item['category'] in query['interests']:
            score += 1
        if item['price'] <= query['budget']:
            score += 1
        if item['location'] == query['destination']:
            score += 1
        return score

    def adjust_based_on_feedback(self, feedback, items):
        for item in items:
            if item['name'] in feedback['liked']:
                item['relevance'] += 1
            if item['name'] in feedback['disliked']:
                item['relevance'] -= 1
        return items

# Example usage
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
updated_items = travel_agent.adjust_based_on_feedback(feedback, itinerary['hotels'])
print("Updated Itinerary with Feedback:", updated_items)
```

### Búsqueda basada en la intención

La búsqueda basada en la intención consiste en comprender e interpretar el propósito o el objetivo subyacente a la consulta del usuario para recuperar y generar la información más pertinente y útil. Este enfoque va más allá de la simple coincidencia de palabras clave y se centra en entender las necesidades reales y el contexto del usuario.

#### Conceptos clave para la búsqueda basada en la intención

1. **Comprensión de la intención del usuario**:
   - La intención del usuario se puede clasificar en tres tipos principales: informativa, de navegación y transaccional.
     - **Intención informativa**: El usuario busca información sobre un tema (por ejemplo, «¿Cuáles son los mejores museos de París?»).
     - **Intención de navegación**: El usuario quiere navegar a un sitio web o una página específicos (por ejemplo, «sitio web oficial del Museo del Louvre»).
     - **Intención transaccional**: El usuario quiere realizar una transacción, como reservar un vuelo o hacer una compra (por ejemplo, «Reservar un vuelo a París»).

2. **Conciencia del contexto**:
   - Analizar el contexto de la consulta del usuario ayuda a identificar su intención con precisión. Esto incluye tener en cuenta las interacciones anteriores, las preferencias del usuario y los detalles específicos de la consulta actual.

3. **Procesamiento del lenguaje natural (NLP)**:
   - Se emplean técnicas de NLP para comprender e interpretar las consultas en lenguaje natural de los usuarios. Esto incluye tareas como el reconocimiento de entidades, el análisis de sentimientos y el análisis sintáctico de consultas.

4. **Personalización**:
   - Personalizar los resultados de búsqueda según el historial, las preferencias y los comentarios del usuario mejora la relevancia de la información recuperada.

#### Ejemplo práctico: búsqueda basada en la intención en un agente de viajes

Tomemos Travel Agent como ejemplo para ver cómo se puede implementar la búsqueda basada en la intención.

1. **Recopilación de preferencias del usuario**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Comprensión de la intención del usuario**

   ```python
   def identify_intent(query):
       if "book" in query or "purchase" in query:
           return "transactional"
       elif "website" in query or "official" in query:
           return "navigational"
       else:
           return "informational"
   ```

3. **Conocimiento del contexto**

   ```python
   def analyze_context(query, user_history):
       # Combine current query with user history to understand context
       context = {
           "current_query": query,
           "user_history": user_history
       }
       return context
   ```

4. **Búsqueda y personalización de resultados**

   ```python
   def search_with_intent(query, preferences, user_history):
       intent = identify_intent(query)
       context = analyze_context(query, user_history)
       if intent == "informational":
           search_results = search_information(query, preferences)
       elif intent == "navigational":
           search_results = search_navigation(query)
       elif intent == "transactional":
           search_results = search_transaction(query, preferences)
       personalized_results = personalize_results(search_results, user_history)
       return personalized_results

   def search_information(query, preferences):
       # Example search logic for informational intent
       results = search_web(f"best {preferences['interests']} in {preferences['destination']}")
       return results

   def search_navigation(query):
       # Example search logic for navigational intent
       results = search_web(query)
       return results

   def search_transaction(query, preferences):
       # Example search logic for transactional intent
       results = search_web(f"book {query} to {preferences['destination']}")
       return results

   def personalize_results(results, user_history):
       # Example personalization logic
       personalized = [result for result in results if result not in user_history]
       return personalized[:10]  # Return top 10 personalized results
   ```

5. **Ejemplo de uso**

   ```python
   travel_agent = Travel_Agent()
   preferences = {
       "destination": "Paris",
       "interests": ["museums", "cuisine"]
   }
   travel_agent.gather_preferences(preferences)
   user_history = ["Louvre Museum website", "Book flight to Paris"]
   query = "best museums in Paris"
   results = search_with_intent(query, preferences, user_history)
   print("Search Results:", results)
   ```

---

## 4. Generación de código como herramienta

Los agentes generadores de código utilizan modelos de IA para escribir y ejecutar código, resolver problemas complejos y automatizar tareas.

### Agentes generadores de código

Los agentes generadores de código utilizan modelos de IA generativa para escribir y ejecutar código. Estos agentes pueden resolver problemas complejos, automatizar tareas y proporcionar información valiosa al generar y ejecutar código en diversos lenguajes de programación.

#### Aplicaciones prácticas

1. **Generación automatizada de código**: Genera fragmentos de código para tareas específicas, como el análisis de datos, el web scraping o el aprendizaje automático.
2. **SQL como RAG**: Utiliza consultas SQL para recuperar y manipular datos de bases de datos.
3. **Resolución de problemas**: Crea y ejecuta código para resolver problemas específicos, como optimizar algoritmos o analizar datos.

#### Ejemplo: agente generador de código para el análisis de datos

Imagina que estás diseñando un agente generador de código. Así podría funcionar:

1. **Tarea**: Analizar un conjunto de datos para identificar tendencias y patrones.
2. **Pasos**:
   - Cargar el conjunto de datos en una herramienta de análisis de datos.
   - Generar consultas SQL para filtrar y agregar los datos.
   - Ejecutar las consultas y recuperar los resultados.
   - Utilizar los resultados para generar visualizaciones y obtener información.
3. **Recursos necesarios**: Acceso al conjunto de datos, herramientas de análisis de datos y capacidades de SQL.
4. **Experiencia**: Utilizar los resultados de análisis anteriores para mejorar la precisión y pertinencia de los análisis futuros.

### Ejemplo: agente generador de código para Travel Agent

En este ejemplo, diseñaremos un agente generador de código, Travel Agent, para ayudar a los usuarios a planificar sus viajes mediante la generación y ejecución de código. Este agente puede encargarse de tareas como buscar opciones de viaje, filtrar resultados y elaborar un itinerario mediante IA generativa.

#### Descripción general del agente generador de código

1. **Recopilación de preferencias del usuario**: Recopila información del usuario, como el destino, las fechas del viaje, el presupuesto y sus intereses.
2. **Generación de código para obtener datos**: Genera fragmentos de código para recuperar datos sobre vuelos, hoteles y atracciones.
3. **Ejecución del código generado**: Ejecuta el código generado para obtener información en tiempo real.
4. **Generación del itinerario**: Organiza los datos obtenidos en un plan de viaje personalizado.
5. **Ajustes según los comentarios**: Recibe comentarios del usuario y, si es necesario, vuelve a generar código para perfeccionar los resultados.

#### Implementación paso a paso

1. **Recopilación de preferencias del usuario**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Generación de código para obtener datos**

   ```python
   def generate_code_to_fetch_data(preferences):
       # Example: Generate code to search for flights based on user preferences
       code = f"""
       def search_flights():
           import requests
           response = requests.get('https://api.example.com/flights', params={preferences})
           return response.json()
       """
       return code

   def generate_code_to_fetch_hotels(preferences):
       # Example: Generate code to search for hotels
       code = f"""
       def search_hotels():
           import requests
           response = requests.get('https://api.example.com/hotels', params={preferences})
           return response.json()
       """
       return code
   ```

3. **Ejecución del código generado**

   ```python
   def execute_code(code):
       # Execute the generated code using exec
       exec(code)
       result = locals()
       return result

   travel_agent = Travel_Agent()
   preferences = {
       "destination": "Paris",
       "dates": "2025-04-01 to 2025-04-10",
       "budget": "moderate",
       "interests": ["museums", "cuisine"]
   }
   travel_agent.gather_preferences(preferences)
   
   flight_code = generate_code_to_fetch_data(preferences)
   hotel_code = generate_code_to_fetch_hotels(preferences)
   
   flights = execute_code(flight_code)
   hotels = execute_code(hotel_code)

   print("Flight Options:", flights)
   print("Hotel Options:", hotels)
   ```

4. **Generación del itinerario**

   ```python
   def generate_itinerary(flights, hotels, attractions):
       itinerary = {
           "flights": flights,
           "hotels": hotels,
           "attractions": attractions
       }
       return itinerary

   attractions = search_attractions(preferences)
   itinerary = generate_itinerary(flights, hotels, attractions)
   print("Suggested Itinerary:", itinerary)
   ```

5. **Ajustes según los comentarios**

   ```python
   def adjust_based_on_feedback(feedback, preferences):
       # Adjust preferences based on user feedback
       if "liked" in feedback:
           preferences["favorites"] = feedback["liked"]
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       return preferences

   feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
   updated_preferences = adjust_based_on_feedback(feedback, preferences)
   
   # Regenerate and execute code with updated preferences
   updated_flight_code = generate_code_to_fetch_data(updated_preferences)
   updated_hotel_code = generate_code_to_fetch_hotels(updated_preferences)
   
   updated_flights = execute_code(updated_flight_code)
   updated_hotels = execute_code(updated_hotel_code)
   
   updated_itinerary = generate_itinerary(updated_flights, updated_hotels, attractions)
   print("Updated Itinerary:", updated_itinerary)
   ```

### Aprovechar la conciencia del entorno y el razonamiento

Basarse en el esquema de la tabla puede mejorar el proceso de generación de consultas, aprovechando la conciencia del entorno y el razonamiento.

Este es un ejemplo de cómo hacerlo:

1. **Comprensión del esquema**: El sistema comprenderá el esquema de la tabla y utilizará esta información como base para generar las consultas.
2. **Ajustes según los comentarios**: El sistema ajustará las preferencias del usuario en función de los comentarios y razonará qué campos del esquema deben actualizarse.
3. **Generación y ejecución de consultas**: El sistema generará y ejecutará consultas para obtener datos actualizados de vuelos y hoteles según las nuevas preferencias.

A continuación, se muestra un ejemplo actualizado de código Python que incorpora estos conceptos:

```python
def adjust_based_on_feedback(feedback, preferences, schema):
    # Adjust preferences based on user feedback
    if "liked" in feedback:
        preferences["favorites"] = feedback["liked"]
    if "disliked" in feedback:
        preferences["avoid"] = feedback["disliked"]
    # Reasoning based on schema to adjust other related preferences
    for field in schema:
        if field in preferences:
            preferences[field] = adjust_based_on_environment(feedback, field, schema)
    return preferences

def adjust_based_on_environment(feedback, field, schema):
    # Custom logic to adjust preferences based on schema and feedback
    if field in feedback["liked"]:
        return schema[field]["positive_adjustment"]
    elif field in feedback["disliked"]:
        return schema[field]["negative_adjustment"]
    return schema[field]["default"]

def generate_code_to_fetch_data(preferences):
    # Generate code to fetch flight data based on updated preferences
    return f"fetch_flights(preferences={preferences})"

def generate_code_to_fetch_hotels(preferences):
    # Generate code to fetch hotel data based on updated preferences
    return f"fetch_hotels(preferences={preferences})"

def execute_code(code):
    # Simulate execution of code and return mock data
    return {"data": f"Executed: {code}"}

def generate_itinerary(flights, hotels, attractions):
    # Generate itinerary based on flights, hotels, and attractions
    return {"flights": flights, "hotels": hotels, "attractions": attractions}

# Example schema
schema = {
    "favorites": {"positive_adjustment": "increase", "negative_adjustment": "decrease", "default": "neutral"},
    "avoid": {"positive_adjustment": "decrease", "negative_adjustment": "increase", "default": "neutral"}
}

# Example usage
preferences = {"favorites": "sightseeing", "avoid": "crowded places"}
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
updated_preferences = adjust_based_on_feedback(feedback, preferences, schema)

# Regenerate and execute code with updated preferences
updated_flight_code = generate_code_to_fetch_data(updated_preferences)
updated_hotel_code = generate_code_to_fetch_hotels(updated_preferences)

updated_flights = execute_code(updated_flight_code)
updated_hotels = execute_code(updated_hotel_code)

updated_itinerary = generate_itinerary(updated_flights, updated_hotels, feedback["liked"])
print("Updated Itinerary:", updated_itinerary)
```

#### Explicación: reservas basadas en comentarios

1. **Conocimiento del esquema**: El `schema` diccionario define cómo deben ajustarse las preferencias según los comentarios. Incluye campos como `favorites` y `avoid`, con los ajustes correspondientes.
2. **Ajuste de preferencias (`adjust_based_on_feedback` método)**: Este método ajusta las preferencias según los comentarios del usuario y el esquema.
3. **Ajustes basados en el entorno (`adjust_based_on_environment` método)**: Este método personaliza los ajustes según el esquema y los comentarios.
4. **Generación y ejecución de consultas**: El sistema genera código para obtener datos actualizados de vuelos y hoteles según las preferencias ajustadas y simula la ejecución de estas consultas.
5. **Generación del itinerario**: El sistema crea un itinerario actualizado según los nuevos datos de vuelos, hoteles y atracciones.

Al hacer que el sistema tenga en cuenta el entorno y razone según el esquema, puede generar consultas más precisas y pertinentes, lo que permite ofrecer mejores recomendaciones de viaje y una experiencia más personalizada para el usuario.

### Uso de SQL como generación aumentada por recuperación (RAG) como técnica

SQL (Lenguaje de consulta estructurado) es una herramienta potente para interactuar con bases de datos. Cuando se utiliza como parte de un enfoque de generación aumentada por recuperación (RAG) SQL puede recuperar datos pertinentes de bases de datos para fundamentar y generar respuestas o acciones en agentes de IA. Veamos cómo se puede utilizar SQL como técnica RAG en el contexto de Travel Agent.

#### Conceptos clave

1. **Interacción con bases de datos**:
   - SQL se utiliza para consultar bases de datos, recuperar información pertinente y manipular datos.
   - Ejemplo: obtener detalles de vuelos, información de hoteles y atracciones de una base de datos de viajes.

2. **Integración con RAG**:
   - Las consultas SQL se generan en función de la información y las preferencias del usuario.
   - Luego, los datos recuperados se utilizan para generar recomendaciones o acciones personalizadas.

3. **Generación dinámica de consultas**:
   - El agente de IA genera consultas SQL dinámicas según el contexto y las necesidades del usuario.
   - Ejemplo: personalizar consultas SQL para filtrar resultados según el presupuesto, las fechas y los intereses.

#### Aplicaciones

- **Generación automatizada de código**: Generar fragmentos de código para tareas específicas.
- **SQL como RAG**: Utilizar consultas SQL para manipular datos.
- **Resolución de problemas**: Crear y ejecutar código para resolver problemas.

**Ejemplo**:
Un agente de análisis de datos:

1. **Tarea**: Analizar un conjunto de datos para encontrar tendencias.
2. **Pasos**:
   - Cargar el conjunto de datos.
   - Generar consultas SQL para filtrar datos.
   - Ejecutar consultas y recuperar resultados.
   - Generar visualizaciones y obtener información.
3. **Recursos**: Acceso al conjunto de datos y capacidades de SQL.
4. **Experiencia**: Utilizar resultados anteriores para mejorar los análisis futuros.

#### Ejemplo práctico: uso de SQL en Travel Agent

1. **Recopilación de preferencias del usuario**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Generación de consultas SQL**

   ```python
   def generate_sql_query(table, preferences):
       query = f"SELECT * FROM {table} WHERE "
       conditions = []
       for key, value in preferences.items():
           conditions.append(f"{key}='{value}'")
       query += " AND ".join(conditions)
       return query
   ```

3. **Ejecución de consultas SQL**

   ```python
   import sqlite3

   def execute_sql_query(query, database="travel.db"):
       connection = sqlite3.connect(database)
       cursor = connection.cursor()
       cursor.execute(query)
       results = cursor.fetchall()
       connection.close()
       return results
   ```

4. **Generación de recomendaciones**

   ```python
   def generate_recommendations(preferences):
       flight_query = generate_sql_query("flights", preferences)
       hotel_query = generate_sql_query("hotels", preferences)
       attraction_query = generate_sql_query("attractions", preferences)
       
       flights = execute_sql_query(flight_query)
       hotels = execute_sql_query(hotel_query)
       attractions = execute_sql_query(attraction_query)
       
       itinerary = {
           "flights": flights,
           "hotels": hotels,
           "attractions": attractions
       }
       return itinerary

   travel_agent = Travel_Agent()
   preferences = {
       "destination": "Paris",
       "dates": "2025-04-01 to 2025-04-10",
       "budget": "moderate",
       "interests": ["museums", "cuisine"]
   }
   travel_agent.gather_preferences(preferences)
   itinerary = generate_recommendations(preferences)
   print("Suggested Itinerary:", itinerary)
   ```

#### Ejemplos de consultas SQL

1. **Consulta de vuelos**

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. **Consulta de hoteles**

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. **Consulta de atracciones**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

Al aprovechar SQL como parte de la generación aumentada por recuperación (RAG) los agentes de IA como Travel Agent pueden recuperar y utilizar dinámicamente datos pertinentes para ofrecer recomendaciones precisas y personalizadas.

### Ejemplo de metacognición

Para mostrar cómo se implementa la metacognición, creemos un agente sencillo que *reflexione sobre su proceso de toma de decisiones* mientras resuelve un problema. En este ejemplo, crearemos un sistema en el que un agente intenta optimizar la elección de un hotel, pero luego evalúa su propio razonamiento y ajusta su estrategia cuando comete errores o toma decisiones subóptimas.

Lo simularemos con un ejemplo básico en el que el agente selecciona hoteles según una combinación de precio y calidad, pero «reflexiona» sobre sus decisiones y realiza ajustes en consecuencia.

#### Cómo ilustra esto la metacognición:

1. **Decisión inicial**: El agente elegirá el hotel más barato sin comprender el impacto en la calidad.
2. **Reflexión y evaluación**: Tras la elección inicial, el agente comprobará, mediante los comentarios del usuario, si el hotel es una mala elección. Si descubre que la calidad del hotel era demasiado baja, reflexionará sobre su razonamiento.
3. **Ajuste de la estrategia**: El agente ajusta su estrategia a partir de su reflexión y cambia de «más barato» a «highest_quality», mejorando así su proceso de toma de decisiones en futuras iteraciones.

Este es un ejemplo:

```python
class HotelRecommendationAgent:
    def __init__(self):
        self.previous_choices = []  # Stores the hotels chosen previously
        self.corrected_choices = []  # Stores the corrected choices
        self.recommendation_strategies = ['cheapest', 'highest_quality']  # Available strategies

    def recommend_hotel(self, hotels, strategy):
        """
        Recommend a hotel based on the chosen strategy.
        The strategy can either be 'cheapest' or 'highest_quality'.
        """
        if strategy == 'cheapest':
            recommended = min(hotels, key=lambda x: x['price'])
        elif strategy == 'highest_quality':
            recommended = max(hotels, key=lambda x: x['quality'])
        else:
            recommended = None
        self.previous_choices.append((strategy, recommended))
        return recommended

    def reflect_on_choice(self):
        """
        Reflect on the last choice made and decide if the agent should adjust its strategy.
        The agent considers if the previous choice led to a poor outcome.
        """
        if not self.previous_choices:
            return "No choices made yet."

        last_choice_strategy, last_choice = self.previous_choices[-1]
        # Let's assume we have some user feedback that tells us whether the last choice was good or not
        user_feedback = self.get_user_feedback(last_choice)

        if user_feedback == "bad":
            # Adjust strategy if the previous choice was unsatisfactory
            new_strategy = 'highest_quality' if last_choice_strategy == 'cheapest' else 'cheapest'
            self.corrected_choices.append((new_strategy, last_choice))
            return f"Reflecting on choice. Adjusting strategy to {new_strategy}."
        else:
            return "The choice was good. No need to adjust."

    def get_user_feedback(self, hotel):
        """
        Simulate user feedback based on hotel attributes.
        For simplicity, assume if the hotel is too cheap, the feedback is "bad".
        If the hotel has quality less than 7, feedback is "bad".
        """
        if hotel['price'] < 100 or hotel['quality'] < 7:
            return "bad"
        return "good"

# Simulate a list of hotels (price and quality)
hotels = [
    {'name': 'Budget Inn', 'price': 80, 'quality': 6},
    {'name': 'Comfort Suites', 'price': 120, 'quality': 8},
    {'name': 'Luxury Stay', 'price': 200, 'quality': 9}
]

# Create an agent
agent = HotelRecommendationAgent()

# Step 1: The agent recommends a hotel using the "cheapest" strategy
recommended_hotel = agent.recommend_hotel(hotels, 'cheapest')
print(f"Recommended hotel (cheapest): {recommended_hotel['name']}")

# Step 2: The agent reflects on the choice and adjusts strategy if necessary
reflection_result = agent.reflect_on_choice()
print(reflection_result)

# Step 3: The agent recommends again, this time using the adjusted strategy
adjusted_recommendation = agent.recommend_hotel(hotels, 'highest_quality')
print(f"Adjusted hotel recommendation (highest_quality): {adjusted_recommendation['name']}")
```

#### Capacidades metacognitivas de los agentes

Lo fundamental aquí es la capacidad del agente para:
- Evaluar sus elecciones anteriores y su proceso de toma de decisiones.
- Ajustar su estrategia a partir de esa reflexión; es decir, poner en práctica la metacognición.

Esta es una forma sencilla de metacognición en la que el sistema puede ajustar su proceso de razonamiento según la retroalimentación interna.

### Conclusión

La metacognición es una herramienta potente que puede mejorar significativamente las capacidades de los agentes de IA. Al incorporar procesos metacognitivos, puedes diseñar agentes más inteligentes, adaptables y eficientes. Consulta los recursos adicionales para seguir explorando el fascinante mundo de la metacognición en los agentes de IA.

### ¿Tienes más preguntas sobre el patrón de diseño de metacognición?

Únete al [Discord de Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) para conocer a otros estudiantes, asistir a sesiones de consulta y obtener respuestas a tus preguntas sobre agentes de IA.

## Lección anterior

[Patrón de diseño multiagente](../08-multi-agent/README.md)

## Lección siguiente

[Agentes de IA en producción](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->