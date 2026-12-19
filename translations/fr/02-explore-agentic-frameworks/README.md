[![Explorer les frameworks d’agents IA](../../../translated_images/fr/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Cliquez sur l’image ci-dessus pour voir la vidéo de cette leçon)_

# Explorer les frameworks d’agents IA

Les frameworks d’agents IA sont des plateformes logicielles conçues pour simplifier la création, le déploiement et la gestion d’agents IA. Ils fournissent aux développeurs des composants, des abstractions et des outils prédéfinis qui rationalisent le développement de systèmes d’IA complexes.

Ces frameworks aident les développeurs à se concentrer sur les aspects spécifiques de leurs applications en proposant des approches standardisées pour relever les défis courants du développement d’agents IA. Ils améliorent l’évolutivité, l’accessibilité et l’efficacité de la création de systèmes d’IA.

## Introduction 

Cette leçon abordera les sujets suivants :

- Que sont les frameworks d’agents IA et que permettent-ils aux développeurs d’accomplir ?
- Comment les équipes peuvent-elles les utiliser pour prototyper, itérer et améliorer rapidement les capacités de leurs agents ?
- Quelles sont les différences entre les frameworks et les outils créés par Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Service d’agent Microsoft Foundry</a> et le <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Puis-je intégrer directement mes outils existants de l’écosystème Azure, ou ai-je besoin de solutions autonomes ?
- Qu’est-ce que Microsoft Foundry Agent Service et en quoi m’aide-t-il ?
- Quels types d’agents Microsoft répondent à vos besoins, et comment le harnais Microsoft Copilot (en préversion) modifie-t-il l’environnement d’exécution ?

## Objectifs d’apprentissage

Cette leçon a pour objectifs de vous aider à comprendre :

- Le rôle des frameworks d’agents IA dans le développement de l’IA.
- Comment tirer parti des frameworks d’agents IA pour créer des agents intelligents.
- Les principales fonctionnalités offertes par les frameworks d’agents IA.
- Les différences entre Microsoft Agent Framework et Microsoft Foundry Agent Service.
- Comment choisir les types d’agents Microsoft selon le responsable de l’orchestration et de l’environnement d’exécution, et distinguer un type d’agent du harnais Microsoft Copilot (en préversion).

## Que sont les frameworks d’agents IA et que permettent-ils aux développeurs de faire ?

Les frameworks d’IA traditionnels peuvent vous aider à intégrer l’IA à vos applications et à les améliorer de la manière suivante :

- **Personnalisation**: L’IA peut analyser le comportement et les préférences des utilisateurs afin de proposer des recommandations, du contenu et des expériences personnalisés.
Exemple : les services de diffusion en continu comme Netflix utilisent l’IA pour suggérer des films et des séries en fonction de l’historique de visionnage, ce qui améliore l’engagement et la satisfaction des utilisateurs.
- **Automatisation et efficacité**: L’IA peut automatiser les tâches répétitives, rationaliser les flux de travail et améliorer l’efficacité opérationnelle.
Exemple : les applications de service client utilisent des chatbots basés sur l’IA pour traiter les demandes courantes, réduire les temps de réponse et libérer les agents humains afin qu’ils puissent se consacrer aux problèmes plus complexes.
- **Amélioration de l’expérience utilisateur**: L’IA peut améliorer l’expérience utilisateur globale en offrant des fonctionnalités intelligentes telles que la reconnaissance vocale, le traitement du langage naturel et la saisie prédictive.
Exemple : les assistants virtuels comme Siri et Google Assistant utilisent l’IA pour comprendre les commandes vocales et y répondre, facilitant ainsi l’interaction des utilisateurs avec leurs appareils.

### Tout cela semble formidable, n’est-ce pas ? Alors, pourquoi avons-nous besoin d’un framework d’agents IA ?

Les frameworks d’agents IA vont au-delà des simples frameworks d’IA. Ils sont conçus pour permettre la création d’agents intelligents capables d’interagir avec les utilisateurs, d’autres agents et leur environnement afin d’atteindre des objectifs spécifiques. Ces agents peuvent adopter un comportement autonome, prendre des décisions et s’adapter à l’évolution des conditions. Examinons quelques-unes des principales fonctionnalités offertes par les frameworks d’agents IA :

- **Collaboration et coordination des agents**: Permettent de créer plusieurs agents IA capables de travailler ensemble, de communiquer et de se coordonner pour résoudre des tâches complexes.
- **Automatisation et gestion des tâches**: Fournissent des mécanismes d’automatisation des flux de travail à plusieurs étapes, de délégation des tâches et de gestion dynamique des tâches entre les agents.
- **Compréhension contextuelle et adaptation**: Donnent aux agents la capacité de comprendre le contexte, de s’adapter à des environnements changeants et de prendre des décisions en fonction d’informations en temps réel.

En résumé, les agents vous permettent d’en faire davantage, de pousser l’automatisation plus loin et de créer des systèmes plus intelligents, capables de s’adapter à leur environnement et d’en tirer des enseignements.

## Comment prototyper, itérer et améliorer rapidement les capacités des agents ?

Le paysage évolue rapidement, mais la plupart des frameworks d’agents IA partagent certains éléments qui peuvent vous aider à prototyper et à itérer rapidement, notamment les composants modulaires, les outils collaboratifs et l’apprentissage en temps réel. Examinons-les :

- **Utiliser des composants modulaires**: Les SDK d’IA proposent des composants prédéfinis, tels que des connecteurs d’IA et de mémoire, l’appel de fonctions en langage naturel ou au moyen de plug-ins de code, des modèles d’invite, et bien plus encore.
- **Tirer parti des outils collaboratifs**: Concevez des agents avec des rôles et des tâches spécifiques afin de leur permettre de tester et d’affiner des flux de travail collaboratifs.
- **Apprendre en temps réel**: Mettez en place des boucles de rétroaction grâce auxquelles les agents apprennent de leurs interactions et adaptent leur comportement de manière dynamique.

### Utiliser des composants modulaires

Des SDK comme Microsoft Agent Framework proposent des composants prédéfinis, tels que des connecteurs d’IA, des définitions d’outils et des outils de gestion des agents.

**Comment les équipes peuvent les utiliser**: Les équipes peuvent assembler rapidement ces composants pour créer un prototype fonctionnel sans repartir de zéro, ce qui permet d’expérimenter et d’itérer rapidement.

**Fonctionnement pratique**: Vous pouvez utiliser un analyseur prédéfini pour extraire des informations des entrées utilisateur, un module de mémoire pour stocker et récupérer des données, ainsi qu’un générateur d’invites pour interagir avec les utilisateurs, sans avoir à créer ces composants de toutes pièces.

**Exemple de code**. Examinons un exemple d’utilisation de Microsoft Agent Framework avec `FoundryChatClient` pour que le modèle réponde aux entrées utilisateur en appelant des outils :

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

Cet exemple montre comment tirer parti d’un analyseur prédéfini pour extraire des informations clés des entrées utilisateur, comme l’origine, la destination et la date d’une demande de réservation de vol. Cette approche modulaire vous permet de vous concentrer sur la logique de haut niveau.

### Tirer parti des outils collaboratifs

Des frameworks comme Microsoft Agent Framework facilitent la création de plusieurs agents capables de travailler ensemble.

**Comment les équipes peuvent les utiliser**: Les équipes peuvent concevoir des agents avec des rôles et des tâches spécifiques afin de tester et d’affiner des flux de travail collaboratifs et d’améliorer l’efficacité globale du système.

**Fonctionnement pratique**: Vous pouvez créer une équipe d’agents où chacun possède une fonction spécialisée, comme la récupération de données, l’analyse ou la prise de décision. Ces agents peuvent communiquer et partager des informations pour atteindre un objectif commun, par exemple répondre à une requête utilisateur ou accomplir une tâche.

**Exemple de code (Microsoft Agent Framework)**:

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

Le code précédent montre comment créer une tâche impliquant plusieurs agents qui collaborent pour analyser des données. Chaque agent remplit une fonction spécifique et la tâche est exécutée en coordonnant les agents afin d’obtenir le résultat souhaité. En créant des agents dédiés dotés de rôles spécialisés, vous pouvez améliorer l’efficacité et les performances des tâches.

### Apprendre en temps réel

Les frameworks avancés offrent des fonctionnalités de compréhension et d’adaptation contextuelles en temps réel.

**Comment les équipes peuvent les utiliser**: Les équipes peuvent mettre en place des boucles de rétroaction grâce auxquelles les agents apprennent de leurs interactions et adaptent leur comportement de manière dynamique, ce qui permet d’améliorer et d’affiner continuellement leurs capacités.

**Fonctionnement pratique**: Les agents peuvent analyser les commentaires des utilisateurs, les données environnementales et les résultats des tâches afin de mettre à jour leur base de connaissances, d’ajuster leurs algorithmes de prise de décision et d’améliorer leurs performances au fil du temps. Ce processus d’apprentissage itératif permet aux agents de s’adapter à l’évolution des conditions et des préférences des utilisateurs, améliorant ainsi l’efficacité globale du système.

## Quelles sont les différences entre Microsoft Agent Framework et Microsoft Foundry Agent Service ?

Il existe de nombreuses façons de comparer ces approches, mais examinons quelques différences clés en matière de conception, de fonctionnalités et de cas d’usage visés :

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework fournit des SDK pour créer des agents et des flux de travail multi-agents. `FoundryChatClient` connecte votre application à un déploiement de modèle dans un projet Foundry ; il ne crée ni ne publie d’agent géré par Foundry. Le code et les outils s’exécutent dans le processus appelant, et l’identité Azure fournit un accès sans clé.

**Cas d’usage**: Créer des agents IA prêts pour la production, avec utilisation d’outils, flux de travail en plusieurs étapes et intégration à l’entreprise.

Voici quelques concepts fondamentaux importants de Microsoft Agent Framework :

- **Agents**. `FoundryChatClient` est le client de modèle. L’appel de `provider.as_agent()` crée un agent Agent Framework dans votre application, configuré avec un nom, des instructions et des outils. L’agent peut :
  - **Traiter les messages des utilisateurs** et générer des réponses à l’aide d’un déploiement de modèle dans votre projet Foundry.
  - **Appeler des outils** automatiquement en fonction du contexte de la conversation.
  - **Poursuivre une conversation** lorsque votre application réutilise le même fil de conversation.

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

    thread = agent.get_new_thread()
    response = await agent.run("Hello, World!", thread=thread)
    print(response.text)

    follow_up = await agent.run("Can you expand on that?", thread=thread)
    print(follow_up.text)
    ```

- **Outils**. Le framework permet de définir des outils sous forme de fonctions Python que l’agent peut appeler automatiquement. Les outils sont inscrits lors de la création de l’agent :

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

- **Coordination multi-agents**. Vous pouvez créer plusieurs agents aux spécialisations différentes et coordonner leur travail :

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

- **Intégration à Azure Identity**. Le framework utilise `AzureCliCredential` (ou `DefaultAzureCredential`) pour une authentification sécurisée sans clé, ce qui évite d’avoir à gérer directement les clés API.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (anciennement Azure AI Agent Service) est une plateforme gérée permettant de créer, déployer et mettre à l’échelle des agents. Elle prend en charge les agents d’invite, les agents d’invite vocaux et les agents hébergés, avec les modèles et outils pris en charge par Microsoft Foundry.

Foundry fournit des fonctionnalités d’identité, de mise à l’échelle et d’observabilité. Le type d’agent que vous choisissez détermine si Foundry gère l’orchestration ou si votre propre code d’agent s’exécute.

Le notebook Python principal exécute l’agent dans votre noyau et envoie des requêtes à l’API Responses du projet. Pour exécuter plutôt l’agent dans Foundry, créez un agent d’invite géré ou déployez votre code de framework en tant qu’agent hébergé.

### Créer un agent d’invite géré

Contrairement à `provider.as_agent()`, `project.agents.create_version()` enregistre une définition versionnée dans votre projet. Cet exemple utilise la configuration de [Configuration du cours](../00-course-setup/README.md). Il pose deux questions à un assistant de menu dans la même conversation, puis supprime la conversation et la version créée.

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

### Créer un agent d’invite avec le harnais Microsoft Copilot (en préversion)

Le harnais est un environnement d’exécution facultatif pour un **nouvel agent d’invite**, et non un autre type d’agent. Exécutez l’ [exemple de création et d’appel du harnais](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) à partir de la racine du dépôt après avoir terminé la [Configuration du cours](../00-course-setup/README.md). Il utilise le point de terminaison du projet et le déploiement de modèle dans `.env`, crée un agent d’invite portant un nom unique, l’appelle par l’intermédiaire d’un client Responses associé à l’agent, puis supprime la conversation et l’agent.

L’exemple demande au harnais de créer et de lire un itinéraire fictif dans son espace de travail isolé. Les outils intégrés de l’espace de travail sont activés par défaut, mais la disponibilité des modèles et des outils dépend de la région du projet et de la stratégie du service. Le projet doit disposer du rôle **Utilisateur Foundry**, et le modèle doit prendre en charge le raisonnement et l’appel d’outils dans une région compatible avec le harnais. Les fonctionnalités en préversion peuvent changer, et Microsoft ne recommande pas l’utilisation en production de la préversion du harnais Foundry. Le harnais exige une conversation explicite et le point de terminaison associé à l’agent ; ne le remplacez pas par le point de terminaison Responses au niveau du projet ni par `previous_response_id`.

### Déployer un agent hébergé

Un agent hébergé exécute votre code de framework dans Foundry. Contrairement à l’exemple d’agent d’invite ci-dessus, cette méthode empaquette et déploie le code de l’application et nécessite le rôle **Gestionnaire de projet Foundry** dans un projet compatible, un/modèle, ainsi que des prérequis pour les agents hébergés, tels qu’Application Insights. Suivez le [guide de démarrage rapide des agents hébergés](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) et son [exemple Responses de Microsoft Agent Framework](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) pour suivre un flux de travail complet et à jour de création, de déploiement, d’appel et de nettoyage.

Le [hôte Responses LangGraph de la leçon 14](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) montre comment le code d’un framework peut servir localement le protocole Responses ; il ne constitue pas, à lui seul, un déploiement Foundry. Consultez [la leçon 16](../16-deploying-scalable-agents/README.md) pour découvrir les modèles de déploiement en production.

### Concepts fondamentaux

- **Version d’agent**: le modèle, les instructions et les outils stockés dans Foundry. En faisant référence à l’agent par son nom, le service utilise cette définition à chaque tour.
- **Conversation**: l’historique côté service partagé par les deux appels. La réutilisation de son ID permet à l’assistant de menu de comprendre à quoi « cela » fait référence.
- **Réponse**: le résultat d’un tour, qui peut comprendre du texte et des appels d’outils. Lisez `output_text` pour obtenir une réponse textuelle.

Consultez le [guide de démarrage rapide des agents d’invite Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) pour découvrir le cycle de vie du service et des exemples dans d’autres langages.

**Cas d’usage**: Microsoft Foundry Agent Service est conçu pour les applications d’entreprise qui nécessitent un déploiement d’agents IA sécurisé, évolutif et flexible.

## Quelle est la différence entre ces approches ?
 
Il semble effectivement y avoir des chevauchements, mais certaines différences clés concernent leur conception, leurs fonctionnalités et leurs cas d’usage visés :
 
- **Microsoft Agent Framework (MAF)**: est un SDK prêt pour la production permettant de créer des agents IA. Il fournit une API rationalisée pour créer des agents avec appel d’outils, gestion des conversations et intégration à Azure Identity.
- **Microsoft Foundry Agent Service**: est une plateforme et un service de déploiement d’agents dans Microsoft Foundry. Il offre une connectivité intégrée à des services comme Azure OpenAI, Azure AI Search, Bing Search et l’exécution de code.
 
Vous ne savez toujours pas lequel choisir ?

### Cas d’usage
 
Voyons si nous pouvons vous aider en passant en revue quelques cas d’usage courants :
 
> Q : Je crée des applications d’agents IA de production et je souhaite démarrer rapidement
>

>R : Microsoft Agent Framework est un excellent choix. Il fournit une API simple, idiomatique en Python, via `FoundryChatClient` qui vous permet de définir des agents avec des outils et des instructions en quelques lignes de code seulement.

>Q : J’ai besoin d’un déploiement de niveau entreprise avec des intégrations Azure comme Search et l’exécution de code
>
> R : Microsoft Foundry Agent Service est le meilleur choix. C'est un service de plateforme qui fournit des fonctionnalités intégrées pour plusieurs modèles, Azure AI Search, Bing Search et Azure Functions. Il facilite la création de vos agents dans le portail Foundry et leur déploiement à grande échelle.
 
> Q : Je suis encore perdu, donnez-moi simplement une option
>
> R : Commencez par Microsoft Agent Framework pour créer vos agents, puis utilisez Microsoft Foundry Agent Service lorsque vous devez les déployer et les faire évoluer en production. Cette approche vous permet d'itérer rapidement sur la logique de vos agents tout en vous offrant une voie claire vers un déploiement en entreprise.
 
Récapitulons les principales différences dans un tableau :

| Framework | Objectif | Concepts fondamentaux | Cas d'utilisation |
| --- | --- | --- | --- |
| Microsoft Agent Framework | SDK d'agent simplifié avec appels d'outils | Agents, outils, Azure Identity | Création d'agents IA, utilisation d'outils, flux de travail en plusieurs étapes |
| Microsoft Foundry Agent Service | Modèles flexibles, sécurité d'entreprise, génération de code, appels d'outils | Modularité, collaboration, orchestration des processus | Déploiement sécurisé, évolutif et flexible d'agents IA |

## Aperçu des types d'agents Microsoft

Microsoft classe les agents par plateforme ; le même terme peut donc désigner différentes options. Commencez par vous poser une question : **qui gère l'orchestration et l'environnement d'exécution — Microsoft ou vous?** L'orchestration consiste à décider de la suite : appeler un modèle, utiliser un outil ou déléguer une tâche. L'environnement d'exécution est le contexte qui réalise ces étapes.

Ne confondez pas cette question avec les types d'agents définis par leur comportement dans la leçon 01. Un assistant de voyage axé sur un objectif pourrait utiliser plusieurs plateformes Microsoft différentes. Ici, vous choisissez comment le créer et le faire fonctionner, et non comment modifier son objectif. Décidez d'abord dans quelle mesure vous devez gérer l'exécution de l'agent, puis comparez les options de plateforme.

### Microsoft 365 Copilot

Si vos utilisateurs travaillent dans Microsoft 365 Copilot, choisissez entre étendre le moteur propre à Copilot et connecter un agent disposant de son propre moteur. Les deux approches peuvent intégrer un agent à l'environnement de travail ; la différence importante concerne le contrôle des modèles et de l'orchestration.

| Type | Description | Qui l'exécute | Outils de création |
| --- | --- | --- | --- |
| Agent déclaratif | Ajoute vos instructions, vos connaissances et vos actions à l'orchestrateur et aux modèles de Copilot. Hérite des exigences de Microsoft 365 en matière de sécurité, de conformité et d'IA responsable. | Microsoft exécute le moteur dans Microsoft 365. Aucun hébergement supplémentaire de l'agent n'est nécessaire. | Agent Builder ou Copilot Studio ; Work IQ Dev Tools est actuellement recommandé pour les scénarios de développement professionnel pris en charge. |
| Agent à moteur personnalisé | Vous permet de choisir les modèles, l'orchestration, les connaissances et les compétences pour des scénarios complexes, autonomes ou d'agent à agent. | Le moteur choisi s'exécute en dehors de l'orchestration intégrée à Copilot. Les solutions personnalisées doivent être hébergées en dehors de Microsoft 365 ; Copilot Studio offre une option gérée. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Ne choisissez pas uniquement en fonction de l'application dans laquelle apparaît l'agent. Une expérience Teams ou Outlook ne signifie pas automatiquement qu'il s'agit d'un agent déclaratif. Si vous avez besoin de vos propres modèles et de votre propre orchestration pour cette expérience, envisagez plutôt un agent à moteur personnalisé. Avec un moteur personnalisé, il vous incombe également de veiller à ce que votre solution respecte les exigences de sécurité, de conformité et d'IA responsable.

### Microsoft Foundry Agent Service

Dans Azure, Foundry Agent Service propose un choix similaire entre configuration et code. Choisissez un agent basé sur un prompt lorsque des instructions, un modèle et des outils décrivent ce dont vous avez besoin. Choisissez un agent hébergé lorsque votre application doit fournir le framework et l'orchestration.

| Type | Description | Qui l'exécute | À choisir lorsque |
| --- | --- | --- | --- |
| Agent basé sur un prompt | Configuration versionnée d'un modèle, d'instructions et d'outils, appelée via l'API Responses. | Foundry gère l'orchestration et l'environnement d'exécution. | Vous voulez la voie la plus rapide sans déployer de code d'orchestration. |
| Agent basé sur un prompt avec le harnais Microsoft Copilot (préversion) | Même type d'agent basé sur un prompt, avec un environnement d'exécution de harnais géré en option. | Foundry exécute le harnais et son espace de travail isolé. | Vous avez besoin d'un travail pris en charge en plusieurs étapes faisant appel à des fichiers, des outils ou des compétences, et acceptez les limites de la préversion. |
| Agent vocal basé sur un prompt | Agent vocal en temps réel connecté via Voice Live. | Foundry gère l'orchestration vocale. | Vous avez besoin d'interactions vocales sans héberger l'orchestration vocale. |
| Agent hébergé | Votre code et votre framework, tels que Microsoft Agent Framework ou LangGraph, exécutés dans un conteneur. | Vous êtes responsable de la logique de l'agent ; Foundry fournit le point de terminaison, l'identité, la mise à l'échelle et l'observabilité. | Vous avez besoin de votre propre framework, état, intergiciel ou orchestration multi-agent. C'est la voie de déploiement utilisée par le code Agent Framework du cours. |

L'appel à Foundry ne nécessite pas d'agent enregistré. Appelez directement l'API Responses si votre application fournit le modèle, les instructions et les outils à chaque requête. Distinguez cette option d'un agent basé sur un prompt enregistré : la définition de l'agent se trouve dans votre application plutôt que dans une ressource d'agent Foundry versionnée.

> [!NOTE]
> Flux de travail déclaratifs Foundry (préversion) retirés le 1er décembre 2026. Utilisez plutôt l'orchestration basée sur le code avec Microsoft Agent Framework. Ce retrait n'affecte pas l'orchestration basée sur le code dans les agents hébergés. Consultez les [instructions de migration des flux de travail](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Harnais Microsoft Copilot — un environnement d'exécution, pas un nouveau type d'agent

Un harnais est le moteur qui entoure le modèle et exécute la boucle de l'agent. Le **harnais Microsoft Copilot (préversion)** détermine l'étape suivante à l'exécution, appelle des outils, applique des compétences, travaille avec des fichiers dans un environnement isolé et délègue des tâches à des sous-agents. Microsoft gère cette boucle et cet environnement isolé ; vous fournissez les connaissances, les compétences et les outils.

**Dans Foundry (préversion publique)**, annoncé le 28 octobre 2026, le harnais est un environnement d'exécution facultatif pour les agents basés sur un prompt. Votre ressource reste un agent basé sur un prompt et vous continuez à l'appeler via l'API Responses. La sélection de cet environnement d'exécution ne transforme pas votre agent en agent hébergé.

Il ajoute des outils intégrés de système de fichiers, d'interpréteur de commandes, de récupération Web et de sous-agent, ainsi que des outils MCP pris en charge et des compétences réutilisables regroupées dans des dossiers avec `SKILL.md`. Chaque conversation dispose d'un espace de travail distinct en environnement isolé. Faites le lien avec [l'ingénierie du contexte dans la leçon 12](../12-context-engineering/README.md): les compétences fournissent à l'agent des procédures réutilisables et du contexte utile pour son travail.

**Dans Copilot Studio (préversion)**, le harnais constitue une alternative au harnais standard. Décrivez l'agent en langage naturel plutôt que de créer explicitement des sujets de conversation. Les compétences remplacent les outils de prompt, les hooks remplacent les sujets et l'interpréteur de code est intégré. La mémoire (préversion) ajoute du contexte provenant des interactions précédentes ; consultez [la leçon 13](../13-agent-memory/README.md) pour découvrir les concepts sous-jacents de la mémoire. La création, le test, l'évaluation et l'utilisation de ces agents peuvent consommer des crédits Copilot dans le cadre d'une facturation à l'utilisation.

Vérifiez les limites de la préversion avant de faire votre choix. Dans Foundry, sélectionnez le harnais uniquement lors de la création de l'agent ; vous ne pouvez pas modifier un agent existant et l'utilisation de votre propre modèle n'est pas prise en charge. Dans Copilot Studio, vous le choisissez également lors de la création, mais la documentation actuelle permet de créer un agent utilisant le harnais à partir d'un agent doté du harnais standard ; le retour en arrière n'est pas pris en charge. Ne supposez pas que les options de migration sont identiques sur les deux plateformes. Microsoft ne recommande pas d'utiliser la préversion du harnais Foundry pour les charges de travail de production.

### Lequel dois-je choisir ?

> Q : Mon agent est intégré à Teams ou Outlook, et je veux que Microsoft gère tout.
>
> R : Choisissez un agent déclaratif utilisant le moteur de Microsoft 365 Copilot.

> Q : Je veux l'agent gouverné le plus rapide à déployer dans Azure.
>
> R : Commencez par un agent Foundry basé sur un prompt.

> Q : Mon agent basé sur un prompt a besoin d'effectuer des tâches en plusieurs étapes avec des fichiers, des outils et des compétences, et la préversion me convient.
>
> R : Envisagez un agent basé sur un prompt avec le harnais Microsoft Copilot (préversion).

> Q : J'ai besoin de mon propre framework, état, intergiciel ou orchestration multi-agent.
>
> R : Choisissez un agent Foundry hébergé.

> Q : J'ai besoin de mes propres modèles et de ma propre orchestration, mais les utilisateurs interagissent avec l'agent dans Microsoft 365 Copilot.
>
> R : Choisissez un agent à moteur personnalisé.

En règle générale : **Vous voulez que Microsoft gère le cerveau ? Choisissez un agent déclaratif ou basé sur un prompt. Vous devez gérer le cerveau ? Choisissez un agent à moteur personnalisé ou hébergé.** Ici, le « cerveau » désigne l'orchestration, et pas seulement le choix du modèle.

### Vérification des connaissances

**1. Le harnais Microsoft Copilot est-il un nouveau type d'agent?**

<details>
<summary>Réponse</summary>

Non. C'est un choix d'environnement d'exécution ; un agent Foundry basé sur un prompt reste un agent basé sur un prompt.
</details>

**2. Quel type d'agent Foundry permet de déployer du code Microsoft Agent Framework?**

<details>
<summary>Réponse</summary>

Un agent hébergé.
</details>

**3. Quel type d'agent Microsoft 365 utilise l'orchestrateur propre à Copilot?**

<details>
<summary>Réponse</summary>

Un agent déclaratif.
</details>

## Puis-je intégrer directement mes outils existants de l'écosystème Azure, ou ai-je besoin de solutions autonomes ?

La réponse est oui : vous pouvez intégrer directement vos outils existants de l'écosystème Azure, en particulier avec Microsoft Foundry Agent Service, qui a été conçu pour fonctionner parfaitement avec les autres services Azure. Vous pouvez, par exemple, intégrer Bing, Azure AI Search et Azure Functions. L'intégration avec Microsoft Foundry est également poussée.

Microsoft Agent Framework s'intègre également aux services Azure via `FoundryChatClient` et Azure Identity, ce qui vous permet d'appeler directement les services Azure depuis les outils de votre agent.

## Exemples de code

Pour le notebook Foundry, effectuez les [vérifications de configuration et de connexion au cours](../00-course-setup/README.md#verify-your-setup). Le notebook Azure OpenAI distinct appelle directement un modèle ; une exécution réussie de celui-ci ne vérifie pas l'accès à votre projet Foundry.

- Exercice dans le portail : [Créer un agent dans Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python : [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python : [Créer et appeler un agent Foundry basé sur un prompt avec le harnais Copilot (préversion)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python : [Déployer un agent Agent Framework hébergé](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python : [Agent Framework (API Responses Azure OpenAI)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET : [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## D'autres questions sur les frameworks d'agents IA ?

Rejoignez le [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) pour rencontrer d'autres apprenants, participer aux permanences et obtenir des réponses à vos questions sur les agents IA.

## Références

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Présentation de Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Comparer les agents déclaratifs et à moteur personnalisé de Microsoft 365 Copilot</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Présentation de Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Agents basés sur un prompt dans Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Déployer un agent hébergé</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Exemple d'agent hébergé Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Utiliser le harnais Microsoft Copilot avec des agents basés sur un prompt (préversion)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Annonce du harnais Microsoft Copilot dans Foundry (28 octobre 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Harnais Microsoft Copilot dans Copilot Studio (préversion)</a>

## Leçon précédente

[Introduction aux agents IA et à leurs cas d'utilisation](../01-intro-to-ai-agents/README.md)

## Leçon suivante

[Comprendre les modèles de conception agentique](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->