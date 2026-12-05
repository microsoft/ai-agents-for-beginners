[![Explorer les frameworks d'agents IA](../../../translated_images/fr/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Cliquez sur l'image ci-dessus pour voir la vidéo de cette leçon)_

# Explorer les frameworks d'agents IA

Les frameworks d'agents IA sont des plateformes logicielles conçues pour simplifier la création, le déploiement et la gestion des agents IA. Ces frameworks fournissent aux développeurs des composants pré-construits, des abstractions et des outils qui facilitent le développement de systèmes IA complexes.

Ces frameworks aident les développeurs à se concentrer sur les aspects uniques de leurs applications en fournissant des approches standardisées aux défis courants du développement d'agents IA. Ils améliorent la scalabilité, l'accessibilité et l'efficacité dans la construction de systèmes IA.

## Introduction 

Cette leçon couvrira :

- Qu'est-ce que les frameworks d'agents IA et qu'est-ce qu'ils permettent aux développeurs de réaliser ?
- Comment les équipes peuvent-elles utiliser ces frameworks pour prototyper rapidement, itérer et améliorer les capacités de leur agent ?
- Quelles sont les différences entre les frameworks et outils créés par Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> et le <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>) ?
- Puis-je intégrer directement mes outils existants de l'écosystème Azure, ou ai-je besoin de solutions autonomes ?
- Qu'est-ce que Microsoft Foundry Agent Service et comment cela m'aide-t-il ?
- Quels types d'agents Microsoft correspondent à vos besoins, et comment le runtime Microsoft Copilot harness (aperçu) change-t-il l'exécution ?

## Objectifs d'apprentissage

Les objectifs de cette leçon sont de vous aider à comprendre :

- Le rôle des frameworks d'agents IA dans le développement IA.
- Comment exploiter les frameworks d'agents IA pour construire des agents intelligents.
- Les capacités clés rendues possibles par les frameworks d'agents IA.
- Les différences entre le Microsoft Agent Framework et Microsoft Foundry Agent Service.
- Comment choisir les types d'agents Microsoft en fonction de qui gère l'orchestration et le runtime, et distinguer un type d'agent du runtime Microsoft Copilot harness (aperçu).

## Qu'est-ce que les frameworks d'agents IA et qu'est-ce qu'ils permettent aux développeurs de faire ?

Les frameworks IA traditionnels peuvent vous aider à intégrer l'IA dans vos applications et améliorer ces applications de la manière suivante :

- **Personnalisation** : L'IA peut analyser le comportement et les préférences des utilisateurs pour fournir des recommandations, du contenu et des expériences personnalisés.
Exemple : Les services de streaming comme Netflix utilisent l'IA pour suggérer des films et des émissions basés sur l'historique de visionnage, améliorant ainsi l'engagement et la satisfaction des utilisateurs.
- **Automatisation et efficacité** : L'IA peut automatiser les tâches répétitives, rationaliser les flux de travail et améliorer l'efficacité opérationnelle.
Exemple : Les applications de service client utilisent des chatbots alimentés par l'IA pour gérer les questions courantes, réduisant les temps de réponse et libérant les agents humains pour des problèmes plus complexes.
- **Expérience utilisateur améliorée** : L'IA peut améliorer l'expérience utilisateur globale en fournissant des fonctionnalités intelligentes telles que la reconnaissance vocale, le traitement du langage naturel et la saisie prédictive.
Exemple : Les assistants virtuels comme Siri et Google Assistant utilisent l'IA pour comprendre et répondre aux commandes vocales, facilitant ainsi l'interaction des utilisateurs avec leurs appareils.

### Tout cela semble bien, mais pourquoi avons-nous besoin du framework d'agents IA ?

Les frameworks d'agents IA représentent quelque chose de plus que de simples frameworks IA. Ils sont conçus pour permettre la création d'agents intelligents capables d'interagir avec les utilisateurs, d'autres agents et l'environnement pour atteindre des objectifs spécifiques. Ces agents peuvent avoir un comportement autonome, prendre des décisions et s'adapter aux conditions changeantes. Regardons quelques capacités clés rendues possibles par les frameworks d'agents IA :

- **Collaboration et coordination des agents** : Permettre la création de plusieurs agents IA pouvant travailler ensemble, communiquer et coordonner pour résoudre des tâches complexes.
- **Automatisation et gestion des tâches** : Fournir des mécanismes pour automatiser des workflows multi-étapes, la délégation de tâches et la gestion dynamique des tâches entre agents.
- **Compréhension contextuelle et adaptation** : Équiper les agents de la capacité à comprendre le contexte, s'adapter à des environnements changeants et prendre des décisions basées sur des informations en temps réel.

