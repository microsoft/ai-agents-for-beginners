# Création d’applications multi-agents avec le workflow Microsoft Agent Framework

Ce tutoriel vous guidera dans la compréhension et la création d’applications multi-agents à l’aide de Microsoft Agent Framework. Nous explorerons les concepts fondamentaux des systèmes multi-agents, nous examinerons l’architecture du composant Workflow du framework et nous parcourrons des exemples pratiques en Python et en .NET pour différents modèles de workflow.

### Prérequis Microsoft Foundry pour le workflow conditionnel

Le workflow conditionnel de la leçon 8 nécessite un projet Foundry avec un déploiement prenant en charge l’API Responses, les sorties structurées et les outils intégrés de l’exemple. Il nécessite également une ressource payante **Grounding with Bing Search** connectée au projet. L’identité connectée doit avoir le rôle **Foundry User** sur le projet et l’autorisation d’utiliser la connexion Bing. Demandez à un administrateur de projet ayant le rôle **Foundry Project Manager** de créer ou de modifier la connexion. Suivez [Configuration du cours](../../../00-course-setup/README.md) pour la connexion à Azure et la configuration de la connexion.

## 1\. Comprendre les systèmes multi-agents

Un agent IA est un système qui va au-delà des capacités d’un grand modèle de langage (LLM) standard. Il peut percevoir son environnement, prendre des décisions et agir pour atteindre des objectifs précis. Un système multi-agents implique la collaboration de plusieurs de ces agents pour résoudre un problème qu’un agent seul aurait du mal, voire serait incapable, de gérer.

### Scénarios d’application courants

  * **Résolution de problèmes complexes** : décomposer une tâche importante (par exemple, la planification d’un événement à l’échelle de l’entreprise) en sous-tâches plus petites gérées par des agents spécialisés (par exemple, un agent chargé du budget, un agent chargé de la logistique et un agent chargé du marketing).
  * **Assistants virtuels** : un agent assistant principal délègue des tâches telles que la planification, la recherche et les réservations à d’autres agents spécialisés.
  * **Création automatisée de contenu** : un workflow dans lequel un agent rédige le contenu, un autre vérifie son exactitude et son ton, et un troisième le publie.

### Modèles multi-agents

Les systèmes multi-agents peuvent être organisés selon plusieurs modèles qui déterminent leur mode d’interaction :

  * **Séquentiel** : les agents travaillent dans un ordre prédéfini, comme sur une chaîne de montage. La sortie d’un agent devient l’entrée du suivant.
  * **Concurrent** : les agents travaillent en parallèle sur différentes parties d’une tâche, puis leurs résultats sont agrégés à la fin.
  * **Conditionnel** : le workflow suit différents chemins en fonction de la sortie d’un agent, à la manière d’une instruction if-then-else.

## 2\. Architecture du workflow Microsoft Agent Framework

Le système de workflow d’Agent Framework est un moteur d’orchestration avancé conçu pour gérer les interactions complexes entre plusieurs agents. Il repose sur une architecture basée sur un graphe qui utilise un [modèle d’exécution de style Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf), dans lequel le traitement s’effectue par étapes synchronisées appelées « supersteps ».

### Composants principaux

L’architecture se compose de trois éléments principaux :

1.  **Exécuteurs** : ce sont les unités de traitement fondamentales. Dans nos exemples, un `Agent` est un type d’exécuteur. Chaque exécuteur peut avoir plusieurs gestionnaires de messages, qui sont automatiquement appelés selon le type de message reçu.
2.  **Arêtes** : elles définissent le chemin que suivent les messages entre les exécuteurs. Les arêtes peuvent avoir des conditions, ce qui permet le routage dynamique des informations dans le graphe du workflow.
3.  **Workflow** : ce composant orchestre l’ensemble du processus en gérant les exécuteurs, les arêtes et le déroulement global de l’exécution. Il veille à ce que les messages soient traités dans le bon ordre et diffuse des événements pour faciliter l’observabilité.

*Schéma illustrant les composants principaux du système de workflow.*

Cette structure permet de créer des applications robustes et évolutives à l’aide de modèles fondamentaux tels que les chaînes séquentielles, la distribution et l’agrégation pour le traitement parallèle, et la logique switch-case pour les flux conditionnels.

## 3\. Exemples pratiques et analyse du code

Explorons maintenant comment implémenter différents modèles de workflow à l’aide du framework. Nous examinerons le code Python et .NET pour chaque exemple.

### Cas 1 : workflow séquentiel de base

