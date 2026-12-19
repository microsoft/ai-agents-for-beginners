# Créer des applications multi-agents avec Microsoft Agent Framework Workflow

Ce tutoriel vous guidera dans la compréhension et la création d’applications multi-agents à l’aide de Microsoft Agent Framework. Nous explorerons les concepts fondamentaux des systèmes multi-agents, examinerons en détail l’architecture du composant Workflow du framework et étudierons des exemples pratiques en Python et en .NET pour différents modèles de workflow.

### Prérequis Microsoft Foundry pour le workflow conditionnel

Le workflow conditionnel de la leçon 8 nécessite un projet Foundry avec un déploiement prenant en charge l’API Responses, les sorties structurées et les outils intégrés à l’exemple. Il nécessite également une ressource payante **Grounding with Bing Search** connectée au projet. L’identité connectée doit disposer du rôle **Foundry User** sur le projet et être autorisée à utiliser la connexion Bing. Demandez à un administrateur de projet disposant du rôle **Foundry Project Manager** de créer ou de modifier la connexion. Suivez les instructions de [Configuration du cours](../../../00-course-setup/README.md) pour vous connecter à Azure et configurer la connexion.

## 1\. Comprendre les systèmes multi-agents

Un agent IA est un système qui va au-delà des capacités d’un grand modèle de langage standard (LLM). Il peut percevoir son environnement, prendre des décisions et agir pour atteindre des objectifs précis. Un système multi-agents fait intervenir plusieurs agents qui collaborent pour résoudre un problème qu’un seul agent aurait du mal, voire serait incapable, de résoudre seul.

### Scénarios d’application courants

  * **Résolution de problèmes complexes**: Décomposer une tâche importante ((par exemple, planifier un événement à l’échelle de l’entreprise)) en sous-tâches plus petites confiées à des agents spécialisés ((par exemple, un agent chargé du budget, un agent logistique, un agent marketing)).
  * **Assistants virtuels**: Un agent assistant principal délègue des tâches telles que la planification, la recherche et les réservations à d’autres agents spécialisés.
  * **Création de contenu automatisée**: Un workflow dans lequel un agent rédige le contenu, un autre en vérifie l’exactitude et le ton, et un troisième le publie.

### Modèles multi-agents

Les systèmes multi-agents peuvent être organisés selon plusieurs modèles qui déterminent leurs interactions :

  * **Séquentiel**: Les agents travaillent dans un ordre prédéfini, comme sur une chaîne de montage. La sortie d’un agent devient l’entrée du suivant.
  * **Concurrence**: Les agents travaillent en parallèle sur différentes parties d’une tâche, puis leurs résultats sont regroupés à la fin.
  * **Conditionnel**: Le workflow suit différents chemins en fonction de la sortie d’un agent, comme dans une instruction if-then-else.

## 2\. Architecture de workflow de Microsoft Agent Framework

Le système de workflow d’Agent Framework est un moteur d’orchestration avancé conçu pour gérer des interactions complexes entre plusieurs agents. Il repose sur une architecture basée sur un graphe qui utilise un [modèle d’exécution de type Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf), où le traitement s’effectue par étapes synchronisées appelées « supersteps ».

### Composants principaux

L’architecture se compose de trois parties principales :

1.  **Exécuteurs**: Ce sont les unités de traitement fondamentales. Dans nos exemples, un `Agent` est un type d’exécuteur. Chaque exécuteur peut avoir plusieurs gestionnaires de messages, automatiquement appelés selon le type de message reçu.
2.  **Arêtes**: Elles définissent le chemin emprunté par les messages entre les exécuteurs. Les arêtes peuvent comporter des conditions, ce qui permet le routage dynamique des informations dans le graphe du workflow.
3.  **Workflow**: Ce composant orchestre l’ensemble du processus, en gérant les exécuteurs, les arêtes et le flux d’exécution global. Il veille à ce que les messages soient traités dans le bon ordre et diffuse des événements pour assurer l’observabilité.

*Schéma illustrant les composants principaux du système de workflow.*

Cette structure permet de créer des applications robustes et évolutives à l’aide de modèles fondamentaux tels que les chaînes séquentielles, la distribution/et le regroupement pour le traitement parallèle, ainsi que la logique switch-case pour les flux conditionnels.

## 3\. Exemples pratiques et analyse du code