En résumé, les agents vous permettent d'en faire plus, d'amener l'automatisation à un niveau supérieur, de créer des systèmes plus intelligents capables de s'adapter et d'apprendre de leur environnement.

## Comment prototyper rapidement, itérer et améliorer les capacités de l'agent ?

Ce domaine évolue rapidement, mais il existe des éléments communs à la plupart des frameworks d'agents IA qui peuvent vous aider à prototyper et itérer rapidement, notamment les composants modulaires, les outils collaboratifs et l'apprentissage en temps réel. Explorons ces points :

- **Utilisez des composants modulaires** : Les SDK IA offrent des composants pré-construits tels que des connecteurs IA et Mémoire, l'appel de fonctions via langage naturel ou plugins de code, des modèles de prompt, et plus encore.
- **Exploitez les outils collaboratifs** : Concevez des agents avec des rôles et des tâches spécifiques, leur permettant de tester et affiner des workflows collaboratifs.
- **Apprenez en temps réel** : Mettez en œuvre des boucles de rétroaction où les agents apprennent des interactions et ajustent dynamiquement leur comportement.

### Utilisez des composants modulaires

Des SDK comme le Microsoft Agent Framework offrent des composants pré-construits comme des connecteurs IA, définitions d'outils et gestion d'agents.

**Comment les équipes peuvent les utiliser** : Les équipes peuvent rapidement assembler ces composants pour créer un prototype fonctionnel sans repartir de zéro, permettant des expérimentations et itérations rapides.

**Comment cela fonctionne en pratique** : Vous pouvez utiliser un analyseur pré-construit pour extraire des informations des entrées utilisateur, un module mémoire pour stocker et récupérer des données, et un générateur de prompt pour interagir avec les utilisateurs, le tout sans construire ces composants de zéro.

**Exemple de code**. Regardons un exemple d'utilisation du Microsoft Agent Framework avec `FoundryChatClient` pour que le modèle réponde aux entrées utilisateur en appelant des outils :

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

Ce que vous voyez dans cet exemple, c'est comment exploiter un analyseur pré-construit pour extraire des informations clés des entrées utilisateur, telles que l'origine, la destination et la date d'une demande de réservation de vol. Cette approche modulaire vous permet de vous concentrer sur la logique de haut niveau.

### Exploitez les outils collaboratifs

Des frameworks comme le Microsoft Agent Framework facilitent la création de plusieurs agents pouvant travailler ensemble.

**Comment les équipes peuvent les utiliser** : Les équipes peuvent concevoir des agents avec des rôles et des tâches spécifiques, leur permettant de tester et affiner des workflows collaboratifs et améliorer l'efficacité globale du système.

**Comment cela fonctionne en pratique** : Vous pouvez créer une équipe d'agents où chaque agent a une fonction spécialisée, comme la récupération de données, l'analyse ou la prise de décision. Ces agents peuvent communiquer et partager des informations pour atteindre un but commun, comme répondre à une requête utilisateur ou accomplir une tâche.

**Exemple de code (Microsoft Agent Framework)** :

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

Ce que vous voyez dans le code précédent, c'est comment créer une tâche impliquant plusieurs agents travaillant ensemble pour analyser des données. Chaque agent effectue une fonction spécifique, et la tâche est exécutée en coordonnant les agents pour atteindre le résultat souhaité. En créant des agents dédiés avec des rôles spécialisés, vous pouvez améliorer l'efficacité et la performance des tâches.

### Apprenez en temps réel

Les frameworks avancés offrent des capacités de compréhension contextuelle et d'adaptation en temps réel.

**Comment les équipes peuvent les utiliser** : Les équipes peuvent mettre en place des boucles de rétroaction où les agents apprennent des interactions et ajustent dynamiquement leur comportement, conduisant à une amélioration continue des capacités.

**Comment cela fonctionne en pratique** : Les agents peuvent analyser les retours utilisateurs, les données environnementales et les résultats des tâches pour mettre à jour leur base de connaissances, ajuster leurs algorithmes de décision et améliorer leurs performances au fil du temps. Ce processus d'apprentissage itératif permet aux agents de s'adapter aux conditions changeantes et aux préférences utilisateurs, améliorant ainsi l'efficacité globale du système.

