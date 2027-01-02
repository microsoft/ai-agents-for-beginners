[![Conception multi-agent](../../../translated_images/fr/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(Cliquez sur l’image ci-dessus pour voir la vidéo de cette leçon)_
# La métacognition dans les agents d’IA

## Introduction

Le [notebook Python](./code_samples/09-python-agent-framework.ipynb) s’exécute dans un projet Foundry avec votre connexion CLI. Suivez les [instructions de configuration du cours](../00-course-setup/README.md#verify-your-setup); la clé API présentée dans un exemple distinct ci-dessous n’est pas nécessaire pour le notebook.

Bienvenue dans cette leçon sur la métacognition dans les agents d’IA! Ce chapitre s’adresse aux débutants qui souhaitent comprendre comment les agents d’IA peuvent réfléchir à leurs propres processus de pensée. À la fin de cette leçon, vous maîtriserez les concepts clés et disposerez d’exemples pratiques pour appliquer la métacognition à la conception d’agents d’IA.

## Objectifs d’apprentissage

À l’issue de cette leçon, vous serez en mesure de :

1. Comprendre les implications des boucles de raisonnement dans les définitions d’agents.
2. Utiliser des techniques de planification et d’évaluation pour aider les agents à s’autocorriger.
3. Créer vos propres agents capables de manipuler du code pour accomplir des tâches.

## Introduction à la métacognition

La métacognition désigne les processus cognitifs d’ordre supérieur qui consistent à réfléchir à sa propre pensée. Pour les agents d’IA, cela signifie pouvoir évaluer et ajuster leurs actions en fonction d’une conscience d’eux-mêmes et de leurs expériences passées. La métacognition, ou « réflexion sur la pensée », est un concept important dans le développement de systèmes d’IA agentique. Elle suppose que les systèmes d’IA aient conscience de leurs processus internes et soient capables de surveiller, réguler et adapter leur comportement en conséquence. Tout comme nous le faisons lorsque nous prenons le pouls d’une situation ou examinons un problème. Cette conscience de soi peut aider les systèmes d’IA à prendre de meilleures décisions, à repérer les erreurs et à améliorer leurs performances au fil du temps — ce qui nous ramène au test de Turing et au débat sur la possibilité que l’IA prenne le contrôle.

Dans le contexte des systèmes d’IA agentique, la métacognition peut aider à relever plusieurs défis, notamment :
- Transparence : garantir que les systèmes d’IA puissent expliquer leur raisonnement et leurs décisions.
- Raisonnement : renforcer la capacité des systèmes d’IA à synthétiser des informations et à prendre des décisions judicieuses.
- Adaptation : permettre aux systèmes d’IA de s’adapter à de nouveaux environnements et à l’évolution des conditions.
- Perception : améliorer la précision avec laquelle les systèmes d’IA reconnaissent et interprètent les données de leur environnement.

### Qu’est-ce que la métacognition ?

La métacognition, ou « réflexion sur la pensée », est un processus cognitif d’ordre supérieur qui implique la conscience de soi et l’autorégulation de ses propres processus cognitifs. Dans le domaine de l’IA, la métacognition permet aux agents d’évaluer et d’adapter leurs stratégies et leurs actions, ce qui améliore leurs capacités de résolution de problèmes et de prise de décision. En comprenant la métacognition, vous pouvez concevoir des agents d’IA non seulement plus intelligents, mais aussi plus adaptables et plus efficaces. Une véritable métacognition se manifesterait par un raisonnement explicite de l’IA sur son propre raisonnement.

Exemple : « J’ai privilégié les vols les moins chers parce que… Je passe peut-être à côté des vols directs ; je vais donc vérifier à nouveau. ».
Suivre comment et pourquoi un itinéraire donné a été choisi.
- Noter que des erreurs ont été commises parce que les préférences de l’utilisateur de la dernière fois ont été trop prises en compte, puis modifier la stratégie de prise de décision, et pas seulement la recommandation finale.
- Repérer des schémas comme : « Chaque fois que je vois l’utilisateur mentionner “trop bondé”, je ne dois pas seulement supprimer certaines attractions, mais aussi reconnaître que ma méthode de sélection des “meilleures attractions” est défectueuse si je les classe toujours par popularité. »

### Importance de la métacognition dans les agents d’IA

La métacognition joue un rôle essentiel dans la conception d’agents d’IA, pour plusieurs raisons :

![Importance de la métacognition](../../../translated_images/fr/importance-of-metacognition.b381afe9aae352f7.webp)

- Réflexion sur soi : les agents peuvent évaluer leurs propres performances et repérer les points à améliorer.
- Adaptabilité : les agents peuvent modifier leurs stratégies en fonction de leurs expériences passées et de l’évolution de leur environnement.
- Correction des erreurs : les agents peuvent détecter et corriger les erreurs de manière autonome, pour obtenir des résultats plus précis.
- Gestion des ressources : les agents peuvent optimiser l’utilisation des ressources, comme le temps et la puissance de calcul, en planifiant et en évaluant leurs actions.

## Composants d’un agent d’IA

Avant d’aborder les processus métacognitifs, il est essentiel de comprendre les composants de base d’un agent d’IA. Un agent d’IA comprend généralement :

- Persona : la personnalité et les caractéristiques de l’agent, qui déterminent la façon dont il interagit avec les utilisateurs.
- Outils : les capacités et les fonctions dont l’agent dispose.
- Compétences : les connaissances et l’expertise de l’agent.

Ces composants fonctionnent ensemble pour créer une « unité d’expertise » capable d’accomplir des tâches précises.

**Exemple**:
Prenons l’exemple d’un agent de voyages : un service d’agent qui ne se contente pas de planifier vos vacances, mais adapte aussi son itinéraire en fonction des données en temps réel et des expériences de voyage passées des clients.

### Exemple : la métacognition dans un service d’agent de voyages

Imaginez que vous conceviez un service d’agent de voyages propulsé par l’IA. Cet agent, « Travel Agent », aide les utilisateurs à planifier leurs vacances. Pour intégrer la métacognition, Travel Agent doit évaluer et ajuster ses actions en fonction d’une conscience de soi et de ses expériences passées. Voici comment la métacognition pourrait intervenir :

#### Tâche en cours

La tâche en cours consiste à aider un utilisateur à planifier un voyage à Paris.

#### Étapes pour accomplir la tâche

1. **Recueillir les préférences de l’utilisateur**: Demander à l’utilisateur ses dates de voyage, son budget et ses centres d’intérêt ((par exemple, les musées, la cuisine, le shopping)), ainsi que toute exigence particulière.
2. **Récupérer les informations**: Rechercher des vols, des hébergements, des attractions et des restaurants correspondant aux préférences de l’utilisateur.
3. **Formuler des recommandations**: Fournir un itinéraire personnalisé avec les détails des vols, les réservations d’hôtel et des activités suggérées.
4. **Ajuster en fonction des commentaires**: Demander à l’utilisateur son avis sur les recommandations et apporter les ajustements nécessaires.

#### Ressources nécessaires

- Accès aux bases de données de réservation de vols et d’hôtels.
- Informations sur les attractions et les restaurants parisiens.
- Données issues des commentaires des utilisateurs lors d’interactions précédentes.

#### Expérience et réflexion sur soi

Travel Agent s’appuie sur la métacognition pour évaluer ses performances et tirer des enseignements de ses expériences passées. Par exemple :

1. **Analyser les commentaires des utilisateurs**: Travel Agent examine les commentaires des utilisateurs pour déterminer quelles recommandations ont été appréciées et lesquelles ne l’ont pas été. Il ajuste ses suggestions futures en conséquence.
2. **Adaptabilité**: Si un utilisateur a déjà indiqué ne pas aimer les endroits bondés, Travel Agent évitera à l’avenir de recommander les sites touristiques populaires aux heures de pointe.
3. **Correction des erreurs**: Si Travel Agent a commis une erreur lors d’une réservation passée, par exemple en suggérant un hôtel complet, il apprendra à vérifier plus rigoureusement les disponibilités avant de faire des recommandations.

#### Exemple pratique pour les développeurs

Voici à quoi pourrait ressembler un exemple simplifié du code de Travel Agent intégrant la métacognition :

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

#### Pourquoi la métacognition est importante

- **Réflexion sur soi**: Les agents peuvent analyser leurs performances et repérer les points à améliorer.
- **Adaptabilité**: Les agents peuvent modifier leurs stratégies en fonction des commentaires et de l’évolution des conditions.
- **Correction des erreurs**: Les agents peuvent détecter et corriger les erreurs de manière autonome.
- **Gestion des ressources**: Les agents peuvent optimiser l’utilisation des ressources, comme le temps et la puissance de calcul.

En intégrant la métacognition, Travel Agent peut fournir des recommandations de voyage plus personnalisées et précises, améliorant ainsi l’expérience globale de l’utilisateur.

---

## 2. Planification dans les agents

La planification est un composant essentiel du comportement des agents d’IA. Elle consiste à définir les étapes nécessaires pour atteindre un objectif en tenant compte de la situation actuelle, des ressources et des obstacles possibles.

### Éléments de la planification

- **Tâche en cours**: Définir clairement la tâche.
- **Étapes pour accomplir la tâche**: Décomposer la tâche en étapes réalisables.
- **Ressources nécessaires**: Identifier les ressources nécessaires.
- **Expérience**: S’appuyer sur les expériences passées pour planifier.

**Exemple**:
Voici les étapes que Travel Agent doit suivre pour aider efficacement un utilisateur à planifier son voyage :

### Étapes pour Travel Agent

1. **Recueillir les préférences de l’utilisateur**
   - Demander à l’utilisateur des précisions sur ses dates de voyage, son budget, ses centres d’intérêt et toute exigence particulière.
   - Exemples : « Quand prévoyez-vous de partir ? » « Quel est votre budget ? » « Quelles activités aimez-vous faire en vacances ? »

2. **Récupérer les informations**
   - Rechercher des options de voyage pertinentes en fonction des préférences de l’utilisateur.
   - **Vols**: Rechercher des vols disponibles correspondant au budget de l’utilisateur et à ses dates de voyage préférées.
   - **Hébergements**: Trouver des hôtels ou des locations correspondant aux préférences de l’utilisateur en matière d’emplacement, de prix et de commodités.
   - **Attractions et restaurants**: Repérer des attractions populaires, des activités et des options de restauration correspondant aux centres d’intérêt de l’utilisateur.

3. **Formuler des recommandations**
   - Compiler les informations récupérées dans un itinéraire personnalisé.
   - Fournir des détails sur les options de vol, les réservations d’hôtel et les activités suggérées, en veillant à adapter les recommandations aux préférences de l’utilisateur.

4. **Présenter l’itinéraire à l’utilisateur**
   - Présenter à l’utilisateur l’itinéraire proposé afin qu’il puisse l’examiner.
   - Exemple : « Voici un itinéraire suggéré pour votre voyage à Paris. Il comprend les détails des vols, les réservations d’hôtel et une liste d’activités et de restaurants recommandés. Dites-moi ce que vous en pensez!"

5. **Recueillir les commentaires**
   - Demander à l’utilisateur son avis sur l’itinéraire proposé.
   - Exemples : « Les options de vol vous conviennent-elles ? » « L’hôtel répond-il à vos besoins ? » « Y a-t-il des activités que vous aimeriez ajouter ou supprimer ? »

6. **Ajuster en fonction des commentaires**
   - Modifier l’itinéraire en fonction des commentaires de l’utilisateur.
   - Apporter les modifications nécessaires aux recommandations de vols, d’hébergements et d’activités afin qu’elles correspondent mieux aux préférences de l’utilisateur.

7. **Confirmation finale**
   - Présenter l’itinéraire mis à jour à l’utilisateur pour confirmation finale.
   - Exemple : « J’ai apporté les modifications en fonction de vos commentaires. Voici l’itinéraire mis à jour. Tout vous semble-t-il correct ? »

8. **Réserver et confirmer les réservations**
   - Une fois l’itinéraire approuvé par l’utilisateur, procéder à la réservation des vols, des hébergements et des activités prévues à l’avance.
   - Envoyer les détails de confirmation à l’utilisateur.

9. **Assurer un accompagnement continu**
   - Rester disponible pour aider l’utilisateur en cas de modification ou de demande supplémentaire avant et pendant son voyage.
   - Exemple : « Si vous avez besoin d’aide supplémentaire pendant votre voyage, n’hésitez pas à me contacter à tout moment!"

### Exemple d’interaction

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

## 3. Système RAG correctif

Commençons par comprendre la différence entre un outil RAG et le chargement préventif du contexte

![RAG et chargement du contexte](../../../translated_images/fr/rag-vs-context.9eae588520c00921.webp)

### Génération augmentée par récupération (RAG)

Le RAG associe un système de récupération à un modèle génératif. Lorsqu’une requête est formulée, le système de récupération extrait des documents ou des données pertinents d’une source externe, puis ces informations viennent enrichir l’entrée du modèle génératif. Le modèle peut ainsi produire des réponses plus précises et mieux adaptées au contexte.

Dans un système RAG, l’agent récupère des informations pertinentes dans une base de connaissances et les utilise pour générer des réponses ou des actions appropriées.

### Approche RAG corrective

L’approche RAG corrective consiste à utiliser les techniques RAG pour corriger les erreurs et améliorer la précision des agents d’IA. Elle implique :

1. **Technique de formulation des requêtes**: Utiliser des requêtes précises pour guider l’agent dans la récupération des informations pertinentes.
2. **Outil**: Mettre en œuvre des algorithmes et des mécanismes qui permettent à l’agent d’évaluer la pertinence des informations récupérées et de générer des réponses précises.
3. **Évaluation**: Évaluer continuellement les performances de l’agent et effectuer des ajustements afin d’améliorer sa précision et son efficacité.

#### Exemple : RAG correctif dans un agent de recherche

Prenons l’exemple d’un agent de recherche qui récupère des informations sur le Web pour répondre aux questions des utilisateurs. L’approche RAG corrective pourrait impliquer :

1. **Technique de formulation des requêtes**: Formuler des requêtes de recherche à partir des demandes de l’utilisateur.
2. **Outil**: Utiliser des algorithmes de traitement du langage naturel et d’apprentissage automatique pour classer et filtrer les résultats de recherche.
3. **Évaluation**: Analyser les commentaires des utilisateurs pour repérer et corriger les inexactitudes dans les informations récupérées.

### RAG correctif dans Travel Agent

RAG correctif (Génération augmentée par récupération) améliore la capacité d’une IA à récupérer et à générer des informations tout en corrigeant les éventuelles inexactitudes. Voyons comment Travel Agent peut utiliser l’approche RAG corrective pour fournir des recommandations de voyage plus précises et pertinentes.

Cela implique :

- **Technique de formulation des requêtes:** Utiliser des requêtes précises pour guider l’agent dans la récupération des informations pertinentes.
- **Outil:** Mettre en œuvre des algorithmes et des mécanismes qui permettent à l’agent d’évaluer la pertinence des informations récupérées et de générer des réponses précises.
- **Évaluation:** Évaluer continuellement les performances de l’agent et effectuer des ajustements afin d’améliorer sa précision et son efficacité.

#### Étapes de mise en œuvre du RAG correctif dans Travel Agent

1. **Interaction initiale avec l’utilisateur**
   - Travel Agent recueille auprès de l’utilisateur ses préférences initiales, comme la destination, les dates de voyage, le budget et les centres d’intérêt.
   - Exemple :

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. **Récupération des informations**
   - Travel Agent récupère des informations sur les vols, les hébergements, les attractions et les restaurants en fonction des préférences de l’utilisateur.
   - Exemple :

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **Génération des recommandations initiales**
   - Travel Agent utilise les informations récupérées pour générer un itinéraire personnalisé.
   - Exemple :

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **Recueil des commentaires de l’utilisateur**
   - Travel Agent demande à l’utilisateur son avis sur les recommandations initiales.
   - Exemple :

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **Processus RAG correctif**
   - **Technique de formulation des requêtes**: Travel Agent formule de nouvelles requêtes de recherche en fonction des commentaires de l’utilisateur.
     - Exemple :

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **Outil**: Travel Agent utilise des algorithmes pour classer et filtrer les nouveaux résultats de recherche, en accordant la priorité à leur pertinence au regard des commentaires de l’utilisateur.
     - Exemple :

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **Évaluation**: Travel Agent évalue continuellement la pertinence et la précision de ses recommandations en analysant les commentaires de l’utilisateur et en apportant les ajustements nécessaires.
     - Exemple :

       ```python
       def adjust_preferences(preferences, feedback):
           if "liked" in feedback:
               preferences["favorites"] = feedback["liked"]
           if "disliked" in feedback:
               preferences["avoid"] = feedback["disliked"]
           return preferences

       preferences = adjust_preferences(preferences, feedback)
       ```

#### Exemple pratique

Voici un exemple simplifié de code Python intégrant l’approche RAG corrective dans Travel Agent :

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

### Chargement préventif du contexte

Le chargement préventif du contexte consiste à charger dans le modèle des informations contextuelles ou générales pertinentes avant le traitement d’une requête. Ainsi, le modèle dispose de ces informations dès le départ et peut générer des réponses mieux informées sans avoir à récupérer des données supplémentaires pendant le processus.

Voici un exemple simplifié de ce à quoi pourrait ressembler un chargement préventif du contexte pour une application d’agent de voyage en Python :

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

#### Explication

1. **Initialisation (`__init__` méthode)**: La `TravelAgent` classe précharge un dictionnaire contenant des informations sur des destinations populaires telles que Paris, Tokyo, New York et Sydney. Ce dictionnaire comprend des détails comme le pays, la devise, la langue et les principales attractions de chaque destination.

2. **Récupération des informations (`get_destination_info` méthode)**: Lorsqu’un utilisateur pose une question sur une destination précise, la `get_destination_info` méthode récupère les informations pertinentes dans le dictionnaire de contexte préchargé.

En préchargeant le contexte, l’application d’agent de voyage peut répondre rapidement aux demandes des utilisateurs sans avoir à récupérer ces informations depuis une source externe en temps réel. L’application gagne ainsi en efficacité et en réactivité.

### Amorcer le plan avec un objectif avant les itérations

Amorcer un plan avec un objectif consiste à commencer en ayant en tête une finalité ou un résultat clairement défini. En définissant cet objectif à l’avance, le modèle peut s’en servir comme principe directeur tout au long du processus itératif. Cela permet de veiller à ce que chaque itération rapproche du résultat souhaité, rendant le processus plus efficace et mieux ciblé.

Voici un exemple illustrant comment amorcer, avant les itérations, un plan de voyage avec un objectif pour un agent de voyage en Python :

### Scénario

Un agent de voyage souhaite planifier des vacances sur mesure pour un client. L’objectif est de créer un itinéraire qui maximise la satisfaction du client en fonction de ses préférences et de son budget.

### Étapes

1. Définir les préférences et le budget du client.
2. Amorcer le plan initial en fonction de ces préférences.
3. Itérer pour affiner le plan et optimiser la satisfaction du client.

#### Code Python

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

#### Explication du code

1. **Initialisation (`__init__` méthode)**: La `TravelAgent` classe est initialisée avec une liste de destinations potentielles, chacune possédant des attributs tels que le nom, le coût et le type d’activité.

2. **Amorçage du plan (`bootstrap_plan` méthode)**: Cette méthode crée un plan de voyage initial en fonction des préférences et du budget du client. Elle parcourt la liste des destinations et les ajoute au plan si elles correspondent aux préférences du client et respectent son budget.

3. **Correspondance avec les préférences (`match_preferences` méthode)**: Cette méthode vérifie si une destination correspond aux préférences du client.

4. **Itération sur le plan (`iterate_plan` méthode)**: Cette méthode affine le plan initial en essayant de remplacer chaque destination du plan par une meilleure option, en tenant compte des préférences du client et des contraintes budgétaires.

5. **Calcul du coût (`calculate_cost` méthode)**: Cette méthode calcule le coût total du plan actuel, y compris celui d’une éventuelle nouvelle destination.

#### Exemple d’utilisation

- **Plan initial**: L’agent de voyage crée un plan initial en fonction des préférences du client en matière de visites touristiques et d’un budget de $2000.
- **Plan affiné**: L’agent de voyage itère sur le plan en l’optimisant selon les préférences et le budget du client.

En amorçant le plan à partir d’un objectif clair (par exemple, maximiser la satisfaction du client) et en itérant pour l’affiner, l’agent de voyage peut créer un itinéraire sur mesure et optimisé pour le client. Cette approche garantit que le plan de voyage correspond dès le départ aux préférences et au budget du client, et qu’il s’améliore à chaque itération.

### Tirer parti des LLM pour le reclassement et la notation

Les grands modèles de langage (LLM) peuvent servir au reclassement et à la notation en évaluant la pertinence et la qualité des documents récupérés ou des réponses générées. Voici comment cela fonctionne :

**Récupération:** L’étape initiale de récupération extrait un ensemble de documents ou de réponses candidats en fonction de la requête.

**Reclassement:** Le LLM évalue ces éléments candidats et les reclasse en fonction de leur pertinence et de leur qualité. Cette étape garantit que les informations les plus pertinentes et de meilleure qualité sont présentées en premier.

**Notation:** Le LLM attribue une note à chaque élément candidat, reflétant sa pertinence et sa qualité. Cela aide à sélectionner la meilleure réponse ou le meilleur document pour l’utilisateur.

En tirant parti des LLM pour le reclassement et la notation, le système peut fournir des informations plus exactes et pertinentes dans leur contexte, améliorant ainsi l’expérience globale de l’utilisateur.

Voici un exemple montrant comment un agent de voyage pourrait utiliser un grand modèle de langage (LLM) pour reclasser et noter des destinations de voyage en fonction des préférences de l’utilisateur, en Python :

#### Scénario : voyage en fonction des préférences

Un agent de voyage souhaite recommander au client les meilleures destinations en fonction de ses préférences. Le LLM aidera à reclasser et à noter les destinations afin que les options les plus pertinentes soient présentées.

#### Étapes :

1. Recueillir les préférences de l’utilisateur.
2. Récupérer une liste de destinations de voyage potentielles.
3. Utiliser le LLM pour reclasser et noter les destinations en fonction des préférences de l’utilisateur.

Voici comment mettre à jour l’exemple précédent pour utiliser Azure OpenAI Services :

#### Prérequis

1. Vous devez disposer d’un abonnement Azure.
2. Créez une ressource Azure OpenAI et obtenez votre clé API.

#### Exemple de code Python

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

#### Explication du code : Preference Booker

1. **Initialisation**: La `TravelAgent` classe est initialisée avec une liste de destinations de voyage potentielles, chacune possédant des attributs comme le nom et la description.

2. **Obtention de recommandations (`get_recommendations` méthode)**: Cette méthode génère une invite pour le service Azure OpenAI en fonction des préférences de l’utilisateur, puis envoie une requête HTTP POST à l’API Azure OpenAI pour obtenir des destinations reclassées et notées.

3. **Génération de l’invite (`generate_prompt` méthode)**: Cette méthode construit une invite pour Azure OpenAI, comprenant les préférences de l’utilisateur et la liste des destinations. L’invite indique au modèle de reclasser et de noter les destinations en fonction des préférences fournies.

4. **Appel API**: La `requests` bibliothèque sert à envoyer une requête HTTP POST au point de terminaison de l’API Azure OpenAI. La réponse contient les destinations reclassées et notées.

5. **Exemple d’utilisation**: L’agent de voyage recueille les préférences de l’utilisateur (par exemple, son intérêt pour les visites touristiques et la diversité culturelle) et utilise le service Azure OpenAI pour obtenir des recommandations de destinations de voyage reclassées et notées.

Veillez à remplacer `your_azure_openai_api_key` par votre véritable clé API Azure OpenAI et `https://your-endpoint.com/...` par l’URL réelle du point de terminaison de votre déploiement Azure OpenAI.

En tirant parti du LLM pour le reclassement et la notation, l’agent de voyage peut proposer aux clients des recommandations de voyage plus personnalisées et pertinentes, améliorant ainsi leur expérience globale.

### RAG : technique d’invite ou outil

La génération augmentée par récupération (RAG) peut être à la fois une technique d’invite et un outil dans le développement d’agents d’IA. Comprendre la distinction entre les deux peut vous aider à tirer le meilleur parti de RAG dans vos projets.

#### RAG comme technique d’invite

**De quoi s’agit-il?**

- En tant que technique d’invite, RAG consiste à formuler des requêtes ou des invites précises pour guider la récupération d’informations pertinentes à partir d’un vaste corpus ou d’une base de données. Ces informations servent ensuite à générer des réponses ou des actions.

**Fonctionnement:**

1. **Formuler des invites**: Créer des invites ou des requêtes bien structurées en fonction de la tâche à accomplir ou de la demande de l’utilisateur.
2. **Récupérer des informations**: Utiliser les invites pour rechercher des données pertinentes dans une base de connaissances ou un jeu de données existant.
3. **Générer une réponse**: Combiner les informations récupérées avec des modèles d’IA générative pour produire une réponse complète et cohérente.

**Exemple avec un agent de voyage**:

- Demande de l’utilisateur : « Je veux visiter des musées à Paris. »
- Invite : « Trouver les meilleurs musées de Paris. »
- Informations récupérées : renseignements sur le musée du Louvre, le musée d’Orsay, etc.
- Réponse générée : « Voici quelques-uns des meilleurs musées de Paris : le musée du Louvre, le musée d’Orsay et le Centre Pompidou. »

#### RAG comme outil

**De quoi s’agit-il?**

- En tant qu’outil, RAG est un système intégré qui automatise le processus de récupération et de génération. Les développeurs peuvent ainsi mettre en œuvre plus facilement des fonctionnalités d’IA complexes sans avoir à rédiger manuellement des invites pour chaque requête.

**Fonctionnement:**

1. **Intégration**: Intégrer RAG à l’architecture de l’agent d’IA afin qu’il puisse gérer automatiquement les tâches de récupération et de génération.
2. **Automatisation**: L’outil gère l’ensemble du processus, de la réception de la demande de l’utilisateur à la génération de la réponse finale, sans nécessiter d’invites explicites à chaque étape.
3. **Efficacité**: Améliore les performances de l’agent en rationalisant le processus de récupération et de génération, ce qui permet des réponses plus rapides et plus exactes.

**Exemple avec un agent de voyage**:

- Demande de l’utilisateur : « Je veux visiter des musées à Paris. »
- Outil RAG : récupère automatiquement des informations sur les musées et génère une réponse.
- Réponse générée : « Voici quelques-uns des meilleurs musées de Paris : le musée du Louvre, le musée d’Orsay et le Centre Pompidou. »

### Comparaison

| Aspect                 | Technique d’invite                                        | Outil                                                  |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **Manuel ou automatique**| Formulation manuelle d’invites pour chaque requête.               | Processus automatisé de récupération et de génération.       |
| **Contrôle**            | Offre un meilleur contrôle du processus de récupération.             | Rationalise et automatise la récupération et la génération.|
| **Flexibilité**        | Permet de personnaliser les invites en fonction de besoins spécifiques.      | Plus efficace pour les déploiements à grande échelle.       |
| **Complexité**         | Nécessite de rédiger et d’ajuster les invites.                  | Plus facile à intégrer à l’architecture d’un agent d’IA. |

### Exemples pratiques

**Exemple de technique d’invite:**

```python
def search_museums_in_paris():
    prompt = "Find top museums in Paris"
    search_results = search_web(prompt)
    return search_results

museums = search_museums_in_paris()
print("Top Museums in Paris:", museums)
```

**Exemple d’outil:**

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

### Évaluation de la pertinence

L’évaluation de la pertinence est un aspect essentiel des performances d’un agent d’IA. Elle garantit que les informations récupérées et générées par l’agent sont appropriées, exactes et utiles à l’utilisateur. Voyons comment évaluer la pertinence des agents d’IA, à l’aide d’exemples pratiques et de techniques.

#### Concepts clés de l’évaluation de la pertinence

1. **Prise en compte du contexte**:
   - L’agent doit comprendre le contexte de la demande de l’utilisateur afin de récupérer et de générer des informations pertinentes.
   - Exemple : si un utilisateur demande les « meilleurs restaurants à Paris », l’agent doit tenir compte de ses préférences, comme le type de cuisine et le budget.

2. **Exactitude**:
   - Les informations fournies par l’agent doivent être factuellement exactes et à jour.
   - Exemple : recommander des restaurants actuellement ouverts et bien notés plutôt que des établissements fermés ou dont les informations sont obsolètes.

3. **Intention de l’utilisateur**:
   - L’agent doit déduire l’intention de l’utilisateur derrière sa demande afin de fournir les informations les plus pertinentes.
   - Exemple : si un utilisateur demande des « hôtels économiques », l’agent doit privilégier les options abordables.

4. **Boucle de rétroaction**:
   - Recueillir et analyser en continu les commentaires des utilisateurs aide l’agent à affiner son processus d’évaluation de la pertinence.
   - Exemple : intégrer les notes et les commentaires des utilisateurs sur les recommandations précédentes afin d’améliorer les réponses futures.

#### Techniques pratiques d’évaluation de la pertinence

1. **Notation de la pertinence**:
   - Attribuer une note de pertinence à chaque élément récupéré selon son adéquation avec la demande et les préférences de l’utilisateur.
   - Exemple :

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

2. **Filtrage et classement**:
   - Écarter les éléments non pertinents et classer les autres en fonction de leur note de pertinence.
   - Exemple :

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **Traitement du langage naturel (TLN)**:
   - Utiliser des techniques de TLN pour comprendre la demande de l’utilisateur et récupérer des informations pertinentes.
   - Exemple :

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **Intégration des commentaires des utilisateurs**:
   - Recueillir les commentaires des utilisateurs sur les recommandations fournies et les utiliser pour ajuster les évaluations de pertinence futures.
   - Exemple :

     ```python
     def adjust_based_on_feedback(feedback, items):
         for item in items:
             if item['name'] in feedback['liked']:
                 item['relevance'] += 1
             if item['name'] in feedback['disliked']:
                 item['relevance'] -= 1
         return items
     ```

#### Exemple : évaluer la pertinence avec un agent de voyage

Voici un exemple pratique montrant comment Travel Agent peut évaluer la pertinence des recommandations de voyage :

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

### Recherche fondée sur l’intention

La recherche fondée sur l’intention consiste à comprendre et à interpréter le but ou l’objectif sous-jacent à la demande d’un utilisateur afin de récupérer et de générer les informations les plus pertinentes et utiles. Cette approche va au-delà de la simple correspondance des mots-clés et vise à cerner les besoins réels et le contexte de l’utilisateur.

#### Concepts clés de la recherche fondée sur l’intention

1. **Compréhension de l’intention de l’utilisateur**:
   - L’intention de l’utilisateur peut être classée en trois grandes catégories : informationnelle, navigationnelle et transactionnelle.
     - **Intention informationnelle**: L’utilisateur recherche des informations sur un sujet (par exemple : « Quels sont les meilleurs musées de Paris ? »).
     - **Intention navigationnelle**: L’utilisateur souhaite accéder à un site Web ou à une page en particulier (par exemple : « Site officiel du musée du Louvre »).
     - **Intention transactionnelle**: L’utilisateur souhaite effectuer une transaction, comme réserver un vol ou effectuer un achat (par exemple : « Réserver un vol pour Paris »).

2. **Prise en compte du contexte**:
   - L’analyse du contexte de la demande de l’utilisateur aide à déterminer correctement son intention. Il faut notamment tenir compte des interactions précédentes, des préférences de l’utilisateur et des détails précis de la demande actuelle.

3. **Traitement du langage naturel (TLN)**:
   - Les techniques de TLN servent à comprendre et à interpréter les requêtes en langage naturel fournies par les utilisateurs. Elles comprennent notamment la reconnaissance d’entités, l’analyse des sentiments et l’analyse syntaxique des requêtes.

4. **Personnalisation**:
   - La personnalisation des résultats de recherche en fonction de l’historique, des préférences et des commentaires de l’utilisateur améliore la pertinence des informations récupérées.

#### Exemple pratique : recherche fondée sur l’intention avec un agent de voyage

Prenons Travel Agent comme exemple pour voir comment mettre en œuvre une recherche fondée sur l’intention.

1. **Recueillir les préférences de l’utilisateur**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Comprendre l’intention de l’utilisateur**

   ```python
   def identify_intent(query):
       if "book" in query or "purchase" in query:
           return "transactional"
       elif "website" in query or "official" in query:
           return "navigational"
       else:
           return "informational"
   ```

3. **Prise en compte du contexte**

   ```python
   def analyze_context(query, user_history):
       # Combine current query with user history to understand context
       context = {
           "current_query": query,
           "user_history": user_history
       }
       return context
   ```

4. **Rechercher et personnaliser les résultats**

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

5. **Exemple d’utilisation**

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

## 4. Générer du code comme outil

Les agents de génération de code utilisent des modèles d’IA pour écrire et exécuter du code, résoudre des problèmes complexes et automatiser des tâches.

### Agents de génération de code

Les agents de génération de code utilisent des modèles d’IA générative pour écrire et exécuter du code. Ils peuvent résoudre des problèmes complexes, automatiser des tâches et fournir des informations précieuses en générant et en exécutant du code dans divers langages de programmation.

#### Applications pratiques

1. **Génération automatique de code**: Générer des extraits de code pour des tâches spécifiques, comme l’analyse de données, le web scraping ou l’apprentissage automatique.
2. **SQL comme RAG**: Utiliser des requêtes SQL pour récupérer et manipuler des données dans des bases de données.
3. **Résolution de problèmes**: Créer et exécuter du code pour résoudre des problèmes spécifiques, comme l’optimisation d’algorithmes ou l’analyse de données.

#### Exemple : agent de génération de code pour l’analyse de données

Imaginez que vous conceviez un agent de génération de code. Voici comment il pourrait fonctionner :

1. **Tâche**: Analyser un jeu de données afin d’identifier des tendances et des modèles.
2. **Étapes**:
   - Charger le jeu de données dans un outil d’analyse de données.
   - Générer des requêtes SQL pour filtrer et agréger les données.
   - Exécuter les requêtes et récupérer les résultats.
   - Utiliser les résultats pour générer des visualisations et des informations.
3. **Ressources nécessaires**: Accès au jeu de données, outils d’analyse de données et capacités SQL.
4. **Expérience**: Utiliser les résultats d’analyses précédentes pour améliorer la précision et la pertinence des analyses futures.

### Exemple : agent de génération de code pour une agence de voyages

Dans cet exemple, nous allons concevoir un agent de génération de code, Travel Agent, pour aider les utilisateurs à planifier leurs voyages en générant et en exécutant du code. Cet agent peut effectuer des tâches telles que rechercher des options de voyage, filtrer les résultats et composer un itinéraire à l’aide de l’IA générative.

#### Présentation de l’agent de génération de code

1. **Recueil des préférences de l’utilisateur**: Recueille les informations fournies par l’utilisateur, comme la destination, les dates du voyage, le budget et les centres d’intérêt.
2. **Génération de code pour récupérer des données**: Génère des extraits de code pour récupérer des données sur les vols, les hôtels et les attractions.
3. **Exécution du code généré**: Exécute le code généré pour récupérer des informations en temps réel.
4. **Génération de l’itinéraire**: Compile les données récupérées pour créer un programme de voyage personnalisé.
5. **Ajustement en fonction des commentaires**: Recueille les commentaires de l’utilisateur et régénère le code si nécessaire afin d’affiner les résultats.

#### Mise en œuvre étape par étape

1. **Recueil des préférences de l’utilisateur**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Génération de code pour récupérer des données**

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

3. **Exécution du code généré**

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

4. **Génération de l’itinéraire**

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

5. **Ajustement en fonction des commentaires**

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

### Tirer parti de la prise en compte de l’environnement et du raisonnement

Le processus de génération des requêtes peut en effet être amélioré en s’appuyant sur le schéma de la table, grâce à la prise en compte de l’environnement et au raisonnement.

Voici un exemple de mise en œuvre :

1. **Comprendre le schéma**: Le système comprendra le schéma de la table et s’appuiera sur ces informations pour générer les requêtes.
2. **Ajustement en fonction des commentaires**: Le système ajustera les préférences de l’utilisateur en fonction de ses commentaires et déterminera quels champs du schéma doivent être mis à jour.
3. **Génération et exécution des requêtes**: Le système générera et exécutera des requêtes pour récupérer les données mises à jour sur les vols et les hôtels en fonction des nouvelles préférences.

Voici un exemple de code Python mis à jour qui intègre ces concepts :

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

#### Explication – Réservation en fonction des commentaires

1. **Prise en compte du schéma**: Le `schema` dictionnaire définit la façon dont les préférences doivent être ajustées en fonction des commentaires. Il comprend des champs tels que `favorites` et `avoid`, avec les ajustements correspondants.
2. **Ajustement des préférences (`adjust_based_on_feedback` méthode)**: Cette méthode ajuste les préférences en fonction des commentaires de l’utilisateur et du schéma.
3. **Ajustements en fonction de l’environnement (`adjust_based_on_environment` méthode)**: Cette méthode personnalise les ajustements en fonction du schéma et des commentaires.
4. **Génération et exécution des requêtes**: Le système génère du code pour récupérer les données mises à jour sur les vols et les hôtels en fonction des préférences ajustées, puis simule l’exécution de ces requêtes.
5. **Génération de l’itinéraire**: Le système crée un itinéraire mis à jour à partir des nouvelles données sur les vols, les hôtels et les attractions.

En tenant compte de l’environnement et en raisonnant à partir du schéma, le système peut générer des requêtes plus précises et pertinentes, ce qui permet de proposer de meilleures recommandations de voyage et une expérience utilisateur plus personnalisée.

### Utiliser SQL comme technique de génération augmentée par récupération (RAG) Technique

SQL (Structured Query Language) est un outil puissant pour interagir avec les bases de données. Utilisé dans le cadre d’une approche de génération augmentée par récupération (RAG) SQL peut récupérer des données pertinentes dans des bases de données afin d’éclairer et de générer des réponses ou des actions dans des agents d’IA. Voyons comment SQL peut être utilisé comme technique RAG dans le contexte de Travel Agent.

#### Concepts clés

1. **Interaction avec les bases de données**:
   - SQL sert à interroger des bases de données, à récupérer des informations pertinentes et à manipuler des données.
   - Exemple : récupérer les détails des vols, les informations sur les hôtels et les attractions à partir d’une base de données de voyage.

2. **Intégration à RAG**:
   - Les requêtes SQL sont générées à partir des informations et des préférences de l’utilisateur.
   - Les données récupérées servent ensuite à générer des recommandations ou des actions personnalisées.

3. **Génération dynamique de requêtes**:
   - L’agent d’IA génère des requêtes SQL dynamiques en fonction du contexte et des besoins de l’utilisateur.
   - Exemple : personnaliser les requêtes SQL pour filtrer les résultats selon le budget, les dates et les centres d’intérêt.

#### Applications

- **Génération automatique de code**: Générer des extraits de code pour des tâches spécifiques.
- **SQL comme RAG**: Utiliser des requêtes SQL pour manipuler des données.
- **Résolution de problèmes**: Créer et exécuter du code pour résoudre des problèmes.

**Exemple**:
Un agent d’analyse de données :

1. **Tâche**: Analyser un jeu de données afin d’en dégager les tendances.
2. **Étapes**:
   - Charger le jeu de données.
   - Générer des requêtes SQL pour filtrer les données.
   - Exécuter les requêtes et récupérer les résultats.
   - Générer des visualisations et des informations.
3. **Ressources**: Accès au jeu de données, capacités SQL.
4. **Expérience**: Utiliser les résultats antérieurs pour améliorer les analyses futures.

#### Exemple pratique : utiliser SQL dans Travel Agent

1. **Recueil des préférences de l’utilisateur**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Génération de requêtes SQL**

   ```python
   def generate_sql_query(table, preferences):
       query = f"SELECT * FROM {table} WHERE "
       conditions = []
       for key, value in preferences.items():
           conditions.append(f"{key}='{value}'")
       query += " AND ".join(conditions)
       return query
   ```

3. **Exécution des requêtes SQL**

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

4. **Génération de recommandations**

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

#### Exemples de requêtes SQL

1. **Requête sur les vols**

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. **Requête sur les hôtels**

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. **Requête sur les attractions**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

En utilisant SQL dans le cadre de la génération augmentée par récupération (RAG) les agents d’IA comme Travel Agent peuvent récupérer et exploiter dynamiquement des données pertinentes afin de fournir des recommandations précises et personnalisées.

### Exemple de métacognition

Pour illustrer la mise en œuvre de la métacognition, créons un agent simple qui *réfléchit à son processus de prise de décision* lorsqu’il résout un problème. Dans cet exemple, nous allons créer un système dans lequel un agent tente d’optimiser le choix d’un hôtel, puis évalue son propre raisonnement et ajuste sa stratégie lorsqu’il commet des erreurs ou fait des choix sous-optimaux.

Nous allons simuler cela à l’aide d’un exemple simple où l’agent sélectionne des hôtels en fonction d’une combinaison du prix et de la qualité, mais où il « réfléchit » à ses décisions et les ajuste en conséquence.

#### Comment cela illustre la métacognition :

1. **Décision initiale**: L’agent choisira l’hôtel le moins cher, sans tenir compte de l’incidence de la qualité.
2. **Réflexion et évaluation**: Après le choix initial, l’agent vérifiera, à l’aide des commentaires de l’utilisateur, si l’hôtel est un « mauvais » choix. S’il constate que la qualité de l’hôtel était trop faible, il réexaminera son raisonnement.
3. **Ajustement de la stratégie**: L’agent ajuste sa stratégie à partir de sa réflexion et passe de « le moins cher » à «highest_quality», améliorant ainsi sa prise de décision lors des prochaines itérations.

Voici un exemple :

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

#### Capacités métacognitives des agents

L’élément clé est la capacité de l’agent à :
- Évaluer ses choix précédents et son processus de prise de décision.
- Ajuster sa stratégie à partir de cette réflexion, autrement dit, mettre la métacognition en pratique.

Il s’agit d’une forme simple de métacognition, dans laquelle le système peut ajuster son processus de raisonnement en fonction de commentaires internes.

### Conclusion

La métacognition est un outil puissant qui peut considérablement améliorer les capacités des agents d’IA. En intégrant des processus métacognitifs, vous pouvez concevoir des agents plus intelligents, adaptables et efficaces. Consultez les ressources supplémentaires pour explorer plus avant le monde fascinant de la métacognition dans les agents d’IA.

### Vous avez d’autres questions sur le modèle de conception de la métacognition ?

Rejoignez le serveur [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) pour rencontrer d’autres personnes en apprentissage, participer aux heures de permanence et obtenir des réponses à vos questions sur les agents d’IA.

## Leçon précédente

[Modèle de conception multi-agents](../08-multi-agent/README.md)

## Leçon suivante

[Agents d’IA en production](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->