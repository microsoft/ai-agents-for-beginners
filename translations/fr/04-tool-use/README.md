[![Comment concevoir de bons agents d’IA](../../../translated_images/fr/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Cliquez sur l’image ci-dessus pour voir la vidéo de cette leçon)_

# Modèle de conception avec utilisation d’outils

Les outils sont intéressants, car ils permettent aux agents d’IA de disposer d’un éventail plus large de capacités. Au lieu de n’avoir qu’un ensemble limité d’actions à sa disposition, l’agent peut en effectuer une grande variété dès qu’on lui ajoute un outil. Dans ce chapitre, nous allons examiner le modèle de conception avec utilisation d’outils, qui décrit comment les agents d’IA peuvent utiliser des outils spécifiques pour atteindre leurs objectifs.

## Introduction

Dans cette leçon, nous chercherons à répondre aux questions suivantes :

- Qu’est-ce que le modèle de conception avec utilisation d’outils ?
- Quels sont les cas d’utilisation auxquels il peut s’appliquer ?
- Quels sont les éléments/et les blocs de construction nécessaires à la mise en œuvre du modèle de conception ?
- Quelles sont les considérations particulières à prendre en compte pour utiliser le modèle de conception avec utilisation d’outils afin de créer des agents d’IA dignes de confiance ?

## Objectifs d’apprentissage

À la fin de cette leçon, vous serez en mesure de :

- Définir le modèle de conception avec utilisation d’outils et son objectif.
- Identifier les cas d’utilisation auxquels le modèle de conception avec utilisation d’outils s’applique.
- Comprendre les éléments clés nécessaires à la mise en œuvre du modèle de conception.
- Reconnaître les considérations permettant de garantir la fiabilité des agents d’IA qui utilisent ce modèle de conception.

## Qu’est-ce que le modèle de conception avec utilisation d’outils ?

Le **modèle de conception avec utilisation d’outils** vise à donner aux LLM la capacité d’interagir avec des outils externes pour atteindre des objectifs précis. Les outils sont des codes qu’un agent peut exécuter pour effectuer des actions. Un outil peut être une simple fonction, comme une calculatrice, ou un appel d’API à un service tiers, par exemple pour consulter le cours d’une action ou les prévisions météorologiques. Dans le contexte des agents d’IA, les outils sont conçus pour être exécutés par les agents en réponse à des **appels de fonction générés par le modèle**.

## Quels sont les cas d’utilisation auxquels il peut s’appliquer ?

Les agents d’IA peuvent s’appuyer sur des outils pour accomplir des tâches complexes, récupérer des informations ou prendre des décisions. Le modèle de conception avec utilisation d’outils est souvent utilisé dans des situations nécessitant une interaction dynamique avec des systèmes externes, tels que des bases de données, des services web ou des interpréteurs de code. Cette capacité est utile dans de nombreux cas d’utilisation, notamment :

- **Récupération dynamique d’informations:** Les agents peuvent interroger des API externes ou des bases de données pour récupérer des données à jour (par exemple, interroger une base de données SQLite pour analyser des données, récupérer les cours des actions ou des informations météorologiques).
- **Exécution et interprétation de code:** Les agents peuvent exécuter du code ou des scripts pour résoudre des problèmes mathématiques, générer des rapports ou effectuer des simulations.
- **Automatisation des workflows:** Automatiser des workflows répétitifs ou comportant plusieurs étapes en intégrant des outils tels que des planificateurs de tâches, des services de messagerie ou des pipelines de données.
- **Assistance clientèle:** Les agents peuvent interagir avec des systèmes CRM, des plateformes de gestion des tickets ou des bases de connaissances pour répondre aux demandes des utilisateurs.
- **Création et modification de contenu:** Les agents peuvent s’appuyer sur des outils tels que des correcteurs grammaticaux, des outils de résumé de texte ou des évaluateurs de sécurité du contenu pour faciliter les tâches de création de contenu.

## Quels sont les éléments/et les blocs de construction nécessaires à la mise en œuvre du modèle de conception avec utilisation d’outils ?

Ces blocs de construction permettent à l’agent d’IA d’effectuer un large éventail de tâches. Examinons les éléments clés nécessaires à la mise en œuvre du modèle de conception avec utilisation d’outils :

- **Schémas de fonctions/et d’outils**: Définitions détaillées des outils disponibles, comprenant le nom de la fonction, son objectif, les paramètres requis et les résultats attendus. Ces schémas permettent au LLM de comprendre quels outils sont disponibles et comment formuler des requêtes valides.

- **Logique d’exécution des fonctions**: Détermine comment et quand les outils sont appelés en fonction de l’intention de l’utilisateur et du contexte de la conversation. Cela peut inclure des modules de planification, des mécanismes de routage ou des flux conditionnels qui déterminent dynamiquement l’utilisation des outils.

- **Système de gestion des messages**: Composants qui gèrent le flux de la conversation entre les entrées de l’utilisateur, les réponses du LLM, les appels d’outils et les résultats des outils.

- **Cadre d’intégration des outils**: Infrastructure qui connecte l’agent à différents outils, qu’il s’agisse de simples fonctions ou de services externes complexes.

- **Gestion des erreurs et validation**: Mécanismes permettant de gérer les échecs d’exécution des outils, de valider les paramètres et de traiter les réponses inattendues.

- **Gestion de l’état**: Suit le contexte de la conversation, les interactions précédentes avec les outils et les données persistantes afin d’assurer la cohérence des interactions sur plusieurs tours.

Ensuite, examinons les appels de fonctions/et d’outils plus en détail.
 
### Appels de fonctions/et d’outils

Les appels de fonctions constituent le principal moyen de permettre aux grands modèles de langage (LLM) d’interagir avec des outils. Vous verrez souvent les termes « fonction » et « outil » employés de manière interchangeable, car les « fonctions » (blocs de code réutilisables) sont les « outils » dont les agents se servent pour accomplir des tâches. Pour qu’un code de fonction soit appelé, un LLM doit comparer la demande de l’utilisateur à la description de la fonction. Pour cela, un schéma contenant les descriptions de toutes les fonctions disponibles est transmis au LLM. Celui-ci sélectionne alors la fonction la plus adaptée à la tâche et renvoie son nom et ses arguments. La fonction sélectionnée est appelée, sa réponse est transmise au LLM, qui s’appuie sur ces informations pour répondre à la demande de l’utilisateur.

Pour implémenter les appels de fonctions pour des agents, les développeurs ont besoin de :

1. Un modèle LLM qui prend en charge les appels de fonctions
2. Un schéma contenant les descriptions des fonctions
3. Le code de chaque fonction décrite

Prenons l’exemple de la récupération de l’heure actuelle dans une ville pour illustrer cela :

1. **Initialiser un LLM qui prend en charge les appels de fonctions:**

    Les appels de fonctions ne sont pas pris en charge par tous les modèles ; il est donc important de vérifier que le LLM que vous utilisez les prend en charge.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> prend en charge les appels de fonctions. Nous pouvons commencer par initialiser le client OpenAI avec Azure OpenAI **Responses API** (le point de terminaison stable `/openai/v1/` — aucun `api_version` requis). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Créer un schéma de fonction**:

    Nous allons ensuite définir un schéma JSON contenant le nom de la fonction, une description de son rôle, ainsi que les noms et les descriptions de ses paramètres.
    Nous transmettrons ensuite ce schéma au client créé précédemment, avec la demande de l’utilisateur visant à connaître l’heure à San Francisco. Il est important de noter qu’un **appel d’outil** est renvoyé, **et non** la réponse finale à la question. Comme indiqué précédemment, le LLM renvoie le nom de la fonction qu’il a sélectionnée pour la tâche, ainsi que les arguments qui lui seront transmis.

    ```python
    # Function description for the model to read (Responses API flat tool format)
    tools = [
        {
            "type": "function",
            "name": "get_current_time",
            "description": "Get the current time in a given location",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "The city name, e.g. San Francisco",
                    },
                },
                "required": ["location"],
            },
        }
    ]
    ```
   
    ```python
  
    # Initial user message
    messages = [{"role": "user", "content": "What's the current time in San Francisco"}]

    # First API call: Ask the model to use the function
    response = client.responses.create(
        model=deployment_name,
        input=messages,
        tools=tools,
        tool_choice="auto",
        store=False,
    )

    # The Responses API returns tool calls as function_call items in response.output.
    # Append them to the conversation so the model has full context on the next turn.
    messages += response.output

    print("Model's response:")
    print(response.output)
  
    ```

    ```bash
    Model's response:
    [ResponseFunctionToolCall(arguments='{"location":"San Francisco"}', call_id='call_pOsKdUlqvdyttYB67MOj434b', name='get_current_time', type='function_call')]
    ```
  
1. **Le code de fonction nécessaire à l’exécution de la tâche:**

    Maintenant que le LLM a choisi la fonction à exécuter, il faut implémenter et exécuter le code qui accomplit la tâche.
    Nous pouvons implémenter en Python le code permettant d’obtenir l’heure actuelle. Nous devons également écrire le code qui extrait le nom et les arguments de response_message pour obtenir le résultat final.

    ```python
      def get_current_time(location):
        """Get the current time for a given location"""
        print(f"get_current_time called with location: {location}")  
        location_lower = location.lower()
        
        for key, timezone in TIMEZONE_DATA.items():
            if key in location_lower:
                print(f"Timezone found for {key}")  
                current_time = datetime.now(ZoneInfo(timezone)).strftime("%I:%M %p")
                return json.dumps({
                    "location": location,
                    "current_time": current_time
                })
      
        print(f"No timezone data found for {location_lower}")  
        return json.dumps({"location": location, "current_time": "unknown"})
    ```

     ```python
    # Handle function calls
    tool_calls = [item for item in response.output if item.type == "function_call"]
    if tool_calls:
        for tool_call in tool_calls:
            if tool_call.name == "get_current_time":

                function_args = json.loads(tool_call.arguments)

                time_response = get_current_time(
                    location=function_args.get("location")
                )

                # Return the tool result as a function_call_output item
                messages.append({
                    "type": "function_call_output",
                    "call_id": tool_call.call_id,
                    "output": time_response,
                })
    else:
        print("No tool calls were made by the model.")

    # Second API call: Get the final response from the model
    final_response = client.responses.create(
        model=deployment_name,
        input=messages,
        tools=tools,
        store=False,
    )

    return final_response.output_text
     ```

     ```bash
      get_current_time called with location: San Francisco
      Timezone found for san francisco
      The current time in San Francisco is 09:24 AM.
     ```

Les appels de fonctions sont au cœur de la plupart des modèles de conception utilisant des outils par des agents, voire de tous. Cependant, leur mise en œuvre à partir de zéro peut parfois s’avérer difficile.
Comme nous l’avons appris dans la [leçon 2](../../../02-explore-agentic-frameworks) les frameworks agentiques fournissent des blocs de construction préétablis pour mettre en œuvre l’utilisation d’outils.
 
## Exemples d’utilisation d’outils avec des frameworks agentiques

Voici quelques exemples de mise en œuvre du modèle de conception avec utilisation d’outils à l’aide de différents frameworks agentiques :

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> est un framework d’IA open source destiné à la création d’agents d’IA. Il simplifie l’utilisation des appels de fonctions en permettant de définir des outils sous forme de fonctions Python avec le `@tool` décorateur. Le framework gère les échanges entre le modèle et votre code. Il donne également accès à des outils prédéfinis, tels que File Search et Code Interpreter, grâce à `FoundryChatClient`.

Le diagramme suivant illustre le processus d’appel de fonctions avec Microsoft Agent Framework :

![appel de fonctions](../../../translated_images/fr/functioncalling-diagram.a84006fc287f6014.webp)

Dans Microsoft Agent Framework, les outils sont définis sous forme de fonctions décorées. Nous pouvons convertir la `get_current_time` fonction présentée précédemment en outil à l’aide du `@tool` décorateur. Le framework sérialise automatiquement la fonction et ses paramètres, puis crée le schéma à transmettre au LLM.

```python
import os
from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

@tool(approval_mode="never_require")
def get_current_time(location: str) -> str:
    """Get the current time for a given location"""
    ...

# Create the client
provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Create an agent and run with the tool
agent = provider.as_agent(name="TimeAgent", instructions="Use available tools to answer questions.", tools=get_current_time)
response = await agent.run("What time is it?")
```

#### Outils provenant d’un serveur MCP

Les outils ne sont pas nécessairement des fonctions écrites dans votre propre code. Un serveur qui utilise le protocole Model Context Protocol (MCP, présenté dans la [leçon 11](../11-agentic-protocols/README.md)) publie ses outils avec leurs schémas, et le framework peut les charger de la même manière qu’il sérialise une fonction décorée. `MCPStreamableHTTPTool` se connecte à un tel serveur par HTTP, lit les schémas des outils et les propose au modèle aux côtés des outils locaux.

L’exemple ci-dessous utilise le serveur de recherche web hébergé par <a href="https://keenable.ai" target="_blank">Keenable</a>. Il est gratuit et peut être utilisé sans compte ni clé d’API (les requêtes sont limitées par adresse IP), les seuls identifiants dont vous avez besoin sont donc ceux de votre modèle. Comme pour tout outil distant, les requêtes rédigées par le modèle sont envoyées à ce serveur.

```python
from agent_framework import MCPStreamableHTTPTool

web_search = MCPStreamableHTTPTool(
    name="Keenable web search",
    url="https://api.keenable.ai/mcp",
)

# Connecting loads the server's tool schemas; the agent decides when to call them
async with web_search:
    agent = provider.as_agent(
        name="ResearchAgent",
        instructions="Use available tools to answer questions.",
        tools=[web_search],
    )
    response = await agent.run("What is new in the latest Python release?")
    print(response.text)
```

Le serveur publie deux outils, `search_web_pages` et `fetch_page_content`. Lorsque la réponse à une question nécessite des informations à jour, le modèle appelle `search_web_pages`, récupère des titres, des URL et des extraits de texte, puis rédige sa réponse à partir de ces éléments, selon le même processus que dans l’ `get_current_time` exemple ci-dessus.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) est un service géré, et non un second framework d’agents. L’emplacement d’exécution d’un outil est important : Foundry exécute les outils hébergés, tels que Code Interpreter, tandis que votre application doit exécuter les appels de fonctions personnalisées et en renvoyer le résultat. Une conversation peut conserver l’historique d’un tour à l’autre ; l’API classique/run des threads n’est pas nécessaire.