## Quelles sont les différences entre le Microsoft Agent Framework et Microsoft Foundry Agent Service ?

Il existe plusieurs façons de comparer ces approches, mais regardons quelques différences clés en termes de conception, capacités et cas d'usage ciblés :

## Microsoft Agent Framework (MAF)

Le Microsoft Agent Framework fournit un SDK simplifié pour construire des agents IA utilisant `FoundryChatClient`. Il permet aux développeurs de créer des agents qui exploitent les modèles Azure OpenAI avec appel d'outils intégré, gestion des conversations et sécurité niveau entreprise via l'identité Azure.

**Cas d'usage** : Construire des agents IA prêts pour la production avec usage d'outils, workflows multi-étapes et scénarios d'intégration entreprise.

Voici quelques concepts clés du Microsoft Agent Framework :

- **Agents**. Un agent est créé via `FoundryChatClient` et configuré avec un nom, des instructions et des outils. L'agent peut :
  - **Traiter les messages utilisateur** et générer des réponses en utilisant les modèles Azure OpenAI.
  - **Appeler automatiquement des outils** en fonction du contexte de la conversation.
  - **Maintenir l'état de la conversation** à travers plusieurs interactions.

  Voici un extrait de code montrant comment créer un agent :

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

- **Outils**. Le framework supporte la définition d'outils sous forme de fonctions Python que l'agent peut invoquer automatiquement. Les outils sont enregistrés lors de la création de l'agent :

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

- **Coordination multi-agent**. Vous pouvez créer plusieurs agents avec des spécialisations différentes et coordonner leur travail :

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

- **Intégration avec Azure Identity**. Le framework utilise `AzureCliCredential` (ou `DefaultAzureCredential`) pour une authentification sécurisée sans clé, éliminant la gestion directe des clés API.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (anciennement Azure AI Agent Service) est une plateforme managée pour construire, déployer et scaler des agents. Il supporte les agents de prompt, agents de prompt vocal et agents hébergés, avec modèles et outils supportés par Microsoft Foundry.

Foundry fournit gestion d'identité, scalabilité et observabilité. Votre choix de type d'agent détermine si Foundry gère l'orchestration ou si vous exécutez votre propre code agent.

Ce cours utilise Microsoft Agent Framework avec Foundry Agent Service V2. Déployez votre code framework comme agent hébergé lorsque vous voulez une hébergement géré par Foundry.

Le statut d'aperçu dépend des capacités. Le runtime Microsoft Copilot harness (aperçu) est une option, pas le statut de tout le service.

Les extraits SDK et concepts thread/run ci-dessous illustrent l'ancienne API Agent Service, pas la stack Responses API V2 du cours. Utilisez la [documentation actuelle sur les agents prompt](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents) pour ce modèle. L'ancien exemple crée un agent avec un outil défini par l'utilisateur :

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

### Concepts clés

Microsoft Foundry Agent Service a les concepts clés suivants :

- **Agent**. Microsoft Foundry Agent Service s'intègre à Microsoft Foundry. Dans Foundry, un agent IA agit comme un microservice "intelligent" pouvant répondre à des questions (RAG), effectuer des actions ou automatiser entièrement des workflows. Il combine la puissance des modèles IA génératifs avec des outils lui permettant d'accéder et d'interagir avec des sources de données réelles. Voici un exemple d'agent :

    ```python
    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="my-agent",
        instructions="You are helpful agent",
        tools=code_interpreter.definitions,
        tool_resources=code_interpreter.resources,
    )
    ```

    Dans cet exemple, un agent est créé avec le modèle `gpt-5-mini`, un nom `my-agent` et des instructions `You are helpful agent`. L'agent est équipé d'outils et ressources pour réaliser des tâches d'interprétation de code.

- **Thread et messages**. Le thread est un autre concept important. Il représente une conversation ou une interaction entre un agent et un utilisateur. Les threads peuvent servir à suivre la progression d'une conversation, stocker les informations contextuelles et gérer l'état de l'interaction. Voici un exemple de thread :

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

    Dans le code précédent, un thread est créé. Ensuite, un message est envoyé au thread. En appelant `create_and_process_run`, l'agent est invité à travailler sur le thread. Enfin, les messages sont récupérés et affichés pour voir la réponse de l'agent. Les messages indiquent la progression de la conversation entre l'utilisateur et l'agent. Il est aussi important de comprendre que les messages peuvent être de différents types tels que texte, image, ou fichier, ce qui signifie que le travail des agents a produit par exemple une image ou une réponse textuelle. En tant que développeur, vous pouvez alors utiliser ces informations pour traiter davantage la réponse ou la présenter à l'utilisateur.