Explorons maintenant comment implémenter différents modèles de workflow à l’aide du framework. Nous examinerons le code Python et .NET pour chaque exemple.

### Cas 1 : workflow séquentiel de base

Il s’agit du modèle le plus simple : la sortie d’un agent est directement transmise à un autre. Notre scénario met en scène un agent d’hôtel `FrontDesk` qui formule une recommandation de voyage, ensuite examinée par un agent `Concierge` .

*Schéma du workflow de base FrontDesk -\> Concierge.*

#### Contexte du scénario

Un voyageur demande une recommandation à Paris.

1.  L’ `FrontDesk` agent, conçu pour être concis, suggère de visiter le musée du Louvre.
2.  L’ `Concierge` agent, qui privilégie les expériences authentiques, reçoit cette suggestion. Il examine la recommandation et donne son avis, en suggérant une option plus locale et moins touristique.

#### Analyse de l’implémentation Python

Dans l’exemple Python, nous définissons et créons d’abord les deux agents, chacun avec des instructions spécifiques.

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

Ensuite, le `WorkflowBuilder` est utilisé pour construire le graphe. Le `front_desk_agent` démarre le workflow et transmet sa réponse au `reviewer_agent`. La réponse de l’évaluateur constitue la sortie du workflow.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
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

#### .NET (C\#) Analyse de l’implémentation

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

Les agents .NET partagent un client Responses adossé à un modèle, issu du projet Microsoft Foundry. `WorkflowBuilder` achemine la recommandation de l’agent d’accueil vers l’évaluateur.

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

Le workflow est ensuite exécuté avec le message de l’utilisateur, et les résultats sont renvoyés sous forme de flux.

### Cas 2 : workflow séquentiel en plusieurs étapes

Ce modèle étend la séquence de base en incluant davantage d’agents. Il est idéal pour les processus qui nécessitent plusieurs étapes de perfectionnement ou de transformation.

#### Contexte du scénario

Un utilisateur demande un devis de mobilier à partir de la description ou de l’image d’un salon.

1.  **Agent commercial**: Identifie les meubles et en dresse la liste.
2.  **Agent des prix**: À partir de la liste des articles, fournit une ventilation détaillée des prix, avec des options économiques, intermédiaires et haut de gamme.
3.  **Agent de devis**: Reçoit la liste des articles avec leurs prix et la met en forme dans un document de devis officiel en Markdown.

*Schéma du workflow Commercial -\> Prix -\> Devis.*

#### Analyse de l’implémentation Python

Trois agents sont définis, chacun avec un rôle spécialisé. Le workflow est construit à l’aide de `add_edge` pour créer une chaîne : `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = (
    WorkflowBuilder(start_executor=sales_agent, output_from=[quote_agent])
    .add_edge(sales_agent, price_agent)
    .add_edge(price_agent, quote_agent)
    .build()
)
```

L’entrée est une description textuelle de la pièce. Chaque agent transmet sa réponse à l’agent suivant. La réponse de l’agent de devis constitue la sortie du workflow.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

message = (
    "I am furnishing a modern living room and want pieces that fit a warm, "
    "inviting style: a comfortable three-seat sofa, two accent armchairs, a "
    "wooden coffee table, a TV stand, a floor lamp, and a soft area rug. "
    "Please find appropriate furniture and give the corresponding price for "
    "each piece, then produce a final purchase quote."
)