Il s’agit du modèle le plus simple, dans lequel la sortie d’un agent est transmise directement à un autre. Notre scénario concerne un agent `FrontDesk` d’hôtel qui formule une recommandation de voyage, ensuite examinée par un agent `Concierge`.

*Schéma du workflow de base FrontDesk -\> Concierge.*

#### Contexte du scénario

Un voyageur demande une recommandation à Paris.

1.  L’agent `FrontDesk`, conçu pour être concis, suggère de visiter le musée du Louvre.
2.  L’agent `Concierge`, qui privilégie les expériences authentiques, reçoit cette suggestion. Il examine la recommandation et formule un commentaire, en suggérant une option plus locale et moins touristique.

#### Analyse de l’implémentation Python

Dans l’exemple Python, nous commençons par définir et créer les deux agents, chacun doté d’instructions spécifiques.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

# Define agent roles and instructions
REVIEWER_NAME = "Concierge"
REVIEWER_INSTRUCTIONS = """
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...
    """

FRONTDESK_NAME = "FrontDesk"
FRONTDESK_INSTRUCTIONS = """
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...
    """

# Create agent instances
reviewer_agent = chat_client.as_agent(
    instructions=(REVIEWER_INSTRUCTIONS),
    name=REVIEWER_NAME,
)

front_desk_agent = chat_client.as_agent(
    instructions=(FRONTDESK_INSTRUCTIONS),
    name=FRONTDESK_NAME,
)
```

Ensuite, `WorkflowBuilder` sert à construire le graphe. `front_desk_agent` est défini comme point de départ, et une arête est créée pour relier sa sortie à `reviewer_agent`.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
```

Enfin, le workflow est exécuté avec l’invite initiale de l’utilisateur.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### Analyse de l’implémentation .NET (C\#)

L’implémentation .NET suit une logique très similaire. Tout d’abord, des constantes sont définies pour les noms et les instructions des agents.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

Les agents .NET partagent un client Responses adossé à un modèle issu du projet Microsoft Foundry. `WorkflowBuilder` achemine la recommandation de la réception vers l’agent chargé de l’examiner.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

// Create AIAgent instances
var chatClient = project.ProjectOpenAIClient.GetProjectResponsesClientForModel(deployment).AsIChatClient(deployment);
AIAgent reviewerAgent = chatClient.AsAIAgent(
    name:ReviewerAgentName,instructions:ReviewerAgentInstructions);
AIAgent frontDeskAgent = chatClient.AsAIAgent(
    name:FrontDeskAgentName,instructions:FrontDeskAgentInstructions);

// Build the workflow
var workflow = new WorkflowBuilder(frontDeskAgent)
            .AddEdge(frontDeskAgent, reviewerAgent)
            .Build();
```

Le workflow est ensuite exécuté avec le message de l’utilisateur, et les résultats sont transmis en continu.

### Cas 2 : workflow séquentiel à plusieurs étapes

Ce modèle étend la séquence de base en y ajoutant des agents. Il est idéal pour les processus qui nécessitent plusieurs étapes d’amélioration ou de transformation.

#### Contexte du scénario

Un utilisateur fournit une image d’un salon et demande un devis pour des meubles.

1.  **Sales-Agent** : identifie les meubles présents sur l’image et en établit la liste.
2.  **Price-Agent** : prend la liste des meubles et fournit une ventilation détaillée des prix, avec des options économiques, intermédiaires et haut de gamme.
3.  **Quote-Agent** : reçoit la liste tarifée et la met en forme sous la forme d’un devis officiel en Markdown.

*Schéma du workflow Sales -\> Price -\> Quote.*

#### Analyse de l’implémentation Python

Trois agents sont définis, chacun ayant un rôle spécialisé. Le workflow est construit à l’aide de `add_edge` pour créer une chaîne : `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

L’entrée est un `ChatMessage` qui comprend à la fois du texte et l’URI de l’image. Le framework se charge de transmettre la sortie de chaque agent au suivant dans la séquence, jusqu’à la génération du devis final.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# The user message contains both text and an image
message = ChatMessage(
        role=Role.USER,
        contents=[
            TextContent(text="Please find the relevant furniture..."),
            DataContent(uri=image_uri, media_type="image/png")
        ]
)

# Run the workflow
events = await workflow.run(message)
```

#### Analyse de l’implémentation .NET (C\#)

L’exemple .NET reprend la version Python. Trois agents (`salesAgent`, `priceAgent`, `quoteAgent`) sont créés. `WorkflowBuilder` les relie de manière séquentielle.

```csharp
// 02.dotnet-agent-framework-workflow-ghmodel-sequential.ipynb