- **S'intègre avec Microsoft Agent Framework**. Microsoft Foundry Agent Service fonctionne parfaitement avec Microsoft Agent Framework, ce qui signifie que vous pouvez construire des agents avec `FoundryChatClient` et les déployer via Agent Service pour des scénarios de production.

**Cas d'usage** : Microsoft Foundry Agent Service est conçu pour des applications entreprise nécessitant un déploiement d'agents IA sécurisé, scalable et flexible.

## Quelle est la différence entre ces approches ?
 
Il semble y avoir un chevauchement, mais il existe des différences clés en termes de conception, capacités et cas d'usage ciblés :
 
- **Microsoft Agent Framework (MAF)** : C'est un SDK prêt pour la production pour construire des agents IA. Il offre une API simplifiée pour créer des agents avec appel d'outils, gestion des conversations et intégration Azure Identity.
- **Microsoft Foundry Agent Service** : C'est une plateforme et un service de déploiement dans Microsoft Foundry pour agents. Il offre une connectivité intégrée à des services comme Azure OpenAI, Azure AI Search, Bing Search et exécution de code.
 
Toujours indécis sur le choix ?

### Cas d'usage
 
Voyons si nous pouvons vous aider en parcourant quelques cas d'usage courants :
 
> Q : Je construis des applications d'agents IA en production et souhaite démarrer rapidement
>

>R : Le Microsoft Agent Framework est un excellent choix. Il fournit une API simple et pythonique via `FoundryChatClient` qui vous permet de définir des agents avec des outils et des instructions en quelques lignes de code seulement.

>Q : J'ai besoin d'un déploiement entreprise avec des intégrations Azure comme Search et l'exécution de code
>
> R : Microsoft Foundry Agent Service est le meilleur choix. C'est une plateforme service offrant des capacités intégrées pour plusieurs modèles, Azure AI Search, Bing Search et Azure Functions. Elle facilite la création de vos agents dans le portail Foundry et leur déploiement à l'échelle.
 
> Q : Je suis encore confus, donnez-moi une seule option
>
> R : Commencez par Microsoft Agent Framework pour construire vos agents, puis utilisez Microsoft Foundry Agent Service lorsque vous aurez besoin de les déployer et les scaler en production. Cette approche vous permet d'itérer rapidement sur la logique de votre agent tout en ayant une voie claire vers le déploiement entreprise.
 
Résumons les différences clés dans un tableau :

| Framework | Focus | Concepts clés | Cas d'usage |
| --- | --- | --- | --- |
| Microsoft Agent Framework | SDK d'agent rationalisé avec appel d'outils | Agents, Outils, Identité Azure | Création d'agents IA, utilisation d'outils, workflows multi-étapes |
| Microsoft Foundry Agent Service | Modèles flexibles, sécurité d'entreprise, génération de code, appel d'outils | Modularité, Collaboration, Orchestration des processus | Déploiement sécurisé, évolutif et flexible d'agents IA |

## Types d'agents Microsoft en un coup d'œil

Microsoft classe les agents par plateforme, donc le même mot peut décrire des choix différents. Commencez par une question : **qui contrôle l'orchestration et le runtime — Microsoft ou vous ?** L'orchestration signifie décider de l'étape suivante : appeler un modèle, utiliser un outil, ou déléguer le travail. Le runtime est l'environnement qui exécute ces étapes.

Séparez cette question des types d'agents basés sur le comportement vus dans la leçon 01. Un assistant de voyage basé sur un objectif peut utiliser plusieurs plateformes Microsoft différentes. Ici, vous choisissez comment le construire et le faire fonctionner, sans changer son objectif. Décidez d'abord de la part de l'exécution de l'agent que vous devez contrôler, puis comparez les options de plateforme.

### Microsoft 365 Copilot

Si vos utilisateurs travaillent dans Microsoft 365 Copilot, choisissez entre étendre le moteur propre à Copilot et connecter un agent avec son propre moteur. Les deux approches peuvent positionner un agent là où les personnes travaillent ; la différence importante est qui contrôle ses modèles et son orchestration.

