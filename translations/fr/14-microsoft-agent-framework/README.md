# Exploration du Microsoft Agent Framework

![Agent Framework](../../../translated_images/fr/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Introduction

Cette leçon couvrira :

- Comprendre Microsoft Agent Framework : fonctionnalités clés et valeur  
- Explorer les concepts clés de Microsoft Agent Framework
- Modèles avancés MAF : flux de travail, middleware et mémoire

## Objectifs d'apprentissage

Après avoir terminé cette leçon, vous saurez comment :

- Construire des agents IA prêts pour la production en utilisant Microsoft Agent Framework
- Appliquer les fonctionnalités principales de Microsoft Agent Framework à vos cas d'utilisation agentique
- Utiliser des modèles avancés incluant les flux de travail, le middleware et l'observabilité

## Exemples de code 

Des exemples de code pour [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) se trouvent dans ce dépôt sous les fichiers `xx-python-agent-framework` et `xx-dotnet-agent-framework`.

## Comprendre Microsoft Agent Framework

![Framework Intro](../../../translated_images/fr/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) est le cadre unifié de Microsoft pour construire des agents IA. Il offre la flexibilité pour aborder la grande variété des cas d'usage agentiques vus à la fois en production et en recherche incluant :

- **Orchestration séquentielle d'agents** dans les scénarios où des flux de travail étape par étape sont nécessaires.
- **Orchestration concurrente** dans les scénarios où les agents doivent accomplir des tâches en même temps.
- **Orchestration de groupe de discussion** dans les scénarios où les agents peuvent collaborer sur une tâche.
- **Orchestration de transmission** dans les scénarios où les agents se transmettent la tâche à mesure que les sous-tâches sont accomplies.
- **Orchestration magnétique** dans les scénarios où un agent gestionnaire crée et modifie une liste de tâches et gère la coordination des sous-agents pour accomplir la tâche.

Pour livrer des agents IA en production, MAF inclut également des fonctionnalités pour :

- **Observabilité** via l'utilisation d'OpenTelemetry où chaque action de l'agent IA y compris l'invocation d'outil, les étapes d'orchestration, les flux de raisonnement et la surveillance de performance via les tableaux de bord Microsoft Foundry.
- **Sécurité** en hébergeant les agents nativement sur Microsoft Foundry incluant des contrôles de sécurité comme l'accès basé sur les rôles, la gestion des données privées et la sécurité intégrée du contenu.
- **Durabilité** car les threads et flux de travail des agents peuvent être mis en pause, repris et récupérer d'erreurs ce qui permet des processus plus longs.
- **Contrôle** car les flux de travail humain dans la boucle sont supportés où les tâches sont marquées comme nécessitant une approbation humaine.

Microsoft Agent Framework est aussi centré sur l'interopérabilité par :

- **Être indépendant du cloud** - Les agents peuvent fonctionner dans des conteneurs, sur site et à travers différents clouds.
- **Être indépendant du fournisseur** - Les agents peuvent être créés via votre SDK préféré incluant Azure OpenAI et OpenAI
- **Intégrer des standards ouverts** - Les agents peuvent utiliser des protocoles tels que Agent-to-Agent (A2A) et Model Context Protocol (MCP) pour découvrir et utiliser d'autres agents et outils.
- **Plugins et connecteurs** - Des connexions peuvent être faites aux services de données et mémoire tels que Microsoft Fabric, SharePoint, Pinecone et Qdrant.

Regardons comment ces fonctionnalités sont appliquées à certains des concepts clés de Microsoft Agent Framework.

Exécutez votre code Microsoft Agent Framework localement, déployez-le sur Microsoft Foundry comme agent hébergé, ou connectez-le à un agent prompt Foundry. Utiliser un agent prompt signifie que Foundry exécute l'orchestration de cet agent ; déployer un agent hébergé signifie que votre code possède l'orchestration tandis que Foundry gère l'hébergement. Consultez [types d'agents Microsoft en un coup d'œil dans la leçon 02](../../../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) pour séparer votre choix de framework de vos choix d'exécution et d'hébergement.

## Concepts clés de Microsoft Agent Framework

### Agents

![Agent Framework](../../../translated_images/fr/agent-components.410a06daf87b4fef.webp)

**Création d'agents**

La création d'agents se fait en définissant le service d'inférence (fournisseur LLM), un
ensemble d'instructions que l'agent IA doit suivre, et un `name` assigné.
Installez les dépendances du cours et configurez votre projet Microsoft Foundry
en utilisant le [guide d'installation du cours](../00-course-setup/README.md) avant d'exécuter
ces exemples.

```python
import os

from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()

client = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)
agent = client.as_agent(
    name="TripRecommender",
    instructions="Recommend destinations based on the traveler's preferences.",
)
```

Pour un point de terminaison Azure OpenAI autonome, voir l'[exemple Azure OpenAI de la leçon 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Si vous utilisez également OpenAI, définissez `OPENAI_API_KEY` dans votre environnement. `OpenAIChatClient`
utilise l'API Responses et `OpenAIChatCompletionClient` utilise l'API Chat Completions.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

Pour un point de terminaison Chat Completions compatible OpenAI, spécifiez son URL de base et le modèle.
Cet exemple [MiniMax](https://platform.minimaxi.com/) nécessite également `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Pour les agents distants utilisant le protocole A2A, voir l'[exemple A2A de la leçon 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Exécution d'agents**

Utilisez `agent.run()` pour une réponse complète. Pour recevoir les mises à jour au fur et à mesure,
itérez sur `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Chaque exécution d'agent peut aussi avoir des options pour personnaliser des paramètres tels que `max_tokens` utilisés par l'agent, `tools` que cet agent peut appeler, et même le `model` lui-même utilisé pour l'agent.

Ceci est utile dans les cas où des modèles ou outils spécifiques sont requis pour accomplir la tâche d'un utilisateur.

**Outils**

Les outils peuvent être définis à la fois lors de la définition de l'agent :

```python
from typing import Annotated

from agent_framework import tool
from pydantic import Field


@tool
def get_attractions(
    location: Annotated[str, Field(description="The city to look up")],
) -> str:
    """Look up attractions in a small example directory."""
    attractions = {"seattle": "Pike Place Market and the Space Needle"}
    return attractions.get(location.strip().lower(), f"No attractions listed for {location}.")


agent_with_tools = client.as_agent(
    instructions="Use the directory to recommend attractions.",
    tools=[get_attractions],
)
```

et aussi lors de l'exécution de l'agent :

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Sessions d'agent**

Utilisez `agent.create_session()` et passez la même session à chaque exécution pour conserver
l'état de la conversation à travers les tours. Une exécution sans session ne partage pas le contexte
avec une exécution ultérieure.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Vous pouvez ensuite sérialiser la session pour la stocker pour une utilisation ultérieure :

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Middleware d'agent**

Les agents interagissent avec des outils et des LLM pour accomplir les tâches des utilisateurs. Dans certains scénarios, nous voulons exécuter ou suivre des actions entre ces interactions. Le middleware d'agent nous permet de faire cela à travers :

*Middleware de fonction*

Ce middleware permet d'exécuter une action entre l'agent et une fonction/outil qu'il va appeler. Un exemple d'utilisation serait de faire des logs lors de l'appel de la fonction.

Dans le code ci-dessous `next` définit si le middleware suivant ou la fonction réelle doit être appelée.

```python
async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[FunctionInvocationContext], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # Pre-processing: Log before function execution
    print(f"[Function] Calling {context.function.name}")

    # Continue to next middleware or function execution
    await next(context)

    # Post-processing: Log after function execution
    print(f"[Function] {context.function.name} completed")
```

*Middleware de chat*

Ce middleware permet d'exécuter ou d'enregistrer une action entre l'agent et les requêtes entre le LLM.

Cela contient des informations importantes telles que les `messages` qui sont envoyées au service IA.

```python
async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[ChatContext], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # Pre-processing: Log before AI call
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # Continue to next middleware or AI service
    await next(context)

    # Post-processing: Log after AI response
    print("[Chat] AI response received")

```

**Mémoire d'agent**

Comme abordé dans la leçon `Agentic Memory`, la mémoire est un élément important pour permettre à l'agent de fonctionner sur différents contextes. MAF offre plusieurs types de mémoires :

*Stockage en mémoire*

C'est la mémoire stockée dans les sessions durant le runtime de l'application.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Messages persistants*

Cette mémoire est utilisée pour stocker l'historique des conversations à travers différentes sessions. Elle est définie via le `chat_message_store_factory` :

```python
from agent_framework import ChatMessageStore

# Create a custom message store
def create_message_store():
    return ChatMessageStore()

agent = ChatAgent(
    chat_client=OpenAIChatClient(),
    instructions="You are a Travel assistant.",
    chat_message_store_factory=create_message_store
)

```

*Mémoire dynamique*

Cette mémoire est ajoutée au contexte avant que les agents ne soient exécutés. Ces mémoires peuvent être stockées dans des services externes tels que mem0 :

```python
from agent_framework.mem0 import Mem0Provider

# Using Mem0 for advanced memory capabilities
memory_provider = Mem0Provider(
    api_key="your-mem0-api-key",
    user_id="user_123",
    application_id="my_app"
)

agent = ChatAgent(
    chat_client=OpenAIChatClient(),
    instructions="You are a helpful assistant with memory.",
    context_providers=memory_provider
)

```

**Observabilité d'agent**

L'observabilité est importante pour construire des systèmes agentiques fiables et maintenables. MAF s'intègre à OpenTelemetry pour fournir traçage et métriques pour une meilleure observabilité.

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()
with tracer.start_as_current_span("my_custom_span"):
    # do something
    pass
counter = meter.create_counter("my_custom_counter")
counter.add(1, {"key": "value"})
```

### Flux de travail

MAF offre des flux de travail qui sont des étapes prédéfinies pour accomplir une tâche et incluent les agents IA comme composants dans ces étapes.

Les flux de travail sont composés de différents composants permettant un meilleur contrôle du flux. Les flux de travail permettent aussi l'**orchestration multi-agent** et le **point de contrôle** pour sauvegarder les états du flux.

Les composants principaux d'un flux de travail sont :

**Exécuteurs**

Les exécuteurs reçoivent des messages d'entrée, exécutent leurs tâches assignées, puis produisent un message de sortie. Ceci fait avancer le flux de travail vers l'accomplissement de la tâche globale. Les exécuteurs peuvent être des agents IA ou une logique personnalisée.

**Arêtes**

Les arêtes sont utilisées pour définir le flux des messages dans un flux de travail. Elles peuvent être :

*Arêtes directes* - Connexions simples un-à-un entre exécuteurs :

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Arêtes conditionnelles* - Activées après qu'une certaine condition est remplie. Par exemple, lorsque les chambres d'hôtel ne sont pas disponibles, un exécuteur peut suggérer d'autres options.

*Arêtes switch-case* - Dirigent les messages vers différents exécuteurs en fonction de conditions définies. Par exemple, si un client voyageur a un accès prioritaire et ses tâches seront traitées via un autre flux de travail.

*Arêtes en éclatement* - Envoient un message à plusieurs cibles.

*Arêtes en convergence* - Collectent plusieurs messages de différents exécuteurs et envoient à une cible.

**Événements**

Pour fournir une meilleure observabilité des flux de travail, MAF offre des événements intégrés pour l'exécution incluant :

- `WorkflowStartedEvent`  - L'exécution du flux commence
- `WorkflowOutputEvent` - Le flux produit une sortie
- `WorkflowErrorEvent` - Le flux rencontre une erreur
- `ExecutorInvokeEvent`  - L'exécuteur commence le traitement
- `ExecutorCompleteEvent`  - L'exécuteur termine le traitement
- `RequestInfoEvent` - Une requête est lancée

## Modèles MAF avancés

Les sections ci-dessus couvrent les concepts clés de Microsoft Agent Framework. En construisant des agents plus complexes, voici quelques modèles avancés à considérer :

- **Composition de middleware** : Enchaîner plusieurs gestionnaires middleware (journalisation, authentification, limitation de débit) en utilisant middleware de fonction et de chat pour un contrôle fin sur le comportement de l'agent.
- **Point de contrôle de flux de travail** : Utiliser les événements du flux et la sérialisation pour sauvegarder et reprendre des processus d'agents longs.
- **Sélection dynamique d'outils** : Combiner RAG sur les descriptions d'outils avec l'enregistrement d'outils de MAF pour ne présenter que les outils pertinents par requête.
- **Transmission multi-agent** : Utiliser les arêtes de flux et le routage conditionnel pour orchestrer les transmissions entre agents spécialisés.

## Héberger des agents LangChain / LangGraph sur Microsoft Foundry

Microsoft Agent Framework est **interopérable avec différents frameworks** — vous n'êtes pas limité aux agents écrits avec MAF. Si vous avez déjà un agent construit avec **LangChain** ou **LangGraph**, vous pouvez l'exécuter comme **agent hébergé Microsoft Foundry** afin que Foundry gère l'exécution, les sessions, la montée en charge, l'identité, et les points de terminaison de protocole pour vous, tandis que votre logique d'agent reste dans LangGraph.

Ceci est réalisé avec le package `langchain_azure_ai.agents.hosting`, qui expose un graphique LangGraph compilé sur les mêmes protocoles que les agents hébergés Foundry utilisent.

**1. Installer l'extra d'hébergement :**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

L'extra `hosting` installe les bibliothèques de protocole Foundry : `azure-ai-agentserver-responses` (le point de terminaison `/responses` compatible OpenAI) et `azure-ai-agentserver-invocations` (le point de terminaison générique `/invocations`).

**2. Choisir un protocole d'hébergement :**

| Protocole | Classe d'hôte | Point d'arrivée | Utilisation |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Vous voulez un chat compatible OpenAI, avec streaming, historique des réponses, et conversation en fil — c'est le défaut recommandé pour les agents conversationnels. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Vous avez besoin d'une forme JSON personnalisée, d'un point de terminaison style webhook, ou d'un traitement non-conversationnel. |

Parce que **l'API Responses est l'API principale pour le développement d'agents dans Foundry**, commencez avec `ResponsesHostServer` pour la plupart des agents.

**3. Configurer les variables d'environnement** (`az login` en premier pour que `DefaultAzureCredential` puisse s'authentifier) :

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Quand l'agent s'exécutera plus tard comme agent hébergé dans Foundry, la plateforme injectera `FOUNDRY_PROJECT_ENDPOINT` automatiquement.

**4. Exposer un agent LangGraph sur le protocole Responses :**

```python
import os

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain_azure_ai.agents.hosting import ResponsesHostServer

_AZURE_AI_SCOPE = "https://ai.azure.com/.default"


def build_chat_model() -> ChatOpenAI:
    project_endpoint = os.environ["FOUNDRY_PROJECT_ENDPOINT"].rstrip("/")
    deployment = os.environ.get("FOUNDRY_MODEL_NAME", "gpt-5-mini")
    credential = DefaultAzureCredential()
    project = AIProjectClient(endpoint=project_endpoint, credential=credential)
    openai_client = project.get_openai_client()
    token_provider = get_bearer_token_provider(credential, _AZURE_AI_SCOPE)

    # ChatOpenAI here targets the Foundry project's OpenAI-compatible (Responses) endpoint.
    return ChatOpenAI(
        model=deployment,
        base_url=str(openai_client.base_url),
        api_key=token_provider,
    )


def main() -> None:
    graph = create_agent(build_chat_model(), tools=[])
    port = int(os.environ.get("PORT", "8088"))
    ResponsesHostServer(graph).run(port=port)


if __name__ == "__main__":
    main()
```

Exécutez-le localement avec `python main.py`, puis envoyez une requête Responses à `http://localhost:8088/responses`.

**Comportements clés :**

- **Conversations** : Les clients poursuivent une conversation en transmettant `previous_response_id` ou un ID `conversation`. Si votre graphique est compilé avec un LangGraph checkpointer, Foundry associe l'état de la conversation au point de contrôle (utilisez un checkpointer durable en production ; `MemorySaver` convient pour des tests locaux).
- **Humain dans la boucle** : Si votre graphique utilise LangGraph `interrupt()`, `ResponsesHostServer` affiche l'interruption en attente comme un item Responses `function_call` / `mcp_approval_request`, et les clients reprennent avec un `function_call_output` / `mcp_approval_response` correspondant.
- **Déploiement sur Foundry** : Utilisez Azure Developer CLI — `azd ext install azure.ai.agents`, `azd ai agent init -m <manifest>`, `azd ai agent run` (local, nécessite Docker), puis `azd provision` et `azd deploy`. Le déploiement agent hébergé nécessite le rôle **Foundry Project Manager**.

Une version exécutable de cet exemple se trouve dans [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Pour le guide complet (protocole Invocations, schémas de requête personnalisés, et dépannage), voir [Héberger des agents LangGraph comme agents hébergés Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Exemples de code 

Des exemples de code pour Microsoft Agent Framework peuvent être trouvés dans ce dépôt sous les fichiers `xx-python-agent-framework` et `xx-dotnet-agent-framework`.

## Vous avez plus de questions sur Microsoft Agent Framework ?

Rejoignez le [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) pour rencontrer d'autres apprenants, assister aux heures de bureau et obtenir des réponses à vos questions sur les agents IA.
## Leçon précédente

[Mémoire pour les agents IA](../13-agent-memory/README.md)

## Leçon suivante

[Création d'agents d'utilisation informatique (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->