// Create agent instances
AIAgent salesAgent = chatClient.AsAIAgent(name: SalesAgentName, instructions: SalesAgentInstructions);
AIAgent priceAgent = chatClient.AsAIAgent(name: PriceAgentName, instructions: PriceAgentInstructions);
AIAgent quoteAgent = chatClient.AsAIAgent(name: QuoteAgentName, instructions: QuoteAgentInstructions);

// Build the workflow by adding edges sequentially
var workflow = new WorkflowBuilder(salesAgent)
            .AddEdge(salesAgent, priceAgent)
            .AddEdge(priceAgent, quoteAgent)
            .Build();
```

Le message de l’utilisateur est construit à partir des données de l’image (sous forme d’octets) et de l’invite textuelle. La méthode `InProcessExecution.RunStreamingAsync` lance le workflow, et la sortie finale est récupérée à partir du flux.

### Cas 3 : workflow concurrent

Ce modèle est utilisé lorsque des tâches peuvent être exécutées simultanément afin de gagner du temps. Il comprend une « distribution » vers plusieurs agents et une « agrégation » de leurs résultats.

#### Contexte du scénario

Un utilisateur demande de planifier un voyage à Seattle.

1.  **Dispatcher (distribution)** : la demande de l’utilisateur est envoyée simultanément à deux agents.
2.  **Researcher-Agent** : recherche les attractions, les conditions météorologiques et les principaux éléments à prendre en compte pour un voyage à Seattle en décembre.
3.  **Plan-Agent** : crée indépendamment un itinéraire de voyage détaillé, jour par jour.
4.  **Aggregator (agrégation)** : les sorties du chercheur et du planificateur sont recueillies et présentées ensemble comme résultat final.

*Schéma du workflow concurrent du chercheur et du planificateur.*

#### Analyse de l’implémentation Python

Le notebook utilise un exécuteur `InputDispatcher` pour envoyer la même demande aux deux agents. `WorkflowBuilder` distribue ensuite ce message et désigne les deux agents comme exécuteurs de sortie :

```python
# 03.python-agent-framework-workflow-ghmodel-concurrent.ipynb

class InputDispatcher(Executor):
    @handler
    async def forward(self, text: str, ctx: WorkflowContext[str]) -> None:
        await ctx.send_message(text)

dispatcher = InputDispatcher(id="dispatcher")
agents = [research_agent, plan_agent]
workflow = (
    WorkflowBuilder(start_executor=dispatcher, output_executors=agents)
    .add_fan_out_edges(dispatcher, agents)
    .build()
)
```

Les deux agents reçoivent indépendamment la demande d’origine. Le planificateur crée un itinéraire à partir de cette demande ; il ne peut pas utiliser la réponse du chercheur dans ce graphe. Diffusez les événements de sortie du workflow afin d’identifier chaque réponse à l’aide de son `event.executor_id` ; l’ordre de fin peut varier, ne tirez donc aucune conclusion de la position de la réponse.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Si le planificateur doit utiliser les conclusions du chercheur, utilisez une arête séquentielle au lieu d’une distribution :

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Le graphe séquentiel transmet la sortie du chercheur au planificateur avant que celui-ci ne s’exécute. Consultez [l’exemple de workflow séquentiel](#case-2-multi-step-sequential-workflow) pour découvrir ce modèle.

#### Analyse de l’implémentation .NET (C\#)

Dans .NET, ce modèle nécessite une définition plus explicite. Des exécuteurs personnalisés (`ConcurrentStartExecutor` et `ConcurrentAggregationExecutor`) sont créés pour gérer la logique de distribution et d’agrégation.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

// Custom executor to broadcast the message to all agents
public class ConcurrentStartExecutor() : ...
{
    public override async ValueTask HandleAsync(string message, IWorkflowContext context, CancellationToken cancellationToken = default)
    {
        // Send message to all connected agents
        await context.SendMessageAsync(new ChatMessage(ChatRole.User, message));
        // Send a token to start processing
        await context.SendMessageAsync(new TurnToken(emitEvents: true));
    }
}

// Custom executor to collect results
public class ConcurrentAggregationExecutor() : ...
{
    private readonly List<ChatMessage> _messages = [];
    public override async ValueTask HandleAsync(ChatMessage message, IWorkflowContext context, CancellationToken cancellationToken = default)
    {
        this._messages.Add(message);
        // Once both agents have responded, yield the final output
        if (this._messages.Count == 2)
        {
            ...
            await context.YieldOutputAsync(formattedMessages);
        }
    }
}
```

