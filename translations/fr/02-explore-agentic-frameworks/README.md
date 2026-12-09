[![Exploration des frameworks d’agents IA](../../../translated_images/fr/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Cliquez sur l’image ci-dessus pour regarder la vidéo de cette leçon)_

# Explorer les frameworks d’agents IA

Les frameworks d’agents IA sont des plateformes logicielles conçues pour simplifier la création, le déploiement et la gestion d’agents IA. Ces frameworks fournissent aux développeurs des composants, des abstractions et des outils prédéfinis qui facilitent le développement de systèmes IA complexes.

Ces frameworks aident les développeurs à se concentrer sur les aspects uniques de leurs applications en fournissant des approches standardisées pour relever les défis courants du développement d’agents IA. Ils améliorent l’évolutivité, l’accessibilité et l’efficacité de la création de systèmes IA.

## Introduction 

Cette leçon abordera les points suivants :

- Que sont les frameworks d’agents IA et que permettent-ils aux développeurs de réaliser ?
- Comment les équipes peuvent-elles les utiliser pour prototyper, itérer et améliorer rapidement les capacités de leurs agents ?
- Quelles sont les différences entre les frameworks et les outils créés par Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> et le <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>) ?
- Puis-je intégrer directement mes outils Azure existants, ou ai-je besoin de solutions autonomes ?
- Qu’est-ce que Microsoft Foundry Agent Service et en quoi m’aide-t-il ?
- Quels types d’agents Microsoft répondent à vos besoins, et comment le harnais Microsoft Copilot (préversion) modifie-t-il l’environnement d’exécution ?

## Objectifs d’apprentissage

Cette leçon a pour objectifs de vous aider à comprendre :

- Le rôle des frameworks d’agents IA dans le développement de l’IA.
- Comment tirer parti des frameworks d’agents IA pour créer des agents intelligents.
- Les principales fonctionnalités rendues possibles par les frameworks d’agents IA.
- Les différences entre Microsoft Agent Framework et Microsoft Foundry Agent Service.
- Comment choisir les types d’agents Microsoft en fonction de la personne responsable de l’orchestration et de l’environnement d’exécution, et distinguer un type d’agent du harnais Microsoft Copilot (préversion).

## Que sont les frameworks d’agents IA et que permettent-ils aux développeurs de faire ?

Les frameworks d’IA traditionnels peuvent vous aider à intégrer l’IA à vos applications et à les améliorer de la façon suivante :

- **Personnalisation** : l’IA peut analyser le comportement et les préférences des utilisateurs afin de proposer des recommandations, des contenus et des expériences personnalisés.
Exemple : les services de streaming comme Netflix utilisent l’IA pour suggérer des films et des séries en fonction de l’historique de visionnage, ce qui améliore l’engagement et la satisfaction des utilisateurs.
- **Automatisation et efficacité** : l’IA peut automatiser les tâches répétitives, rationaliser les flux de travail et améliorer l’efficacité opérationnelle.
Exemple : les applications de service client utilisent des chatbots optimisés par l’IA pour traiter les demandes courantes, réduire les temps de réponse et libérer les agents humains afin qu’ils puissent s’occuper de problèmes plus complexes.
- **Amélioration de l’expérience utilisateur** : l’IA peut améliorer l’expérience utilisateur globale en proposant des fonctionnalités intelligentes comme la reconnaissance vocale, le traitement du langage naturel et la saisie prédictive.
Exemple : les assistants virtuels comme Siri et Google Assistant utilisent l’IA pour comprendre les commandes vocales et y répondre, ce qui facilite l’interaction des utilisateurs avec leurs appareils.

### Tout cela semble formidable, n’est-ce pas ? Alors, pourquoi avons-nous besoin du framework d’agents IA ?

Les frameworks d’agents IA vont au-delà des simples frameworks d’IA. Ils sont conçus pour permettre la création d’agents intelligents capables d’interagir avec les utilisateurs, d’autres agents et leur environnement afin d’atteindre des objectifs précis. Ces agents peuvent adopter un comportement autonome, prendre des décisions et s’adapter à l’évolution des conditions. Examinons quelques fonctionnalités clés rendues possibles par les frameworks d’agents IA :