Imaginez un analyste commercial chez Contoso. Une fonction locale pourrait récupérer des chiffres de vente autorisés. Un outil hébergé pourrait ensuite analyser ces chiffres sans exécuter de code généré par le modèle sur le poste de travail de l’analyste.

![Le service agentique en action](../../../translated_images/fr/agent-service-in-action.34fb465c9a84659e.webp)

L’exemple suivant isole l’étape d’analyse à l’aide de chiffres synthétiques. Il appelle directement l’API Responses du projet, sans créer d’agent persistant. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) nécessite un modèle et une région pris en charge, et peut entraîner des frais distincts pour le conteneur. Il n’est **pas** nécessaire pour le notebook de cette leçon.

```python
import os

from azure.ai.projects import AIProjectClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
credential = AzureCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID") or "")
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    with project.get_openai_client() as client:
        response = client.responses.create(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            tools=[{"type": "code_interpreter", "container": {"type": "auto"}}],
            input="Use Python to calculate the mean of these quarterly sales figures: 120, 135, 128, 157.",
        )
        print(response.output_text)
```

## Quelles sont les considérations particulières à prendre en compte pour utiliser le modèle de conception avec utilisation d’outils afin de créer des agents d’IA dignes de confiance ?

La sécurité est une préoccupation fréquente concernant le SQL généré dynamiquement par les LLM, notamment en raison du risque d’injection SQL ou d’actions malveillantes telles que la suppression ou la falsification de données dans la base de données. Ces préoccupations sont légitimes, mais il est possible de les atténuer efficacement en configurant correctement les autorisations d’accès à la base de données. Pour la plupart des bases de données, cela consiste à configurer la base en lecture seule. Pour les services de base de données tels que PostgreSQL ou Azure SQL, l’application doit se voir attribuer un rôle (SELECT) en lecture seule.