`WorkflowBuilder` utilise ensuite `AddFanOutEdge` et `AddFanInBarrierEdge` pour construire le graphe avec ces exécuteurs personnalisés et les agents.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Cas 4 : workflow conditionnel

Les workflows conditionnels introduisent une logique de branchement qui permet au système de suivre différents chemins en fonction des résultats intermédiaires.

#### Contexte du scénario

Ce workflow automatise la création et la publication d’un tutoriel technique.

1.  **Evangelist-Agent** : rédige une ébauche du tutoriel à partir d’un plan et d’URL fournis.
2.  **ContentReviewer-Agent** : examine l’ébauche. Il vérifie si le nombre de mots dépasse 200.
3.  **Branchement conditionnel** :
      * **Si approuvé (`Yes`)** : le workflow se poursuit jusqu’à `Publisher-Agent`.
      * **Si rejeté (`No`)** : le workflow s’arrête et affiche le motif du rejet.
4.  **Publisher-Agent** : si l’ébauche est approuvée, cet agent enregistre le contenu dans un fichier Markdown.

#### Analyse de l’implémentation Python

Cet exemple utilise une fonction personnalisée, `select_targets`, pour implémenter la logique conditionnelle. Cette fonction est transmise à `add_multi_selection_edge_group` et oriente le workflow en fonction du champ `review_result` de la sortie de l’évaluateur.

```python
# 04.python-agent-framework-workflow-aifoundry-condition.ipynb

# This function determines the next step based on the review result
def select_targets(review: ReviewResult, target_ids: list[str]) -> list[str]:
    handle_review_id, save_draft_id = target_ids
    if review.review_result == "Yes":
        # If approved, proceed to the 'save_draft' executor
        return [save_draft_id]
    else:
        # If rejected, proceed to the 'handle_review' executor to report failure
        return [handle_review_id]

# The workflow builder uses the selection function for routing
workflow = (
    WorkflowBuilder()
        .set_start_executor(evangelist_agent)
        .add_edge(evangelist_agent, reviewer_agent)
        .add_edge(reviewer_agent, to_reviewer_result)
        # The multi-selection edge implements the conditional logic
        .add_multi_selection_edge_group(
            to_reviewer_result,
            [handle_review, save_draft],
            selection_func=select_targets,
        )
        .add_edge(save_draft, publisher_agent)
        .build()
)
```

Des exécuteurs personnalisés tels que `to_reviewer_result` servent à analyser la sortie JSON des agents et à la convertir en objets fortement typés que la fonction de sélection peut examiner.

#### Analyse de l’implémentation .NET (C\#)

Dans .NET, le rédacteur utilise une connexion Grounding with Bing Search du projet. La réponse structurée de l’évaluateur devient un `ReviewResult` ; des conditions d’arête typées sélectionnent le Publisher Code Interpreter ou l’avis de révision.

```csharp
// 04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb

// The workflow is built with conditional edges
var workflow = new WorkflowBuilder(draftExecutor)
            .AddEdge(draftExecutor, contentReviewerExecutor)
            // Add an edge to the publisher only if the review result is "Yes"
            .AddEdge<ReviewResult>(contentReviewerExecutor, publishExecutor, review => review?.Result == "Yes")
            // Add an edge to the reviewer feedback executor if the result is "No"
            .AddEdge<ReviewResult>(contentReviewerExecutor, sendReviewerExecutor, review => review?.Result == "No")
            .WithOutputFrom(publishExecutor, sendReviewerExecutor)
            .Build();
```

Seul `Yes` mène à `publishExecutor` ; `No` renvoie le motif et l’ébauche pour révision. L’exécuteur d’évaluation rejette toute autre valeur.

## Conclusion

Microsoft Agent Framework Workflow fournit une base robuste et flexible pour orchestrer des systèmes multi-agents complexes. En tirant parti de son architecture basée sur un graphe et de ses composants principaux, les développeurs peuvent concevoir et implémenter des workflows sophistiqués en Python et en .NET. Que votre application nécessite un traitement séquentiel simple, une exécution parallèle ou une logique conditionnelle dynamique, le framework offre les outils nécessaires pour créer des solutions puissantes, évolutives et sécurisées du point de vue des types, reposant sur l’IA.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->