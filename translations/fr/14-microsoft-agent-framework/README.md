# Découvrir Microsoft Agent Framework

![Agent Framework](../../../translated_images/fr/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Introduction

Cette leçon abordera les sujets suivants :

- Comprendre Microsoft Agent Framework : fonctionnalités clés et valeur ajoutée  
- Explorer les concepts clés de Microsoft Agent Framework
- Modèles avancés de MAF : workflows, intergiciels et mémoire

## Objectifs d’apprentissage

À l’issue de cette leçon, vous saurez comment :

- Créer des agents IA prêts pour la production avec Microsoft Agent Framework
- Appliquer les fonctionnalités essentielles de Microsoft Agent Framework à vos cas d’usage agentiques
- Utiliser des modèles avancés, notamment les workflows, les intergiciels et l’observabilité

## Exemples de code 

Les exemples de code pour [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) se trouvent dans ce dépôt, sous les répertoires `xx-python-agent-framework` et `xx-dotnet-agent-framework` .

## Comprendre Microsoft Agent Framework

![Présentation d’Agent Framework](../../../translated_images/fr/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) est le framework unifié de Microsoft pour créer des agents IA. Il offre la flexibilité nécessaire pour répondre à la grande variété de cas d’usage agentiques rencontrés en production comme en recherche, notamment :

- **Orchestration séquentielle d’agents** dans les scénarios nécessitant des workflows étape par étape.
- **Orchestration concurrente** dans les scénarios où les agents doivent accomplir des tâches simultanément.
- **Orchestration par discussion de groupe** dans les scénarios où les agents peuvent collaborer sur une même tâche.
- **Orchestration avec transfert** dans les scénarios où les agents se transmettent la tâche au fur et à mesure que les sous-tâches sont terminées.
- **Orchestration magnétique** dans les scénarios où un agent gestionnaire crée et modifie une liste de tâches et coordonne les sous-agents pour les accomplir.

Pour déployer des agents IA en production, MAF comprend également des fonctionnalités pour :

- **L’observabilité** grâce à OpenTelemetry, qui permet de suivre chaque action de l’agent IA, y compris les appels d’outils, les étapes d’orchestration, les flux de raisonnement et les performances via les tableaux de bord Microsoft Foundry.
- **La sécurité** en hébergeant les agents directement sur Microsoft Foundry, qui comprend des contrôles de sécurité tels que l’accès basé sur les rôles, la gestion des données privées et la sécurité du contenu intégrée.
- **La durabilité** car les threads et les workflows d’agents peuvent être mis en pause, repris et rétablis après des erreurs, ce qui permet des processus de longue durée.
- **Le contrôle** car les workflows avec intervention humaine sont pris en charge et les tâches peuvent être marquées comme nécessitant une approbation humaine.

Microsoft Agent Framework met également l’accent sur l’interopérabilité en :

- **Étant indépendant du cloud** - Les agents peuvent s’exécuter dans des conteneurs, sur site et sur différents clouds.
- **Étant indépendant du fournisseur** - Les agents peuvent être créés avec le SDK de votre choix, notamment Azure OpenAI et OpenAI
- **En intégrant des normes ouvertes** - Les agents peuvent utiliser des protocoles tels que Agent-to-Agent(A2A) et Model Context Protocol (MCP) pour découvrir et utiliser d’autres agents et outils.
- **En prenant en charge les plug-ins et les connecteurs** - Les connexions peuvent être établies avec des services de données et de mémoire tels que Microsoft Fabric, SharePoint, Pinecone et Qdrant.

Voyons comment ces fonctionnalités s’appliquent à certains concepts fondamentaux de Microsoft Agent Framework.

Exécutez votre code Microsoft Agent Framework localement, déployez-le sur Microsoft Foundry en tant qu’agent hébergé, ou connectez-le à un agent de prompt Foundry. Avec un agent de prompt, Foundry exécute l’orchestration de cet agent ; avec un agent hébergé, votre code gère l’orchestration tandis que Foundry s’occupe de l’hébergement. Consultez [les types d’agents Microsoft en bref dans la leçon 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) pour distinguer le choix de votre framework de ceux de votre environnement d’exécution et de votre hébergement.

## Concepts clés de Microsoft Agent Framework

### Agents

![Agent Framework](../../../translated_images/fr/agent-components.410a06daf87b4fef.webp)

**Création d’agents**

La création d’un agent se fait en définissant le service d’inférence (fournisseur de LLM), un ensemble
d’instructions que l’agent IA doit suivre, ainsi qu’un `name`.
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

Pour un point de terminaison Azure OpenAI autonome, consultez l’ [exemple Azure OpenAI de la leçon 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework comprend également deux clients OpenAI. Leur différence tient à l’
API qu’ils appellent :

• **`OpenAIChatClient`**: Utilise l’API Responses, l’API la plus récente, utilisée dans ce cours pour les agents et les outils.

• **`OpenAIChatCompletionClient`**: Utilise l’API Chat Completions, l’ancienne API « envoyer des messages, recevoir une réponse », encore employée par de nombreuses applications existantes.

Dans ce cours, les deux clients se connectent à un déploiement de modèle dans Microsoft Foundry. Vous leur transmettez
les valeurs `azure_endpoint` et `credential`à l’aide des valeurs `AZURE_OPENAI_ENDPOINT` et
`AZURE_OPENAI_DEPLOYMENT` du [guide de configuration du cours](../00-course-setup/README.md):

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

Pour un point de terminaison Chat Completions compatible avec OpenAI, indiquez son URL de base et le modèle.
Cet [exemple MiniMax](https://platform.minimaxi.com/) nécessite également `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Pour les agents distants utilisant le protocole A2A, consultez l’ [exemple A2A de la leçon 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Exécution des agents**

Utilisez `agent.run()` pour obtenir une réponse complète. Pour recevoir les mises à jour au fur et à mesure de leur arrivée,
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

Chaque exécution d’agent peut également accepter des options permettant de personnaliser des paramètres tels que le `max_tokens` utilisé par l’agent, les `tools` que cet agent est autorisé à appeler, et même le `model` lui-même utilisé pour l’agent.

Cela s’avère utile lorsqu’un modèle ou des outils spécifiques sont requis pour accomplir la tâche d’un utilisateur.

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

Utilisez `agent.create_session()` et transmettez la même session à chaque exécution pour conserver l’état de la conversation d’un tour à l’autre. Une exécution sans session ne partage pas le contexte
avec une exécution ultérieure.
Vous pouvez ensuite sérialiser la session pour la conserver et la réutiliser plus tard :

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Vous pouvez ensuite sérialiser la session pour la conserver et la réutiliser plus tard :

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Intergiciel d’agent**

Les agents interagissent avec des outils et des LLM pour accomplir les tâches des utilisateurs. Dans certains scénarios, nous souhaitons exécuter ou suivre des actions au cours de ces interactions. L’intergiciel d’agent nous permet de le faire grâce aux éléments suivants :

*Intergiciel de fonction*

Cet intergiciel permet d’exécuter une action entre l’agent et un outil de fonction/qu’il va appeler. Par exemple, vous pouvez l’utiliser pour consigner les appels de fonction.

Dans le code ci-dessous, `next` définit si l’intergiciel suivant ou la fonction elle-même doit être appelé.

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

Il contient des informations importantes telles que les `messages` qui sont envoyés au service d’IA.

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

**Mémoire de l’agent**

Dans la [leçon sur la mémoire des agents](../13-agent-memory/README.md), vous avez vu l’importance de la mémoire :
elle permet à un agent de se souvenir de ce que vous lui avez dit, sans que vous ayez à vous répéter.
Microsoft Agent Framework fournit trois briques de base pour la mémoire, chacune
s’appuyant sur la précédente. Vous n’avez pas besoin de les utiliser toutes en même temps. Commencez par les sessions et
ajoutez les autres lorsque votre agent en a besoin.

*Mémoire à court terme avec les sessions*

Une **session** contient l’historique d’une conversation. Voyez-la comme un bloc-notes que l’agent
conserve pendant que vous échangez. Vous avez découvert les sessions dans la section Sessions d’agent ci-dessus :

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Aucune configuration supplémentaire n’est nécessaire. Agent Framework conserve les messages dans la session pour
vous, à l’aide d’un fournisseur d’historique **intégré** (, un composant qui charge et enregistre les messages,)
nommé `InMemoryHistoryProvider`. Ce bloc-notes n’existe que pendant l’exécution de votre programme.

*Enregistrer une conversation pour plus tard*

Pour poursuivre une conversation après le redémarrage de votre application, enregistrez la session puis rechargez-la.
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

L’agent peut répondre « Lisbonne », car la session restaurée contient toujours les messages
précédents. Dans une véritable application, on conserverait généralement une session enregistrée par utilisateur dans une base de données
plutôt que dans un fichier local.

*Mémoire à long terme avec les fournisseurs de contexte*

Parfois, un agent doit se souvenir d’un fait d’une *conversation* à l’autre, comme du siège préféré d’un
voyageur. Un fournisseur de **contexte** s’en charge. Il s’agit d’une petite classe dotée de
deux points d’extension qu’Agent Framework appelle à chaque exécution :

• **`before_run`**: S’exécute avant l’appel au modèle. Utilisez-le pour ajouter ce dont l’agent doit se souvenir, par exemple : « Ce voyageur préfère une place côté hublot ».

• **`after_run`**: S’exécute après la réponse du modèle. Utilisez-le pour repérer les nouveaux faits qui méritent d’être conservés.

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

La deuxième exécution commence par une nouvelle session : elle ne peut donc pas consulter la première conversation. L’agent
suggère tout de même une place côté hublot, car `before_run` a ajouté la préférence enregistrée
à ses instructions. Les sessions continuent également de fonctionner comme avant : Agent Framework ajoute automatiquement son fournisseur d’historique intégré, sauf si vous fournissez le vôtre.
Les sessions continuent également de fonctionner comme avant : Agent Framework ajoute automatiquement son fournisseur d’historique intégré, sauf si vous fournissez le vôtre.

Cet exemple conserve les préférences en mémoire pour tous les utilisateurs, ce qui convient pour l’apprentissage.
Dans une véritable application, vous les enregistreriez par utilisateur dans une base de données. Les services de mémoire prêts à l’emploi s’intègrent
de la même façon. Par exemple, le package facultatif `agent-framework-mem0` permet (une préversion
au moment de la rédaction) de fournir `Mem0ContextProvider`, qui stocke les mémoires dans
[Mem0](../13-agent-memory/README.md#mem0).

**Observabilité des agents**

L’observabilité est essentielle pour créer des systèmes agentiques fiables et faciles à maintenir. MAF s’intègre à OpenTelemetry pour fournir des traces et des mesures et améliorer l’observabilité.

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

MAF propose des workflows constitués d’étapes prédéfinies permettant d’accomplir une tâche et intégrant des agents IA comme composants de ces étapes.

Les workflows sont composés de différents éléments qui offrent un meilleur contrôle du flux. Ils permettent également **l’orchestration multi-agent** et le **point de contrôle** pour enregistrer l’état des workflows.

Les principaux composants d’un workflow sont :

**Exécuteurs**

Les exécuteurs reçoivent des messages d’entrée, effectuent les tâches qui leur sont attribuées, puis produisent un message de sortie. Cela fait progresser le workflow vers l’accomplissement de la tâche globale. Les exécuteurs peuvent être des agents IA ou une logique personnalisée.

**Arêtes**

Les arêtes définissent le flux des messages dans un workflow. Il peut s’agir de :

*Arêtes directes* - Connexions simples, d’un exécuteur à un autre :

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Arêtes conditionnelles* - Activées lorsqu’une condition donnée est remplie. Par exemple, si des chambres d’hôtel ne sont pas disponibles, un exécuteur peut proposer d’autres options.

*Arêtes de type switch-case* - Acheminent les messages vers différents exécuteurs selon des conditions définies. Par exemple, si un client voyageur dispose d’un accès prioritaire, ses tâches peuvent être traitées par un autre workflow.

*Arêtes de diffusion* - Envoient un message à plusieurs destinataires.

*Arêtes de rassemblement* - Collectent plusieurs messages provenant de différents exécuteurs et les envoient à un seul destinataire.

**Événements**

Pour améliorer l’observabilité des workflows, MAF fournit des événements d’exécution intégrés, notamment :

- `WorkflowStartedEvent`  - Le workflow démarre
- `WorkflowOutputEvent` - Le workflow produit un résultat
- `WorkflowErrorEvent` - Le workflow rencontre une erreur
- `ExecutorInvokeEvent`  - L’exécuteur commence le traitement
- `ExecutorCompleteEvent`  - L’exécuteur termine le traitement
- `RequestInfoEvent` - Une requête est émise

## Modèles avancés de MAF

Les sections ci-dessus présentent les concepts clés de Microsoft Agent Framework. À mesure que vous créez des agents plus complexes, voici quelques modèles avancés à envisager :

- **Composition d’intergiciels**: Enchaînez plusieurs gestionnaires d’intergiciel (journalisation, authentification, limitation du débit) à l’aide des intergiciels de fonction et de chat pour contrôler finement le comportement des agents.
- **Points de contrôle de workflow**: Utilisez les événements de workflow et la sérialisation pour enregistrer et reprendre les processus d’agents de longue durée.
- **Sélection dynamique d’outils**: Combinez la RAG sur les descriptions d’outils avec l’enregistrement des outils de MAF pour ne présenter que les outils pertinents pour chaque requête.
- **Transfert entre agents**: Utilisez les arêtes de workflow et le routage conditionnel pour orchestrer les transferts entre agents spécialisés.

## Hébergement d’agents LangChain / et LangGraph sur Microsoft Foundry

Microsoft Agent Framework est **interopérable avec les frameworks** — vous n’êtes pas limité aux agents écrits avec MAF. Si vous avez déjà créé un agent avec **LangChain** ou **LangGraph**, vous pouvez l’exécuter en tant qu’ **agent hébergé Microsoft Foundry** afin que Foundry gère pour vous l’environnement d’exécution, les sessions, la mise à l’échelle, l’identité et les points de terminaison de protocole, tandis que la logique de votre agent reste dans LangGraph.

Cela se fait avec le `langchain_azure_ai.agents.hosting` package, qui expose un graphe LangGraph compilé via les mêmes protocoles que ceux utilisés par les agents hébergés Foundry.

**1. Installer l’extension d’hébergement:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

L’ `hosting` extension installe les bibliothèques de protocole Foundry : `azure-ai-agentserver-responses` (compatible avec OpenAI `/responses` point de terminaison) et `azure-ai-agentserver-invocations` (générique `/invocations` point de terminaison).

**2. Choisir un protocole d’hébergement:**

| Protocole | Classe d’hébergement | Point de terminaison | À utiliser lorsque |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Vous souhaitez bénéficier d’un chat compatible avec OpenAI, du streaming, de l’historique des réponses et du suivi des conversations — le choix par défaut recommandé pour les agents conversationnels. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Vous avez besoin d’une structure JSON personnalisée, d’un point de terminaison de type webhook ou d’un traitement non conversationnel. |

Comme l’ **API Responses est l’API principale pour le développement d’agents dans Foundry**, commencez par `ResponsesHostServer` pour la plupart des agents.

**3. Configurer les variables d’environnement** (`az login` d’abord afin que `DefaultAzureCredential` puisse s’authentifier):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Lorsque l’agent s’exécute ensuite en tant qu’agent hébergé dans Foundry, la plateforme injecte `FOUNDRY_PROJECT_ENDPOINT` automatiquement.

**4. Exposer un agent LangGraph via le protocole Responses:**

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

**Comportements clés:**

- **Conversations**: Les clients poursuivent une conversation en transmettant `previous_response_id` ou un `conversation` ID. Si votre graphe est compilé avec un mécanisme de point de contrôle LangGraph, Foundry associe l’état de la conversation au point de contrôle (utilisez un mécanisme de point de contrôle durable en production ; `MemorySaver` convient aux tests locaux).
- **Humain dans la boucle**: Si votre graphe utilise LangGraph `interrupt()`, `ResponsesHostServer` expose l’interruption en attente sous la forme d’un élément Responses `function_call` / `mcp_approval_request` et les clients reprennent avec un `function_call_output` / `mcp_approval_response`.
- **Déployer sur Foundry**: Cet `ResponsesHostServer` exemple n’est pas, à lui seul, un modèle de déploiement Foundry. Pour un déploiement réel, suivez le guide de démarrage rapide actuel des [agents hébergés](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), sélectionnez le parcours LangChain/LangGraph et utilisez l’exemple maintenu des [agents hébergés Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Le déploiement nécessite le rôle **Foundry Project Manager** et des prérequis de projet supplémentaires ; consultez le modèle avant de provisionner des ressources.

Une version exécutable localement de cet exemple se trouve dans [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Pour le guide complet d’hébergement LangGraph, y compris le protocole Invocations, les schémas de requête personnalisés et le dépannage, consultez [Héberger des agents LangGraph en tant qu’agents hébergés Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Exemples de code 

Les exemples de code pour Microsoft Agent Framework se trouvent dans ce dépôt, sous `xx-python-agent-framework` et `xx-dotnet-agent-framework` fichiers.

## Vous avez d’autres questions sur Microsoft Agent Framework ?

Rejoignez le [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) pour rencontrer d’autres personnes en apprentissage, participer aux heures de permanence et obtenir des réponses à vos questions sur les agents d’IA.
## Leçon précédente

[Mémoire pour les agents d’IA](../13-agent-memory/README.md)

## Leçon suivante

[Création d’agents utilisant l’ordinateur (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->