# Découvrir Microsoft Agent Framework

![Agent Framework](../../../translated_images/fr/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Introduction

Cette leçon abordera les sujets suivants :

- Comprendre Microsoft Agent Framework : principales fonctionnalités et valeur  
- Découvrir les concepts clés de Microsoft Agent Framework
- Modèles avancés de MAF : workflows, intergiciels et mémoire

## Objectifs pédagogiques

À l’issue de cette leçon, vous saurez :

- Créer des agents IA prêts pour la production à l’aide de Microsoft Agent Framework
- Appliquer les fonctionnalités principales de Microsoft Agent Framework à vos cas d’usage agentiques
- Utiliser des modèles avancés, notamment les workflows, les intergiciels et l’observabilité

## Exemples de code 

Les exemples de code pour [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) se trouvent dans ce dépôt, dans les fichiers `xx-python-agent-framework` et `xx-dotnet-agent-framework`.

## Comprendre Microsoft Agent Framework

![Introduction au framework](../../../translated_images/fr/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) est le framework unifié de Microsoft pour créer des agents IA. Il offre la flexibilité nécessaire pour répondre à la grande variété de cas d’usage agentiques rencontrés aussi bien dans les environnements de production que de recherche, notamment :

- **Orchestration séquentielle d’agents** dans les scénarios qui nécessitent des workflows étape par étape.
- **Orchestration concurrente** dans les scénarios où les agents doivent effectuer des tâches en même temps.
- **Orchestration par discussion de groupe** dans les scénarios où les agents peuvent collaborer sur une même tâche.
- **Orchestration par transfert** dans les scénarios où les agents se transmettent la tâche à mesure que les sous-tâches sont terminées.
- **Orchestration magnétique** dans les scénarios où un agent gestionnaire crée et modifie une liste de tâches et coordonne les sous-agents pour les accomplir.

Pour déployer des agents IA en production, MAF comprend également des fonctionnalités pour :

- **L’observabilité** grâce à OpenTelemetry, qui permet de suivre chaque action de l’agent IA, notamment les appels d’outils, les étapes d’orchestration, les flux de raisonnement et les performances, via les tableaux de bord Microsoft Foundry.
- **La sécurité**, en hébergeant les agents de manière native sur Microsoft Foundry, qui inclut des contrôles de sécurité tels que l’accès basé sur les rôles, la gestion des données privées et la sécurité du contenu intégrée.
- **La durabilité**, car les threads et les workflows des agents peuvent être suspendus, repris et rétablis après des erreurs, ce qui permet des processus de plus longue durée.
- **Le contrôle**, car les workflows avec intervention humaine sont pris en charge et les tâches peuvent être marquées comme nécessitant une approbation humaine.

Microsoft Agent Framework met également l’accent sur l’interopérabilité :

- **Indépendance vis-à-vis du cloud** : les agents peuvent s’exécuter dans des conteneurs, sur site et sur plusieurs clouds différents.
- **Indépendance vis-à-vis du fournisseur** : les agents peuvent être créés à l’aide du SDK de votre choix, notamment Azure OpenAI et OpenAI
- **Intégration de normes ouvertes** : les agents peuvent utiliser des protocoles tels que Agent-to-Agent (A2A) et Model Context Protocol (MCP) pour découvrir et utiliser d’autres agents et outils.
- **Plugins et connecteurs** : des connexions peuvent être établies avec des services de données et de mémoire tels que Microsoft Fabric, SharePoint, Pinecone et Qdrant.

Voyons comment ces fonctionnalités s’appliquent à certains des concepts fondamentaux de Microsoft Agent Framework.

Exécutez votre code Microsoft Agent Framework localement, déployez-le sur Microsoft Foundry en tant qu’agent hébergé ou connectez-le à un agent d’invite Foundry. Avec un agent d’invite, Foundry exécute l’orchestration de cet agent ; avec un agent hébergé, votre code gère l’orchestration tandis que Foundry gère l’hébergement. Consultez [Les types d’agents Microsoft en un coup d’œil dans la leçon 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) pour distinguer le choix de votre framework de vos choix d’environnement d’exécution et d’hébergement.

## Concepts clés de Microsoft Agent Framework

### Agents

![Agent Framework](../../../translated_images/fr/agent-components.410a06daf87b4fef.webp)

**Créer des agents**

La création d’un agent consiste à définir le service d’inférence (fournisseur de LLM), un
ensemble d’instructions que l’agent IA doit suivre et un `name` qui lui est attribué.
Installez les dépendances du cours et configurez votre projet Microsoft Foundry
en suivant le [guide de configuration du cours](../00-course-setup/README.md) avant d’exécuter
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

Pour un point de terminaison Azure OpenAI autonome, consultez l’[exemple Azure OpenAI de la leçon 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Si vous utilisez également OpenAI, définissez `OPENAI_API_KEY` dans votre environnement. `OpenAIChatClient`
utilise l’API Responses et `OpenAIChatCompletionClient` utilise l’API Chat Completions.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

Pour un point de terminaison Chat Completions compatible avec OpenAI, spécifiez son URL de base et son modèle.
Cet exemple [MiniMax](https://platform.minimaxi.com/) nécessite également `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Pour les agents distants utilisant le protocole A2A, consultez l’[exemple A2A de la leçon 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Exécuter des agents**

Utilisez `agent.run()` pour obtenir une réponse complète. Pour recevoir les mises à jour au fur et à mesure,
parcourez `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Chaque exécution d’agent peut également être assortie d’options pour personnaliser des paramètres tels que `max_tokens` utilisé par l’agent, `tools` que cet agent peut appeler, et même le `model` utilisé par l’agent.

Cela est utile lorsque des modèles ou des outils spécifiques sont nécessaires pour accomplir la tâche d’un utilisateur.

**Outils**

Les outils peuvent être définis lors de la définition de l’agent :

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

mais aussi lors de l’exécution de l’agent :

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Sessions d’agent**

Utilisez `agent.create_session()` et transmettez la même session à chaque exécution pour conserver
l’état de la conversation entre les tours. Une exécution sans session ne partage pas son contexte
avec une exécution ultérieure.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Vous pouvez ensuite sérialiser la session pour la stocker en vue d’une utilisation ultérieure :

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Intergiciel d’agent**

Les agents interagissent avec des outils et des LLM pour accomplir les tâches des utilisateurs. Dans certains scénarios, nous souhaitons exécuter ou suivre des actions entre ces interactions. Les intergiciels d’agent nous permettent de le faire grâce aux éléments suivants :

*Intergiciel de fonction*

Cet intergiciel permet d’exécuter une action entre l’agent et une fonction ou un outil qu’il va appeler. Par exemple, il peut être utilisé lorsque vous souhaitez journaliser un appel de fonction.

Dans le code ci-dessous, `next` détermine si l’intergiciel suivant ou la fonction elle-même doit être appelé.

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

*Intergiciel de chat*

Cet intergiciel permet d’exécuter une action ou de la consigner entre l’agent et les requêtes envoyées au LLM.

Il contient des informations importantes, telles que les `messages` envoyés au service d’IA.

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

**Mémoire d’agent**

Comme vu dans la leçon `Agentic Memory`, la mémoire est un élément important qui permet à l’agent d’intervenir dans différents contextes. MAF propose plusieurs types de mémoire :

*Stockage en mémoire*

Il s’agit de la mémoire stockée dans les sessions pendant l’exécution de l’application.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Messages persistants*

Cette mémoire est utilisée pour stocker l’historique des conversations entre différentes sessions. Elle est définie à l’aide de `chat_message_store_factory` :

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

Cette mémoire est ajoutée au contexte avant l’exécution des agents. Ces mémoires peuvent être stockées dans des services externes tels que mem0 :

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

**Observabilité des agents**

L’observabilité est essentielle pour créer des systèmes agentiques fiables et faciles à maintenir. MAF s’intègre à OpenTelemetry pour fournir des traces et des métriques permettant d’améliorer l’observabilité.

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

### Workflows

MAF propose des workflows composés d’étapes prédéfinies pour accomplir une tâche, dans lesquelles des agents IA interviennent comme composants.

Les workflows sont composés de différents éléments qui permettent de mieux contrôler le flux d’exécution. Ils prennent également en charge **l’orchestration multi-agent** et **la création de points de contrôle** pour enregistrer leur état.

Les composants principaux d’un workflow sont les suivants :

**Exécuteurs**

Les exécuteurs reçoivent des messages d’entrée, effectuent les tâches qui leur sont attribuées, puis produisent un message de sortie. Le workflow progresse ainsi vers l’accomplissement de la tâche globale. Les exécuteurs peuvent être des agents IA ou de la logique personnalisée.

**Arêtes**

Les arêtes servent à définir le flux des messages dans un workflow. Il peut s’agir de :

*Arêtes directes* - Connexions simples entre deux exécuteurs :

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Arêtes conditionnelles* - Activées lorsqu’une condition donnée est remplie. Par exemple, lorsque les chambres d’hôtel sont indisponibles, un exécuteur peut suggérer d’autres options.

*Arêtes de type switch-case* - Acheminent les messages vers différents exécuteurs en fonction de conditions définies. Par exemple, si un client voyageur bénéficie d’un accès prioritaire, ses tâches seront traitées par un autre workflow.

*Arêtes de diffusion* - Envoient un message à plusieurs cibles.

*Arêtes de convergence* - Collectent plusieurs messages provenant de différents exécuteurs et les envoient à une seule cible.

**Événements**

Pour améliorer l’observabilité des workflows, MAF propose des événements intégrés liés à l’exécution, notamment :

- `WorkflowStartedEvent`  - L’exécution du workflow commence
- `WorkflowOutputEvent` - Le workflow produit une sortie
- `WorkflowErrorEvent` - Le workflow rencontre une erreur
- `ExecutorInvokeEvent`  - L’exécuteur commence le traitement
- `ExecutorCompleteEvent`  -  L’exécuteur termine le traitement
- `RequestInfoEvent` - Une requête est émise

## Modèles avancés de MAF

Les sections ci-dessus présentent les concepts clés de Microsoft Agent Framework. À mesure que vous créez des agents plus complexes, voici quelques modèles avancés à prendre en compte :

- **Composition d’intergiciels** : enchaînez plusieurs gestionnaires d’intergiciels (journalisation, authentification, limitation du débit) à l’aide des intergiciels de fonction et de chat pour contrôler avec précision le comportement de l’agent.
- **Création de points de contrôle de workflow** : utilisez les événements du workflow et la sérialisation pour enregistrer et reprendre les processus d’agent de longue durée.
- **Sélection dynamique d’outils** : combinez la RAG sur les descriptions des outils avec l’enregistrement des outils de MAF pour ne présenter que les outils pertinents pour chaque requête.
- **Transfert entre agents** : utilisez les arêtes de workflow et le routage conditionnel pour orchestrer les transferts entre agents spécialisés.

## Héberger des agents LangChain / LangGraph sur Microsoft Foundry

Microsoft Agent Framework est **interopérable avec les frameworks** — vous n’êtes pas limité aux agents écrits avec MAF. Si vous avez déjà créé un agent avec **LangChain** ou **LangGraph**, vous pouvez l’exécuter en tant qu’**agent hébergé Microsoft Foundry** afin que Foundry gère pour vous l’environnement d’exécution, les sessions, la mise à l’échelle, l’identité et les points de terminaison de protocole, tandis que la logique de votre agent reste dans LangGraph.

Pour cela, utilisez le package `langchain_azure_ai.agents.hosting`, qui expose un graphe LangGraph compilé via les mêmes protocoles que ceux utilisés par les agents hébergés Foundry.

**1. Installez le composant supplémentaire d’hébergement :**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Le composant supplémentaire `hosting` installe les bibliothèques de protocoles Foundry : `azure-ai-agentserver-responses` (le point de terminaison `/responses` compatible avec OpenAI) et `azure-ai-agentserver-invocations` (le point de terminaison générique `/invocations`).

**2. Choisissez un protocole d’hébergement :**

| Protocole | Classe d’hôte | Point de terminaison | À utiliser lorsque |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Vous souhaitez un chat compatible avec OpenAI, la diffusion en continu, l’historique des réponses et le suivi des conversations — le choix par défaut recommandé pour les agents conversationnels. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Vous avez besoin d’une structure JSON personnalisée, d’un point de terminaison de type webhook ou d’un traitement non conversationnel. |

Comme **l’API Responses est l’API principale pour le développement d’agents dans Foundry**, commencez par `ResponsesHostServer` pour la plupart des agents.

**3. Configurez les variables d’environnement** (`az login` en premier pour que `DefaultAzureCredential` puisse s’authentifier) :

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Lorsque l’agent s’exécutera ensuite en tant qu’agent hébergé dans Foundry, la plateforme injectera automatiquement `FOUNDRY_PROJECT_ENDPOINT`.

**4. Exposez un agent LangGraph via le protocole Responses :**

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

- **Conversations** : les clients poursuivent une conversation en transmettant `previous_response_id` ou un ID `conversation`. Si votre graphe est compilé avec un mécanisme de points de contrôle LangGraph, Foundry associe l’état de la conversation au point de contrôle (utilisez un mécanisme de points de contrôle durable en production ; `MemorySaver` convient aux tests locaux).
- **Intervention humaine** : si votre graphe utilise `interrupt()` de LangGraph, `ResponsesHostServer` présente l’interruption en attente sous la forme d’un élément Responses `function_call` / `mcp_approval_request`, et les clients reprennent avec un `function_call_output` / `mcp_approval_response` correspondant.
- **Déployer sur Foundry** : cet exemple local `ResponsesHostServer` ne constitue pas, à lui seul, un modèle de déploiement Foundry. Pour effectuer un déploiement réel, suivez le [guide de démarrage rapide des agents hébergés](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent) actuel, sélectionnez le parcours LangChain/LangGraph et utilisez l’[exemple d’agent hébergé Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) maintenu. Le déploiement nécessite le rôle **Gestionnaire de projet Foundry** et d’autres prérequis de projet ; consultez le modèle avant de provisionner les ressources.

Une version locale exécutable de cet exemple se trouve dans [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Pour suivre le guide complet d’hébergement de LangGraph, y compris le protocole Invocations, les schémas de requête personnalisés et le dépannage, consultez [Héberger des agents LangGraph en tant qu’agents hébergés Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Exemples de code 

Vous trouverez des exemples de code pour Microsoft Agent Framework dans ce dépôt, dans les fichiers `xx-python-agent-framework` et `xx-dotnet-agent-framework`.

## D’autres questions sur Microsoft Agent Framework ?

Rejoignez le [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) pour rencontrer d’autres apprenants, participer aux permanences et obtenir des réponses à vos questions sur les agents IA.
## Leçon précédente

[Mémoire pour les agents IA](../13-agent-memory/README.md)

## Leçon suivante

[Créer des agents capables d’utiliser un ordinateur (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->