- **Collaboration et coordination entre agents** : permettent de créer plusieurs agents IA capables de travailler ensemble, de communiquer et de se coordonner pour résoudre des tâches complexes.
- **Automatisation et gestion des tâches** : fournissent des mécanismes permettant d’automatiser des flux de travail en plusieurs étapes, de déléguer des tâches et de gérer dynamiquement les tâches entre les agents.
- **Compréhension du contexte et adaptation** : dotent les agents de la capacité à comprendre le contexte, à s’adapter aux environnements changeants et à prendre des décisions en fonction d’informations en temps réel.

En résumé, les agents vous permettent d’en faire davantage, de faire passer l’automatisation au niveau supérieur et de créer des systèmes plus intelligents capables de s’adapter à leur environnement et d’en tirer des enseignements.

## Comment prototyper, itérer et améliorer rapidement les capacités de l’agent ?

Le domaine évolue rapidement, mais certains éléments sont communs à la plupart des frameworks d’agents IA et peuvent vous aider à prototyper et à itérer rapidement, notamment les composants modulaires, les outils collaboratifs et l’apprentissage en temps réel. Examinons-les :

- **Utiliser des composants modulaires** : les SDK d’IA proposent des composants prédéfinis, tels que des connecteurs d’IA et de mémoire, l’appel de fonctions en langage naturel ou via des plug-ins de code, des modèles d’invite, et bien plus encore.
- **Tirer parti des outils collaboratifs** : concevez des agents dotés de rôles et de tâches spécifiques, afin de leur permettre de tester et d’affiner des flux de travail collaboratifs.
- **Apprendre en temps réel** : mettez en œuvre des boucles de rétroaction permettant aux agents d’apprendre des interactions et d’adapter dynamiquement leur comportement.

### Utiliser des composants modulaires

Des SDK comme Microsoft Agent Framework proposent des composants prédéfinis, tels que des connecteurs d’IA, des définitions d’outils et la gestion des agents.

**Comment les équipes peuvent les utiliser** : les équipes peuvent rapidement assembler ces composants pour créer un prototype fonctionnel sans repartir de zéro, ce qui permet d’expérimenter et d’itérer rapidement.

**Comment cela fonctionne en pratique** : vous pouvez utiliser un analyseur prédéfini pour extraire des informations des entrées utilisateur, un module de mémoire pour stocker et récupérer des données, ainsi qu’un générateur d’invites pour interagir avec les utilisateurs, sans avoir à créer ces composants de zéro.

**Exemple de code**. Voyons un exemple montrant comment utiliser Microsoft Agent Framework avec `FoundryChatClient` pour que le modèle réponde aux entrées utilisateur en appelant des outils :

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

Cet exemple montre comment tirer parti d’un analyseur prédéfini pour extraire des informations clés des entrées utilisateur, telles que l’origine, la destination et la date d’une demande de réservation de vol. Cette approche modulaire vous permet de vous concentrer sur la logique de haut niveau.

### Tirer parti des outils collaboratifs

Des frameworks comme Microsoft Agent Framework facilitent la création de plusieurs agents capables de travailler ensemble.

**Comment les équipes peuvent les utiliser** : les équipes peuvent concevoir des agents dotés de rôles et de tâches spécifiques, afin de leur permettre de tester et d’affiner des flux de travail collaboratifs et d’améliorer l’efficacité globale du système.

**Comment cela fonctionne en pratique** : vous pouvez créer une équipe d’agents où chacun possède une fonction spécialisée, comme la récupération de données, l’analyse ou la prise de décision. Ces agents peuvent communiquer et partager des informations pour atteindre un objectif commun, comme répondre à une requête utilisateur ou accomplir une tâche.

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

Le code précédent montre comment créer une tâche impliquant plusieurs agents qui travaillent ensemble pour analyser des données. Chaque agent remplit une fonction précise, et la tâche est exécutée en coordonnant les agents afin d’obtenir le résultat souhaité. En créant des agents dédiés à des rôles spécialisés, vous pouvez améliorer l’efficacité et les performances des tâches.

### Apprendre en temps réel

Les frameworks avancés offrent des fonctionnalités de compréhension du contexte et d’adaptation en temps réel.