| Type | Qu'est-ce que c'est | Qui l'exécute | Construire avec |
| --- | --- | --- | --- |
| Agent déclaratif | Ajoute vos instructions, connaissances et actions à l'orchestrateur et aux modèles de Copilot. Hérite de la sécurité, conformité et exigences d'IA responsable de Microsoft 365. | Microsoft exécute le moteur dans Microsoft 365. Pas d'hébergement d'agent supplémentaire. | Agent Builder ou Copilot Studio ; Work IQ Dev Tools est la recommandation actuelle pour les scénarios pro-code pris en charge. |
| Agent à moteur personnalisé | Vous permet de choisir les modèles, l'orchestration, les connaissances et compétences pour des scénarios complexes, autonomes ou agent-à-agent. | Le moteur choisi s'exécute en dehors de l'orchestration intégrée de Copilot. Les solutions personnalisées nécessitent un hébergement en dehors de Microsoft 365 ; Copilot Studio propose une option gérée. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Ne choisissez pas uniquement par l'application où l'agent apparaît. Une expérience Teams ou Outlook ne signifie pas automatiquement un agent déclaratif. Si vous avez besoin de vos propres modèles et orchestration derrière cette expérience, envisagez plutôt un agent à moteur personnalisé. Avec un moteur personnalisé, vous êtes aussi responsable d'assurer que votre solution respecte ses exigences de sécurité, conformité et d'IA responsable.

### Microsoft Foundry Agent Service

Dans Azure, Foundry Agent Service offre un choix similaire entre configuration et code. Choisissez un agent par prompt lorsque des instructions, un modèle et des outils décrivent ce dont vous avez besoin. Choisissez un agent hébergé lorsque votre application doit fournir le cadre et l'orchestration.

| Type | Qu'est-ce que c'est | Qui l'exécute | Choisissez-le quand |
| --- | --- | --- | --- |
| Agent par prompt | Une configuration versionnée de modèle, instructions et outils, invoquée via l'API Responses. | Foundry exécute l'orchestration et le runtime. | Vous voulez le chemin le plus rapide sans déployer de code d'orchestration. |
| Agent par prompt vocal | Un agent vocal en temps réel connecté via Voice Live. | Foundry gère l'orchestration vocale. | Vous avez besoin d'interactions vocales sans héberger l'orchestration vocale. |
| Agent hébergé | Votre code et cadre, comme Microsoft Agent Framework ou LangGraph, s'exécutant dans un conteneur. | Vous possédez la logique de l'agent ; Foundry fournit le point d'accès, l'identité, la mise à l'échelle et l'observabilité. | Vous avez besoin de votre propre cadre, état, middleware ou orchestration multi-agents. C'est la voie de déploiement du code Agent Framework du cours. |

Appeler Foundry ne nécessite pas un agent enregistré. Appelez directement l'API Responses si votre application fournit le modèle, les instructions et les outils à chaque requête. Gardez cette option distincte d’un agent par prompt enregistré : la définition de l’agent vit dans votre application plutôt que dans une ressource agent Foundry versionnée.

> [!NOTE]
> Les workflows déclaratifs Foundry (aperçu) ont été retirés le 1er décembre 2026. Utilisez plutôt l'orchestration basée sur le code avec Microsoft Agent Framework. Ce retrait n'affecte pas l'orchestration basée sur le code des agents hébergés. Voir les [conseils de migration de workflow](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — un runtime, pas un nouveau type d'agent

Un harness est le moteur autour du modèle qui exécute la boucle de l'agent. Le **Microsoft Copilot harness (aperçu)** décide de l'étape suivante au runtime, appelle des outils, applique des compétences, travaille avec les fichiers dans un environnement sandbox, et délègue des tâches à des sous-agents. Microsoft gère cette boucle et ce sandbox ; vous fournissez les connaissances, compétences et outils.

**Dans Foundry (aperçu public)**, annoncé le 28 octobre 2026, le harness est un runtime optionnel pour les agents par prompt. Votre ressource reste un agent par prompt, et vous l'invoquez toujours via l'API Responses. Sélectionner ce runtime ne transforme pas votre agent en agent hébergé.

Il ajoute des outils intégrés de système de fichiers, shell, récupération web, et sous-agents, aux côtés des outils MCP supportés et des compétences réutilisables empaquetées en dossiers avec `SKILL.md`. Chaque conversation dispose d'un espace de travail sandbox distinct. Reliez cette idée à [l’ingénierie du contexte dans la leçon 12](../12-context-engineering/README.md) : les compétences fournissent à l'agent des procédures réutilisables et un contexte de soutien pour son travail.