# Run the workflow
events = await workflow.run(message)
```

#### .NET (C\#) Analyse de l’implémentation

L’exemple .NET reprend la version Python. Trois agents (`salesAgent`, `priceAgent`, `quoteAgent`) sont créés. Le `WorkflowBuilder` les relie de manière séquentielle.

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

Le message de l’utilisateur est construit à partir des données de l’image (sous forme d’octets) et de l’invite textuelle. La méthode `InProcessExecution.RunStreamingAsync` démarre le workflow, et la sortie finale est récupérée à partir du flux.

### Cas 3 : workflow concurrent

Ce modèle s’utilise lorsque les tâches peuvent être exécutées simultanément afin de gagner du temps. Il consiste à distribuer le travail à plusieurs agents, puis à regrouper leurs résultats.

#### Contexte du scénario

Un utilisateur demande de planifier un voyage à Seattle.

1.  **Agent répartiteur (Distribution)**: La demande de l’utilisateur est envoyée simultanément à deux agents.
2.  **Agent de recherche**: Recherche les attractions, la météo et les points importants à prendre en compte pour un voyage à Seattle en décembre.
3.  **Agent de planification**: Élabore indépendamment un itinéraire détaillé jour par jour.
4.  **Agent agrégateur (Regroupement)**: Les résultats de l’agent de recherche et de l’agent de planification sont réunis et présentés ensemble comme résultat final.

*Schéma du workflow concurrent des agents de recherche et de planification.*

#### Analyse de l’implémentation Python

Le notebook utilise un `InputDispatcher` exécuteur pour envoyer la même demande aux deux agents. `WorkflowBuilder` répartit ensuite ce message et désigne les deux agents comme exécuteurs de sortie :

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

Les deux agents reçoivent chacun la demande d’origine. L’agent de planification établit un itinéraire à partir de cette demande ; dans ce graphe, il ne peut pas utiliser la réponse de l’agent de recherche. Diffusez les événements de sortie du workflow pour associer chaque réponse à son `event.executor_id`; l’ordre d’exécution peut varier, ne déduisez donc pas la signification de la position des réponses.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Si l’agent de planification doit utiliser les résultats de recherche, utilisez plutôt une arête séquentielle que la distribution :

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Le graphe séquentiel transmet la sortie de l’agent de recherche à l’agent de planification avant que celui-ci ne s’exécute. Consultez l’ [exemple de workflow séquentiel](#case-2-multi-step-sequential-workflow) pour voir ce modèle.

#### .NET (C\#) Analyse de l’implémentation

Dans .NET, ce modèle nécessite une définition plus explicite. Des exécuteurs personnalisés (`ConcurrentStartExecutor` et `ConcurrentAggregationExecutor`) sont créés pour gérer la logique de distribution et de regroupement.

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

Le `WorkflowBuilder` utilise ensuite `AddFanOutEdge` et `AddFanInBarrierEdge` pour construire le graphe avec ces exécuteurs personnalisés et les agents.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Cas 4 : workflow conditionnel

Les workflows conditionnels introduisent une logique de branchement, permettant au système de suivre différents chemins en fonction de résultats intermédiaires.

#### Contexte du scénario

Ce workflow automatise la création et la publication d’un tutoriel technique.

1.  **Agent vulgarisateur**: Rédige une première version du tutoriel à partir d’un plan et d’URL fournis.
2.  **Agent réviseur de contenu**: Examine le brouillon et vérifie s’il dépasse 200 mots.
3.  **Branchement conditionnel**:
      * **Si approuvé (`Yes`)**: Le workflow passe à l’ `Publisher-Agent`.
      * **Si rejeté (`No`)**: Le workflow s’arrête et indique le motif du rejet.
4.  **Agent éditeur**: Si le brouillon est approuvé, cet agent enregistre le contenu dans un fichier Markdown.

#### Analyse de l’implémentation Python

Cet exemple utilise une fonction personnalisée, `select_targets`, pour implémenter la logique conditionnelle. Cette fonction est transmise à `add_multi_selection_edge_group` et dirige le workflow en fonction du champ `review_result` de la sortie de l’évaluateur.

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
    WorkflowBuilder(
        start_executor=evangelist_agent,
        output_from=[handle_review, publisher_agent],
    )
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

Des exécuteurs personnalisés, tels que `to_reviewer_result` sont utilisés pour analyser la sortie JSON des agents et la convertir en objets fortement typés que la fonction de sélection peut examiner.

#### .NET (C\#) Analyse de l’implémentation

Dans .NET, le rédacteur utilise une connexion Grounding with Bing Search du projet. La réponse structurée de l’évaluateur devient un `ReviewResult`; les conditions d’arête typées sélectionnent l’éditeur Code Interpreter ou l’avis de révision.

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

Seul `Yes` parvient à `publishExecutor`; `No` envoie le motif et le brouillon pour révision. L’exécuteur de révision rejette toute autre valeur.

## Conclusion

Microsoft Agent Framework Workflow constitue une base robuste et flexible pour orchestrer des systèmes multi-agents complexes. En tirant parti de son architecture basée sur un graphe et de ses composants principaux, les développeurs peuvent concevoir et implémenter des workflows sophistiqués en Python et en .NET. Que votre application nécessite un traitement séquentiel simple, une exécution parallèle ou une logique conditionnelle dynamique, le framework fournit les outils nécessaires pour créer des solutions puissantes, évolutives et fortement typées, reposant sur l’IA.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->