**Comment les équipes peuvent les utiliser** : les équipes peuvent mettre en œuvre des boucles de rétroaction permettant aux agents d’apprendre des interactions et d’adapter dynamiquement leur comportement, afin d’améliorer et d’affiner continuellement leurs capacités.

**Comment cela fonctionne en pratique** : les agents peuvent analyser les commentaires des utilisateurs, les données environnementales et les résultats des tâches pour mettre à jour leur base de connaissances, ajuster leurs algorithmes de prise de décision et améliorer leurs performances au fil du temps. Ce processus d’apprentissage itératif permet aux agents de s’adapter à l’évolution des conditions et des préférences des utilisateurs, améliorant ainsi l’efficacité globale du système.

## Quelles sont les différences entre Microsoft Agent Framework et Microsoft Foundry Agent Service ?

Il existe de nombreuses façons de comparer ces approches, mais examinons quelques différences clés en matière de conception, de fonctionnalités et de cas d’usage visés :

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework fournit des SDK pour créer des agents et des flux de travail multi-agents. `FoundryChatClient` connecte votre application à un déploiement de modèle dans un projet Foundry ; il ne crée ni ne publie d’agent géré par Foundry. Le code et les outils s’exécutent dans le processus appelant, et l’identité Azure fournit un accès sans clé.

**Cas d’usage** : créer des agents IA prêts pour la production, qui utilisent des outils, exécutent des flux de travail en plusieurs étapes et s’intègrent aux systèmes d’entreprise.

Voici quelques concepts fondamentaux importants de Microsoft Agent Framework :

- **Agents**. `FoundryChatClient` est le client du modèle. L’appel de `provider.as_agent()` crée dans votre application un agent Agent Framework configuré avec un nom, des instructions et des outils. L’agent peut :
  - **Traiter les messages des utilisateurs** et générer des réponses à l’aide d’un déploiement de modèle dans votre projet Foundry.
  - **Appeler des outils** automatiquement en fonction du contexte de la conversation.
  - **Poursuivre une conversation** lorsque votre application réutilise le même fil de discussion.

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

- **Outils**. Le framework permet de définir des outils sous forme de fonctions Python que l’agent peut appeler automatiquement. Les outils sont enregistrés lors de la création de l’agent :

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

- **Coordination multi-agents**. Vous pouvez créer plusieurs agents dotés de spécialisations différentes et coordonner leur travail :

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

- **Intégration de l’identité Azure**. Le framework utilise `AzureCliCredential` (ou `DefaultAzureCredential`) pour une authentification sécurisée sans clé, ce qui évite d’avoir à gérer directement des clés API.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (anciennement Azure AI Agent Service) est une plateforme gérée permettant de créer, déployer et mettre à l’échelle des agents. Elle prend en charge les agents d’invite, les agents d’invite vocaux et les agents hébergés, avec des modèles et des outils pris en charge par Microsoft Foundry.

Foundry fournit des fonctionnalités d’identité, de mise à l’échelle et d’observabilité. Le type d’agent que vous choisissez détermine si Foundry gère l’orchestration ou exécute votre propre code d’agent.

Le notebook Python principal exécute l’agent dans votre noyau et envoie les requêtes à l’API Responses du projet. Pour exécuter l’agent dans Foundry, créez un agent d’invite géré ou déployez votre code de framework en tant qu’agent hébergé.

### Créer un agent d’invite géré

Contrairement à `provider.as_agent()`, `project.agents.create_version()` enregistre une définition versionnée dans votre projet. Cet exemple utilise la configuration de [Configuration du cours](../00-course-setup/README.md). Il pose deux questions à un assistant de menu au cours de la même conversation, puis supprime la conversation et la version qu’il a créées.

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

### Créer un agent d’invite avec le harnais Microsoft Copilot (préversion)

Le harnais est un environnement d’exécution facultatif pour un **nouvel agent d’invite** ; il ne s’agit pas d’un autre type d’agent. Exécutez l’[exemple de création et d’invocation du harnais](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) depuis la racine du dépôt après avoir terminé la [Configuration du cours](../00-course-setup/README.md). Il utilise le point de terminaison du projet et le déploiement de modèle dans `.env`, crée un agent d’invite doté d’un nom unique, l’invoque via un client Responses associé à l’agent, puis supprime la conversation et l’agent.