L’exécution de l’application dans un environnement sécurisé renforce encore la protection. Dans les entreprises, les données sont généralement extraites des systèmes opérationnels, puis transformées dans une base de données ou un entrepôt de données en lecture seule doté d’un schéma convivial. Cette approche garantit la sécurité des données, optimise leurs performances et leur accessibilité, et limite l’accès de l’application à un accès en lecture seule.

## Exemples de code

Effectuez la configuration du [notebook Foundry](../00-course-setup/README.md#verify-your-setup). Le notebook Python utilise des fonctions d’outils locales ; il n’a pas besoin de serveur d’outils distant ni de clé d’API de modèle.

- Python : [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET : [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Vous avez d’autres questions sur les modèles de conception avec utilisation d’outils ?

Rejoignez le [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) pour rencontrer d’autres apprenants, participer aux permanences et obtenir des réponses à vos questions sur les agents d’IA.

## Ressources supplémentaires

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Atelier Azure AI Agents Service</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Atelier multi-agent Contoso Creative Writer</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Présentation de Microsoft Agent Framework</a>

## Test de vérification rapide de cet agent (Facultatif)

Après avoir appris à déployer des agents dans la [leçon 16](../16-deploying-scalable-agents/README.md), vous pouvez effectuer un test de vérification rapide de l’agent de cette leçon : `TravelToolAgent` (continue-t-il d’appeler ses outils et de répondre ?) avec [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Consultez [`tests/README.md`](../tests/README.md) pour savoir comment l’exécuter.

## Leçon précédente

[Comprendre les modèles de conception agentique](../03-agentic-design-patterns/README.md)

## Leçon suivante

[RAG agentique](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->