**Dans Copilot Studio (aperçu)**, le harness est une alternative au harness standard. Décrivez l'agent en langage naturel plutôt que d'écrire des sujets de conversation explicites. Les compétences remplacent les outils par prompt, les hooks remplacent les sujets, et l’interpréteur de code est intégré. La mémoire (aperçu) ajoute le contexte des interactions précédentes ; consultez la [leçon 13](../13-agent-memory/README.md) pour les concepts sous-jacents de la mémoire. Construire, tester, évaluer et utiliser ces agents peut consommer des crédits Copilot via une facturation à l’usage.

Vérifiez les limites de l’aperçu avant de le choisir. Dans Foundry, sélectionnez le harness uniquement à la création de l'agent ; vous ne pouvez pas changer un agent existant, et le modèle « apportez votre propre modèle » n'est pas supporté. Dans Copilot Studio, vous choisissez aussi à la création, mais la documentation actuelle supporte la création d’un agent alimenté par harness à partir d’un agent au harness standard ; le retour n’est pas supporté. Ne supposez pas que les deux plateformes ont des options de migration identiques. Microsoft ne recommande pas l’aperçu du harness Foundry pour les charges de production.

### Lequel devrais-je choisir ?

> Q : Mon agent vit dans Teams ou Outlook, et je veux que Microsoft gère tout.
>
> R : Choisissez un agent déclaratif utilisant le moteur de Microsoft 365 Copilot.

> Q : Je veux l’agent gouverné le plus rapide dans Azure.
>
> R : Commencez par un agent par prompt Foundry.

> Q : Mon agent par prompt nécessite un travail multi-étapes avec fichiers, outils et compétences, l’aperçu est acceptable.
>
> R : Envisagez un agent par prompt avec le Microsoft Copilot harness (aperçu).

> Q : J’ai besoin de mon propre cadre, état, middleware, ou orchestration multi-agent.
>
> R : Choisissez un agent hébergé Foundry.

> Q : J’ai besoin de mes propres modèles et orchestration, mais les utilisateurs rencontrent l’agent dans Microsoft 365 Copilot.
>
> R : Choisissez un agent à moteur personnalisé.

Règle générale : **Vous voulez que Microsoft gère le cerveau ? Agent déclaratif ou par prompt. Besoin de gérer le cerveau vous-même ? Moteur personnalisé ou agent hébergé.** Ici, « cerveau » signifie orchestration, pas seulement sélection de modèle.

### Vérification des connaissances

**1. Le Microsoft Copilot harness est-il un nouveau type d'agent ?**

<details>
<summary>Réponse</summary>

Non. C’est un choix de runtime ; un agent par prompt Foundry reste un agent par prompt.
</details>

**2. Quel type d’agent Foundry déploie le code Microsoft Agent Framework ?**

<details>
<summary>Réponse</summary>

Un agent hébergé.
</details>

**3. Quel type d’agent Microsoft 365 utilise l’orchestrateur propre à Copilot ?**

<details>
<summary>Réponse</summary>

Un agent déclaratif.
</details>

## Puis-je intégrer directement mes outils existants de l’écosystème Azure, ou ai-je besoin de solutions indépendantes ?

La réponse est oui, vous pouvez intégrer directement vos outils existants de l’écosystème Azure surtout avec Microsoft Foundry Agent Service, car il a été conçu pour fonctionner harmonieusement avec d’autres services Azure. Vous pourriez par exemple intégrer Bing, Azure AI Search, et Azure Functions. Il y a aussi une intégration approfondie avec Microsoft Foundry.

Microsoft Agent Framework s’intègre également avec les services Azure via `FoundryChatClient` et l'identité Azure, vous permettant d’appeler directement les services Azure depuis les outils de votre agent.

## Exemples de codes

- Python : [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python : [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET : [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Vous avez d'autres questions sur les frameworks d'agents IA ?

Rejoignez le [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) pour rencontrer d’autres apprenants, participer aux heures de bureau et obtenir des réponses à vos questions sur les agents IA.

## Références

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Présentation de Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Comparer les agents déclaratifs et à moteur personnalisé de Microsoft 365 Copilot</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Présentation de Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Agents par prompt dans Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Utiliser le Microsoft Copilot harness avec les agents par prompt (aperçu)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Annonce du Microsoft Copilot harness dans Foundry (28 octobre 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness dans Copilot Studio (aperçu)</a>

## Leçon précédente

[Introduction aux agents IA et cas d'utilisation des agents](../01-intro-to-ai-agents/README.md)

## Leçon suivante

[Comprendre les modèles de conception agentique](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->