L’exemple demande au harnais de créer et de lire un itinéraire fictif dans son espace de travail isolé. Les outils d’espace de travail intégrés sont activés par défaut, mais la disponibilité des modèles et des outils dépend de la région du projet et de la stratégie du service. Le projet nécessite le rôle **Foundry User**, et le modèle doit prendre en charge le raisonnement et l’appel d’outils dans une région compatible avec le harnais. Les fonctionnalités en préversion peuvent évoluer, et Microsoft ne recommande pas la préversion du harnais Foundry pour la production. Le harnais nécessite une conversation explicite et le point de terminaison associé à l’agent ; ne le remplacez pas par le point de terminaison Responses au niveau du projet ni par `previous_response_id`.

### Déployer un agent hébergé

Un agent hébergé exécute votre code de framework dans Foundry. Contrairement à l’exemple d’agent d’invite ci-dessus, cette méthode empaquette et déploie le code de l’application et nécessite le rôle **Foundry Project Manager**, un projet/modèle compatible et des prérequis pour les agents hébergés, tels qu’Application Insights. Suivez le [guide de démarrage rapide des agents hébergés](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) et son [exemple Responses de Microsoft Agent Framework](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) pour découvrir un processus complet et à jour de création, de déploiement, d’invocation et de nettoyage.

L’[hôte Responses LangGraph de la leçon 14](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) existant montre comment du code de framework peut servir localement le protocole Responses ; il ne constitue pas, à lui seul, un déploiement Foundry. Consultez la [leçon 16](../16-deploying-scalable-agents/README.md) pour découvrir des modèles de déploiement en production.

### Concepts fondamentaux

- **Version de l’agent** : le modèle, les instructions et les outils stockés dans Foundry. En faisant référence à l’agent par son nom, vous permettez au service d’utiliser cette définition à chaque tour.
- **Conversation** : l’historique côté service partagé par les deux appels. Réutiliser son ID permet à l’assistant de menu de comprendre à quoi « il » fait référence.
- **Réponse** : le résultat d’un tour, qui peut inclure du texte et des appels d’outils. Lisez `output_text` pour obtenir une réponse textuelle.

Consultez le [guide de démarrage rapide des agents d’invite Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) pour en savoir plus sur le cycle de vie du service et découvrir des exemples dans d’autres langages.

**Cas d’usage** : Microsoft Foundry Agent Service est conçu pour les applications d’entreprise qui nécessitent un déploiement d’agents IA sécurisé, évolutif et flexible.

## Quelle est la différence entre ces approches ?
 
Il semble effectivement y avoir un chevauchement, mais il existe des différences clés en matière de conception, de fonctionnalités et de cas d’usage visés :
 
- **Microsoft Agent Framework (MAF)** : un SDK prêt pour la production destiné à la création d’agents IA. Il fournit une API simplifiée pour créer des agents avec appel d’outils, gestion des conversations et intégration de l’identité Azure.
- **Microsoft Foundry Agent Service** : une plateforme et un service de déploiement pour les agents dans Microsoft Foundry. Il offre une connectivité intégrée à des services comme Azure OpenAI, Azure AI Search, Bing Search et l’exécution de code.
 
Vous ne savez toujours pas lequel choisir ?

### Cas d’usage
 
Voyons si nous pouvons vous aider en passant en revue quelques cas d’usage courants :
 
> Q : Je crée des applications d’agents IA de production et je souhaite démarrer rapidement
>

>A : Microsoft Agent Framework est un excellent choix. Il fournit une API simple et idiomatique en Python via `FoundryChatClient` qui vous permet de définir des agents avec des outils et des instructions en quelques lignes de code seulement.

>Q : J’ai besoin d’un déploiement de niveau entreprise avec des intégrations Azure comme Search et l’exécution de code
>
> R : Microsoft Foundry Agent Service est le meilleur choix. C'est un service de plateforme qui fournit des fonctionnalités intégrées pour plusieurs modèles, Azure AI Search, Bing Search et Azure Functions. Il facilite la création de vos agents dans le portail Foundry et leur déploiement à grande échelle.
 
