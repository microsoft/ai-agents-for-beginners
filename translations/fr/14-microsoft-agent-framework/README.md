# Découvrir Microsoft Agent Framework

![Agent Framework](../../../translated_images/fr/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Introduction

Cette leçon abordera :

- Comprendre Microsoft Agent Framework : fonctionnalités clés et valeur  
- Explorer les concepts clés de Microsoft Agent Framework
- Modèles avancés de MAF : workflows, intergiciels et mémoire

## Objectifs d’apprentissage

Après avoir terminé cette leçon, vous saurez comment :

- Créer des agents IA prêts pour la production à l’aide de Microsoft Agent Framework
- Appliquer les fonctionnalités de base de Microsoft Agent Framework à vos cas d’usage agentiques
- Utiliser des modèles avancés, notamment les workflows, les intergiciels et l’observabilité

## Exemples de code 

Les exemples de code pour [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) se trouvent dans ce dépôt, dans les fichiers `xx-python-agent-framework` et `xx-dotnet-agent-framework`.

## Comprendre Microsoft Agent Framework

![Framework Intro](../../../translated_images/fr/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) est le framework unifié de Microsoft pour créer des agents IA. Il offre la flexibilité nécessaire pour répondre à la grande variété de cas d’usage agentiques rencontrés dans les environnements de production et de recherche, notamment :

- **Orchestration séquentielle d’agents** dans les scénarios qui nécessitent des workflows étape par étape.
- **Orchestration concurrente** dans les scénarios où les agents doivent accomplir des tâches simultanément.
- **Orchestration en discussion de groupe** dans les scénarios où les agents peuvent collaborer sur une même tâche.
- **Orchestration par transfert** dans les scénarios où les agents se transmettent la tâche à mesure que les sous-tâches sont terminées.
- **Orchestration magnétique** dans les scénarios où un agent gestionnaire crée et modifie une liste de tâches et coordonne les sous-agents pour accomplir la tâche.

Pour mettre en production des agents IA, MAF comprend également des fonctionnalités pour :

- **L’observabilité**, grâce à OpenTelemetry, où chaque action de l’agent IA, y compris les appels d’outils, les étapes d’orchestration, les flux de raisonnement et la surveillance des performances, est suivie au moyen des tableaux de bord Microsoft Foundry.
- **La sécurité**, en hébergeant les agents de manière native sur Microsoft Foundry, qui comprend des contrôles de sécurité tels que l’accès basé sur les rôles, le traitement des données privées et la sécurité du contenu intégrée.
- **La durabilité**, car les fils de discussion et workflows des agents peuvent être mis en pause, repris et rétablis après des erreurs, ce qui permet des processus de plus longue durée.
- **Le contrôle**, car les workflows avec intervention humaine sont pris en charge et permettent de marquer les tâches comme nécessitant une approbation humaine.

Microsoft Agent Framework met également l’accent sur l’interopérabilité en :

- **Étant indépendant du cloud** - Les agents peuvent s’exécuter dans des conteneurs, sur site et sur plusieurs clouds différents.
- **Étant indépendant du fournisseur** - Les agents peuvent être créés à l’aide de votre SDK préféré, notamment Azure OpenAI et OpenAI
- **Intégrant des normes ouvertes** - Les agents peuvent utiliser des protocoles tels que Agent-to-Agent(A2A) et Model Context Protocol (MCP) pour découvrir et utiliser d’autres agents et outils.
- **Proposant des plug-ins et des connecteurs** - Des connexions peuvent être établies avec des services de données et de mémoire tels que Microsoft Fabric, SharePoint, Pinecone et Qdrant.

Voyons comment ces fonctionnalités s’appliquent à certains des concepts de base de Microsoft Agent Framework.

Exécutez votre code Microsoft Agent Framework localement, déployez-le sur Microsoft Foundry en tant qu’agent hébergé ou connectez-le à un agent d’invite Foundry. Avec un agent d’invite, Foundry exécute l’orchestration de cet agent ; avec un agent hébergé, votre code gère l’orchestration tandis que Foundry gère l’hébergement. Consultez [Aperçu des types d’agents Microsoft dans la leçon 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) pour distinguer le choix de votre framework de vos choix d’environnement d’exécution et d’hébergement.

## Concepts clés de Microsoft Agent Framework

### Agents

![Agent Framework](../../../translated_images/fr/agent-components.410a06daf87b4fef.webp)

**Créer des agents**

La création d’un agent consiste à définir le service d’inférence (fournisseur de LLM), un
ensemble d’instructions que l’agent IA doit suivre et un `name` attribué.
Installez les dépendances du cours et configurez votre projet Microsoft Foundry
à l’aide du [guide de configuration du cours](../00-course-setup/README.md) avant d’exécuter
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

Agent Framework comprend également deux clients OpenAI. Ils se distinguent par l’API qu’ils
appellent :

• **`OpenAIChatClient`** : utilise l’API Responses, la nouvelle API utilisée dans ce cours pour les agents et les outils.

• **`OpenAIChatCompletionClient`** : utilise l’API Chat Completions, l’ancienne API « envoyer des messages, recevoir un message en retour » encore utilisée par de nombreuses applications existantes.

Dans ce cours, les deux clients se connectent à un déploiement de modèle dans Microsoft Foundry. Vous leur transmettez
`azure_endpoint` et `credential`, à l’aide des valeurs `AZURE_OPENAI_ENDPOINT` et
`AZURE_OPENAI_DEPLOYMENT` du [guide de configuration du cours](../00-course-setup/README.md) :

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]
credential = AzureCliCredential()