> Q : Je suis toujours perdu, donnez-moi simplement une option
>
> R : Commencez par Microsoft Agent Framework pour créer vos agents, puis utilisez Microsoft Foundry Agent Service lorsque vous avez besoin de les déployer et de les faire évoluer en production. Cette approche vous permet d'itérer rapidement sur la logique de votre agent tout en disposant d'une voie claire vers un déploiement en entreprise.
 
Résumons les principales différences dans un tableau :

| Framework | Orientation | Concepts fondamentaux | Cas d’utilisation |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Kit SDK d’agent rationalisé avec appel d’outils | Agents, outils, Azure Identity | Création d’agents IA, utilisation d’outils, flux de travail en plusieurs étapes |
| Microsoft Foundry Agent Service | Modèles flexibles, sécurité d’entreprise, génération de code, appel d’outils | Modularité, collaboration, orchestration des processus | Déploiement sécurisé, évolutif et flexible d’agents IA |

## Les types d’agents Microsoft en un coup d’œil

Microsoft classe les agents par plateforme. Ainsi, un même terme peut désigner différents choix. Commencez par vous poser une question : **qui gère l’orchestration et l’environnement d’exécution — Microsoft ou vous ?** L’orchestration consiste à décider de la prochaine étape : appeler un modèle, utiliser un outil ou déléguer le travail. L’environnement d’exécution est le cadre qui effectue ces étapes.

Distinguez cette question des types d’agents fondés sur le comportement présentés dans la leçon 01. Un assistant de voyage axé sur un objectif peut utiliser plusieurs plateformes Microsoft différentes. Ici, vous choisissez comment le créer et l’exécuter, et non comment modifier son objectif. Décidez d’abord quelle part de l’exécution de l’agent vous devez gérer, puis comparez les options de plateforme.

### Microsoft 365 Copilot

Si vos utilisateurs travaillent dans Microsoft 365 Copilot, choisissez entre étendre son propre moteur et connecter un agent doté de son propre moteur. Les deux approches peuvent placer un agent là où les utilisateurs travaillent ; la différence essentielle est de savoir qui contrôle ses modèles et son orchestration.

| Type | Description | Qui l’exécute | À créer avec |
| --- | --- | --- | --- |
| Agent déclaratif | Ajoute vos instructions, vos connaissances et vos actions à l’orchestrateur et aux modèles de Copilot. Hérite des exigences de Microsoft 365 en matière de sécurité, de conformité et d’IA responsable. | Microsoft exécute le moteur dans Microsoft 365. Aucun hébergement d’agent supplémentaire. | Agent Builder ou Copilot Studio ; Work IQ Dev Tools est la recommandation actuelle pour les scénarios professionnels en code pris en charge. |
| Agent à moteur personnalisé | Vous permet de choisir les modèles, l’orchestration, les connaissances et les compétences pour des scénarios complexes, autonomes ou d’agent à agent. | Le moteur que vous avez choisi s’exécute en dehors de l’orchestration intégrée à Copilot. Les solutions personnalisées doivent être hébergées en dehors de Microsoft 365 ; Copilot Studio fournit une option gérée. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Ne choisissez pas uniquement en fonction de l’application dans laquelle l’agent apparaît. Une expérience dans Teams ou Outlook ne signifie pas automatiquement qu’il s’agit d’un agent déclaratif. Si vous avez besoin d’utiliser vos propres modèles et votre propre orchestration pour cette expérience, envisagez plutôt un agent à moteur personnalisé. Avec un moteur personnalisé, vous devez également veiller à ce que votre solution respecte les exigences en matière de sécurité, de conformité et d’IA responsable.

### Microsoft Foundry Agent Service

Dans Azure, Foundry Agent Service offre un choix similaire entre configuration et code. Choisissez un agent basé sur une invite lorsque des instructions, un modèle et des outils décrivent vos besoins. Choisissez un agent hébergé lorsque votre application doit fournir le framework et l’orchestration.

| Type | Description | Qui l’exécute | À choisir lorsque |
| --- | --- | --- | --- |
| Agent basé sur une invite | Configuration versionnée d’un modèle, d’instructions et d’outils, appelée par le biais de l’API Responses. | Foundry exécute l’orchestration et l’environnement d’exécution. | Vous souhaitez emprunter la voie la plus rapide sans déployer de code d’orchestration. |
| Agent basé sur une invite avec le harnais Microsoft Copilot (préversion) | Le même type d’agent basé sur une invite, avec un environnement d’exécution de harnais géré en option. | Foundry exécute le harnais et son espace de travail isolé. | Vous avez besoin d’un travail pris en charge en plusieurs étapes avec des fichiers, des outils ou des compétences, et vous acceptez les limites de la préversion. |
| Agent vocal basé sur une invite | Agent vocal en temps réel connecté par le biais de Voice Live. | Foundry gère l’orchestration vocale. | Vous avez besoin d’interactions vocales sans héberger l’orchestration vocale. |
| Agent hébergé | Votre code et votre framework, comme Microsoft Agent Framework ou LangGraph, exécutés dans un conteneur. | Vous gérez la logique de l’agent ; Foundry fournit le point de terminaison, l’identité, la mise à l’échelle et l’observabilité. | Vous avez besoin de votre propre framework, état, intergiciel ou orchestration multi-agent. C’est la voie de déploiement utilisée pour le code Agent Framework du cours. |

Appeler Foundry ne nécessite pas d’agent enregistré. Appelez directement l’API Responses si votre application fournit le modèle, les instructions et les outils pour chaque requête. Distinguez cette option d’un agent basé sur une invite enregistré : la définition de l’agent se trouve dans votre application plutôt que dans une ressource d’agent Foundry versionnée.