responses_agent = OpenAIChatClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="WeatherBot", instructions="You are a helpful weather assistant.")
chat_agent = OpenAIChatCompletionClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Si vous ne savez pas lequel choisir, optez pour `OpenAIChatClient`. La valeur `model` est le
nom de votre déploiement Foundry ; elle suit donc le
[calendrier de retrait des modèles Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
plutôt que celui d’OpenAI.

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

Chaque exécution d’agent peut également être accompagnée d’options permettant de personnaliser des paramètres, comme `max_tokens` utilisé par l’agent, `tools` que l’agent peut appeler, et même `model` lui-même utilisé pour l’agent.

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
l’état de la conversation d’un tour à l’autre. Une exécution sans session ne partage pas son contexte
avec une exécution ultérieure.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Vous pouvez ensuite sérialiser la session pour la stocker et la réutiliser ultérieurement :

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Intergiciel d’agent**

Les agents interagissent avec des outils et des LLM pour accomplir les tâches des utilisateurs. Dans certains cas, nous souhaitons exécuter ou suivre des actions intermédiaires au cours de ces interactions. L’intergiciel d’agent nous permet de le faire grâce à :

*Intergiciel de fonction*

Cet intergiciel nous permet d’exécuter une action entre l’agent et une fonction/un outil qu’il va appeler. Par exemple, il peut servir à consigner l’appel de fonction.

Dans le code ci-dessous, `next` indique si l’intergiciel suivant ou la fonction elle-même doit être appelé.

```python
from collections.abc import Awaitable, Callable

from agent_framework import FunctionInvocationContext


async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # Pre-processing: Log before function execution
    print(f"[Function] Calling {context.function.name}")

    # Continue to next middleware or function execution
    await next()

    # Post-processing: Log after function execution
    print(f"[Function] {context.function.name} completed")
```

*Intergiciel de chat*

Cet intergiciel nous permet d’exécuter ou de consigner une action entre l’agent et les requêtes adressées au LLM.

Il contient des informations importantes, comme `messages` envoyés au service d’IA.

```python
from collections.abc import Awaitable, Callable

from agent_framework import ChatContext


async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # Pre-processing: Log before AI call
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # Continue to next middleware or AI service
    await next()

    # Post-processing: Log when the AI call ends (a failed response also ends the call)
    if context.stream:
        # The caller reads the stream later, so log when it ends
        context.stream_result_hooks.append(lambda _: print("[Chat] AI call finished"))
    else:
        print("[Chat] AI call finished")

```

**Mémoire de l’agent**

Dans la [leçon sur la mémoire des agents](../13-agent-memory/README.md), vous avez vu pourquoi la mémoire est importante :
elle permet à un agent de se souvenir de ce que vous lui avez dit, afin que vous n’ayez pas à vous répéter.
Microsoft Agent Framework vous fournit trois composants de base pour la mémoire, chacun
s’appuyant sur le précédent. Vous n’avez pas besoin de les utiliser tous les trois à la fois. Commencez par les sessions et
ajoutez les autres lorsque votre agent en a besoin.

*Mémoire à court terme avec les sessions*

Une **session** conserve l’historique d’une conversation. Imaginez un bloc-notes que l’agent
garde pendant que vous discutez. Vous avez découvert les sessions dans la section Sessions d’agent ci-dessus :

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Il n’y a rien d’autre à configurer. Agent Framework conserve les messages dans la session
pour vous, à l’aide d’un **fournisseur d’historique** intégré (un composant qui charge et enregistre les messages)
appelé `InMemoryHistoryProvider`. Ce bloc-notes n’existe que pendant l’exécution de votre programme.

*Enregistrer une conversation pour plus tard*

Pour poursuivre une conversation après le redémarrage de votre application, enregistrez la session, puis rechargez-la.
`to_dict()` transforme la session, y compris son historique, en données simples que vous pouvez stocker au format JSON :

```python
import json

from agent_framework import AgentSession

# Save the conversation, for example when the user closes the app.
with open("trip_session.json", "w", encoding="utf-8") as file:
    json.dump(session.to_dict(), file)

# Later, load it and carry on where you left off.
with open("trip_session.json", encoding="utf-8") as file:
    restored_session = AgentSession.from_dict(json.load(file))

response = await agent.run("Where am I going again?", session=restored_session)
print(response.text)
```

L’agent peut répondre « Lisbonne », car la session restaurée contient toujours les messages précédents.
Dans une véritable application, vous conserveriez généralement une session enregistrée par utilisateur dans une base de données plutôt
que dans un fichier local.

*Mémoire à long terme avec les fournisseurs de contexte*

Parfois, un agent doit se souvenir d’un fait d’une conversation à l’autre, par exemple du
siège préféré d’un voyageur. Un **fournisseur de contexte** s’en charge. Il s’agit d’une petite classe dotée de
deux méthodes de rappel qu’Agent Framework appelle à chaque exécution :

• **`before_run`** : s’exécute avant l’appel au modèle. Utilisez-le pour ajouter ce dont l’agent doit se souvenir, par exemple « Ce voyageur préfère un siège côté fenêtre ».

• **`after_run`** : s’exécute après la réponse du modèle. Utilisez-le pour repérer de nouveaux faits qui méritent d’être conservés.

Voici un petit fournisseur qui mémorise un type de préférence :

```python
from agent_framework import ContextProvider


class TravelPreferences(ContextProvider):
    """Remembers seat preferences the traveler mentions."""

    def __init__(self) -> None:
        super().__init__(source_id="travel_preferences")
        self.preferences: set[str] = set()

    async def before_run(self, *, agent, session, context, state) -> None:
        # Tell the model what we already know before it answers.
        if self.preferences:
            context.extend_instructions(
                self.source_id,
                "Traveler preferences: " + ", ".join(sorted(self.preferences)),
            )

    async def after_run(self, *, agent, session, context, state) -> None:
        # Remember a preference if the traveler just mentioned one.
        for message in context.input_messages:
            if "window seat" in message.text.lower():
                self.preferences.add("prefers a window seat")
```

Pour l’utiliser, transmettez le fournisseur à `as_agent()` avec le même `client` que vous avez créé au
début de cette leçon :

```python
agent = client.as_agent(
    name="TravelAgent",
    instructions="You are a friendly travel assistant.",
    context_providers=[TravelPreferences()],
)

await agent.run("I always book a window seat.", session=agent.create_session())

# A brand-new session has no shared history, but the provider still remembers.
response = await agent.run("Which seat should I choose?", session=agent.create_session())
print(response.text)
```

La deuxième exécution démarre une nouvelle session ; elle ne peut donc pas voir la première conversation. L’
agent suggère tout de même un siège côté fenêtre, car `before_run` a ajouté la préférence enregistrée
à ses instructions. Les sessions continuent également de fonctionner comme avant : Agent Framework ajoute automatiquement son
fournisseur d’historique intégré, sauf si vous fournissez le vôtre.

Cet exemple conserve les préférences en mémoire pour tous les utilisateurs, ce qui convient pour apprendre.
Dans une véritable application, vous les enregistreriez par utilisateur dans une base de données. Les services de mémoire prêts à l’emploi se branchent
de la même manière. Par exemple, le package facultatif `agent-framework-mem0` (en préversion
au moment de la rédaction) fournit `Mem0ContextProvider`, qui stocke les souvenirs dans
[Mem0](../13-agent-memory/README.md#mem0).

**Observabilité des agents**

L’observabilité est importante pour créer des systèmes agentiques fiables et faciles à maintenir. MAF s’intègre à OpenTelemetry pour fournir des traces et des mesures et améliorer l’observabilité.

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

MAF propose des workflows constitués d’étapes prédéfinies pour accomplir une tâche et pouvant inclure des agents IA comme composants de ces étapes.

Les workflows sont composés de différents éléments qui permettent de mieux contrôler le flux d’exécution. Ils permettent également l’**orchestration multi-agent** et la **création de points de contrôle** pour enregistrer l’état des workflows.

Les composants de base d’un workflow sont :

**Exécuteurs**

Les exécuteurs reçoivent des messages d’entrée, effectuent les tâches qui leur sont assignées, puis produisent un message de sortie. Cela fait avancer le workflow vers l’accomplissement de la tâche globale. Les exécuteurs peuvent être des agents IA ou une logique personnalisée.

**Arêtes**

Les arêtes servent à définir le flux des messages dans un workflow. Elles peuvent être :

*Arêtes directes* - Connexions simples de un à un entre les exécuteurs :

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*Arêtes conditionnelles* - Activées lorsqu’une condition donnée est remplie. Par exemple, si les chambres d’hôtel ne sont pas disponibles, un exécuteur peut suggérer d’autres options.

*Arêtes de type switch-case* - Acheminent les messages vers différents exécuteurs en fonction de conditions définies. Par exemple, si un client voyageur bénéficie d’un accès prioritaire, ses tâches seront traitées par un autre workflow.

*Arêtes de diffusion* - Envoient un message à plusieurs cibles.

*Arêtes de convergence* - Collectent plusieurs messages provenant de différents exécuteurs et les envoient à une seule cible.

**Événements**

Vérifiez `event.type` sur chaque `WorkflowEvent` pour voir ce qui s’est passé :

- `started` - L’exécution du workflow commence
- `output` - Le workflow produit une sortie dans `event.data`
- `failed` - Le workflow se termine par une erreur
- `executor_invoked` - Un exécuteur commence le traitement
- `executor_completed` - Un exécuteur termine le traitement
- `request_info` - Un exécuteur demande une entrée. Utilisez `event.request_id` pour envoyer la réponse.

## Modèles avancés de MAF

Les sections ci-dessus présentent les concepts clés de Microsoft Agent Framework. À mesure que vous créez des agents plus complexes, voici quelques modèles avancés à envisager :

- **Composition d’intergiciels** : enchaînez plusieurs gestionnaires d’intergiciels (journalisation, authentification, limitation du débit) à l’aide d’intergiciels de fonction et de chat pour contrôler finement le comportement des agents.
- **Points de contrôle de workflow** : utilisez les événements de workflow et la sérialisation pour enregistrer et reprendre les processus d’agent de longue durée.
- **Sélection dynamique d’outils** : combinez la RAG sur les descriptions des outils avec l’enregistrement des outils de MAF pour ne présenter que les outils pertinents pour chaque requête.
- **Transfert entre plusieurs agents** : utilisez les arêtes de workflow et le routage conditionnel pour orchestrer les transferts entre agents spécialisés.

## Héberger des agents LangChain / LangGraph sur Microsoft Foundry

Microsoft Agent Framework est **interopérable avec d’autres frameworks** — vous n’êtes pas limité aux agents écrits avec MAF. Si vous avez déjà un agent créé avec **LangChain** ou **LangGraph**, vous pouvez l’exécuter comme **agent hébergé Microsoft Foundry**, afin que Foundry gère pour vous l’environnement d’exécution, les sessions, la mise à l’échelle, l’identité et les points de terminaison des protocoles, tandis que la logique de votre agent reste dans LangGraph.

Cela se fait avec le package `langchain_azure_ai.agents.hosting`, qui expose un graphe LangGraph compilé via les mêmes protocoles que ceux utilisés par les agents hébergés Foundry.

**1. Installez l’extension d’hébergement :**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

L’extension `hosting` installe les bibliothèques de protocole Foundry : `azure-ai-agentserver-responses` (le point de terminaison `/responses` compatible avec OpenAI) et `azure-ai-agentserver-invocations` (le point de terminaison `/invocations` générique).

**2. Choisissez un protocole d’hébergement :**

| Protocole | Classe d’hôte | Point de terminaison | À utiliser si |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Vous souhaitez une interface de chat compatible avec OpenAI, la diffusion en continu, l’historique des réponses et le suivi des conversations — le choix recommandé par défaut pour les agents conversationnels. |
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

- **Conversations** : les clients poursuivent une conversation en transmettant `previous_response_id` ou un identifiant `conversation`. Si votre graphe est compilé avec un point de contrôle LangGraph, Foundry associe l’état de la conversation au point de contrôle (utilisez un point de contrôle durable en production ; `MemorySaver` convient pour les tests locaux).
- **Intervention humaine** : si votre graphe utilise `interrupt()` de LangGraph, `ResponsesHostServer` expose l’interruption en attente sous la forme d’un élément `function_call` / `mcp_approval_request` Responses, et les clients reprennent avec un `function_call_output` / `mcp_approval_response` correspondant.
- **Déployer sur Foundry** : cet exemple local `ResponsesHostServer` ne constitue pas, à lui seul, un modèle de déploiement Foundry. Pour un déploiement réel, suivez le [guide de démarrage rapide des agents hébergés](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent) actuel, sélectionnez son parcours LangChain/LangGraph et utilisez l’[exemple d’agent hébergé Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) maintenu. Le déploiement nécessite le rôle **Foundry Project Manager** ainsi que des prérequis supplémentaires pour le projet ; examinez le modèle avant de provisionner des ressources.

Une version locale exécutable de cet exemple se trouve dans [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Pour découvrir l’hébergement de LangGraph dans son intégralité, notamment le protocole Invocations, les schémas de requête personnalisés et le dépannage, consultez [Héberger des agents LangGraph en tant qu’agents hébergés Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Exemples de code 

Les exemples de code de Microsoft Agent Framework se trouvent dans ce dépôt, dans les fichiers `xx-python-agent-framework` et `xx-dotnet-agent-framework`.

## D’autres questions sur Microsoft Agent Framework ?

Rejoignez le [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) pour rencontrer d’autres apprenants, participer aux heures de permanence et obtenir des réponses à vos questions sur les agents d’IA.
## Leçon précédente

[Mémoire pour les agents d’IA](../13-agent-memory/README.md)

## Leçon suivante

[Créer des agents utilisant un ordinateur (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->