> [!NOTE]
> Les workflows déclaratifs Foundry (préversion) ont été retirés le 1er décembre 2026. Utilisez plutôt l’orchestration basée sur le code avec Microsoft Agent Framework. Ce retrait ne concerne pas l’orchestration basée sur le code dans les agents hébergés. Consultez les [instructions de migration des workflows](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Le harnais Microsoft Copilot — un environnement d’exécution, pas un nouveau type d’agent

Un harnais est le moteur entourant le modèle qui exécute la boucle de l’agent. Le **harnais Microsoft Copilot (préversion)** détermine l’étape suivante au moment de l’exécution, appelle des outils, applique des compétences, travaille avec des fichiers dans un bac à sable et délègue des tâches à des sous-agents. Microsoft exécute cette boucle et ce bac à sable ; vous fournissez les connaissances, les compétences et les outils.

**Dans Foundry (préversion publique)**, annoncée le 28 octobre 2026, le harnais est un environnement d’exécution facultatif pour les agents basés sur une invite. Votre ressource reste un agent basé sur une invite, et vous continuez à l’appeler par le biais de l’API Responses. La sélection de cet environnement d’exécution ne transforme pas votre agent en agent hébergé.

Il ajoute des outils intégrés pour le système de fichiers, le shell, la récupération web et les sous-agents, ainsi que des outils MCP pris en charge et des compétences réutilisables regroupées dans des dossiers avec `SKILL.md`. Chaque conversation dispose d’un espace de travail distinct en bac à sable. Faites le lien avec [l’ingénierie du contexte dans la leçon 12](../12-context-engineering/README.md) : les compétences fournissent à l’agent des procédures réutilisables et le contexte nécessaire à son travail.

**Dans Copilot Studio (préversion)**, le harnais est une solution de remplacement au harnais standard. Décrivez l’agent en langage naturel plutôt que de créer explicitement des thèmes de conversation. Les compétences remplacent les outils d’invite, les hooks remplacent les thèmes et l’interpréteur de code est intégré. La mémoire (préversion) ajoute du contexte issu d’interactions précédentes ; consultez la [leçon 13](../13-agent-memory/README.md) pour découvrir les concepts sous-jacents de mémoire. La création, le test, l’évaluation et l’utilisation de ces agents peuvent consommer des crédits Copilot dans le cadre de la facturation à l’utilisation.

Vérifiez les limites de la préversion avant de faire votre choix. Dans Foundry, sélectionnez le harnais uniquement lors de la création de l’agent ; vous ne pouvez pas modifier un agent existant, et l’utilisation de votre propre modèle n’est pas prise en charge. Dans Copilot Studio, vous le choisissez également lors de la création, mais la documentation actuelle permet de créer un agent utilisant le harnais à partir d’un agent doté du harnais standard ; le retour en arrière n’est pas pris en charge. Ne supposez pas que les deux plateformes offrent des options de migration identiques. Microsoft ne recommande pas le harnais Foundry en préversion pour les charges de travail de production.

### Lequel dois-je choisir ?

> Q : Mon agent est dans Teams ou Outlook, et je veux que Microsoft gère tout.
>
> R : Choisissez un agent déclaratif utilisant le moteur de Microsoft 365 Copilot.

> Q : Je veux l’agent gouverné le plus rapide dans Azure.
>
> R : Commencez par un agent Foundry basé sur une invite.

> Q : Mon agent basé sur une invite doit effectuer du travail en plusieurs étapes avec des fichiers, des outils et des compétences, et la préversion me convient.
>
> R : Envisagez un agent basé sur une invite avec le harnais Microsoft Copilot (préversion).

> Q : J’ai besoin de mon propre framework, état, intergiciel ou orchestration multi-agent.
>
> R : Choisissez un agent hébergé Foundry.

> Q : J’ai besoin de mes propres modèles et de ma propre orchestration, mais les utilisateurs accèdent à l’agent dans Microsoft 365 Copilot.
>
> R : Choisissez un agent à moteur personnalisé.

Règle générale : **Vous voulez que Microsoft gère le cerveau ? Agent déclaratif ou basé sur une invite. Vous devez gérer le cerveau ? Moteur personnalisé ou agent hébergé.** Ici, le « cerveau » désigne l’orchestration, et pas seulement le choix du modèle.

### Vérification des connaissances

**1. Le harnais Microsoft Copilot est-il un nouveau type d’agent ?**

<details>
<summary>Réponse</summary>

Non. C’est un choix d’environnement d’exécution ; un agent Foundry basé sur une invite reste un agent basé sur une invite.
</details>

**2. Quel type d’agent Foundry déploie du code Microsoft Agent Framework ?**

<details>
<summary>Réponse</summary>

Un agent hébergé.
</details>

**3. Quel type d’agent Microsoft 365 utilise l’orchestrateur de Copilot ?**

<details>
<summary>Réponse</summary>

Un agent déclaratif.
</details>

## Puis-je intégrer directement les outils de mon écosystème Azure existant, ou ai-je besoin de solutions autonomes ?

La réponse est oui : vous pouvez intégrer directement les outils de votre écosystème Azure existant, en particulier avec Microsoft Foundry Agent Service, qui a été conçu pour fonctionner de manière transparente avec les autres services Azure. Vous pouvez, par exemple, intégrer Bing, Azure AI Search et Azure Functions. L’intégration avec Microsoft Foundry est également poussée.

Microsoft Agent Framework s’intègre également aux services Azure par le biais de `FoundryChatClient` et d’Azure Identity, ce qui vous permet d’appeler directement les services Azure depuis les outils de votre agent.

## Exemples de code

Pour le bloc-notes Foundry, effectuez les [vérifications de configuration et de connexion au cours](../00-course-setup/README.md#verify-your-setup). Le bloc-notes Azure OpenAI distinct appelle directement un modèle ; une exécution réussie ne vérifie pas l’accès à votre projet Foundry.

- Exercice sur le portail : [Créer un agent dans Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python : [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python : [Créer et appeler un agent Foundry basé sur une invite avec le harnais Copilot (préversion)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python : [Déployer un agent Agent Framework hébergé](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python : [Agent Framework (API Responses Azure OpenAI)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET : [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## D’autres questions sur les frameworks d’agents IA ?

Rejoignez le [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) pour rencontrer d’autres apprenants, participer aux permanences et obtenir des réponses à vos questions sur les agents IA.

## Références

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Présentation de Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Comparer les agents déclaratifs et à moteur personnalisé de Microsoft 365 Copilot</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Présentation de Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Agents basés sur une invite dans Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Déployer un agent hébergé</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Exemple d’agent hébergé Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Utiliser le harnais Microsoft Copilot avec des agents basés sur une invite (préversion)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Annonce du harnais Microsoft Copilot dans Foundry (28 octobre 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Harnais Microsoft Copilot dans Copilot Studio (préversion)</a>

## Leçon précédente

[Présentation des agents IA et de leurs cas d’utilisation](../01-intro-to-ai-agents/README.md)

## Leçon suivante

[Comprendre les modèles de conception agentique](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->