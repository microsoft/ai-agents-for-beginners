# Déployer des agents évolutifs avec Microsoft Foundry

![Déployer des agents évolutifs](../../../translated_images/fr/lesson-16-thumbnail.d78cace536bc5d50.webp)

Jusqu’ici dans le cours, vous avez créé des agents qui s’exécutent sur votre ordinateur portable, dans un notebook, pilotés par `az login` et une poignée de variables d’environnement. C’est exactement la bonne façon d’apprendre. Mais ce n’est pas la bonne façon d’exécuter un agent dont des milliers de clients dépendent à 3 h du matin.

Cette leçon porte sur l’écart entre « ça marche sur ma machine » et « ça fonctionne de manière fiable et abordable en production ». Nous comblons cet écart à l’aide de **Microsoft Foundry** et du **Microsoft Foundry Agent Service**, en créant un véritable agent de support client doté d’outils, de la récupération, de la mémoire, de l’évaluation et de la surveillance.

## Introduction

Cette leçon abordera :

- La différence entre un **agent prototype** et un **agent déployé**, et pourquoi la transition concerne surtout tout ce qui *entoure* le modèle.
- Les **modèles de déploiement** des agents : hébergés par le client, hébergés par un service (agents hébergés) et orchestrés par un workflow.
- Le **cycle de vie d’un agent** sur Microsoft Foundry — créer, versionner, déployer, évaluer, observer, retirer.
- Les **stratégies de mise à l’échelle** : routage des modèles, mise en cache, concurrence et conception sans état.
- L’**observabilité** avec OpenTelemetry et le traçage Foundry.
- L’**optimisation des coûts** grâce au choix des modèles, au routage et aux seuils d’évaluation.
- Les **considérations liées à l’entreprise** : gouvernance, approbation humaine et exécution sécurisée de serveurs MCP en production.

## Objectifs d’apprentissage

À l’issue de cette leçon, vous saurez comment :

- Choisir le modèle de déploiement adapté à une charge de travail d’agent donnée.
- Déployer un agent sur Microsoft Foundry Agent Service afin qu’il soit versionné, gouverné et observable.
- Instrumenter un agent pour le traçage et configurer un pipeline d’évaluation qui s’exécute avant chaque mise en production.
- Appliquer le routage des modèles et la mise en cache pour maîtriser la latence et les coûts à grande échelle.
- Ajouter une étape d’approbation humaine pour les actions à haut risque et intégrer un serveur MCP de manière sécurisée en production.

## Prérequis

Cette leçon suppose que vous avez terminé les leçons précédentes et que vous êtes à l’aise avec :

- La création d’agents avec [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (leçon 14).
- [L’utilisation d’outils](../04-tool-use/README.md) (leçon 4) et le [RAG agentique](../05-agentic-rag/README.md) (leçon 5).
- La [mémoire des agents](../13-agent-memory/README.md) (leçon 13) et les [protocoles agentiques / MCP](../11-agentic-protocols/README.md) (leçon 11).
- L’[observabilité et l’évaluation](../10-ai-agents-production/README.md) (leçon 10) — cette leçon s’appuie directement sur ces notions.

Vous aurez également besoin de :

- Un **abonnement Azure** et un **projet Microsoft Foundry** avec au moins un modèle de conversation déployé.
- L’**Azure CLI** connecté au répertoire du projet, avec le rôle **Foundry User** sur le projet. Suivez les [instructions de configuration du cours et de vérification de connexion](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ et les packages du dépôt [`requirements.txt`](../../../requirements.txt).

Un seul déploiement et les données de stratégie en mémoire suffisent pour l’ensemble du notebook. Pour tester deux niveaux de routage, définissez `AZURE_AI_SMALL_MODEL` et `AZURE_AI_LARGE_MODEL` avec les noms de déploiement réels du même projet. Pour utiliser Azure AI Search en option, fournissez à la fois `AZURE_SEARCH_SERVICE_ENDPOINT` et une clé de requête en lecture seule dans `AZURE_SEARCH_API_KEY`. L’index existant (`contoso-policies` ou `AZURE_SEARCH_INDEX_NAME`) doit contenir du texte de stratégie consultable et le renvoyer dans un champ récupérable `content`. Le notebook interroge l’index ; il ne le crée ni ne le remplit.

## Du prototype à la production : qu’est-ce qui change réellement ?

Un agent prototype et un agent de production partagent la même boucle fondamentale — raisonner, appeler des outils, répondre. Ce qui change, c’est tout ce qui entoure cette boucle. Le modèle ne représente peut-être que 20 % d’un agent de production ; les 80 % restants constituent son ossature opérationnelle.

| Aspect | Prototype | Production |
| --- | --- | --- |
| **Hébergement** | S’exécute dans votre notebook | S’exécute comme un service hébergé, versionné et déployé |
| **Identité** | Votre jeton `az login` | Identité managée avec RBAC limité |
| **État** | En mémoire, perdu au redémarrage | Externalisé (stockage de fils de conversation, service de mémoire) |
| **Défaillance** | Vous voyez la trace de pile | Tentatives, solutions de secours, file d’attente des messages non distribuables, alertes |
| **Coût** | « Ça coûte quelques centimes » | Suivi par requête, routé, mis en cache, budgété |
| **Qualité** | Vous examinez le résultat à l’œil | Évaluée automatiquement avant chaque mise en production |
| **Confiance** | Vous approuvez chaque action | Stratégie + intervention humaine pour les actions à risque |

Gardez ce tableau à l’esprit. Chaque section ci-dessous correspond à l’une de ses lignes.

## Modèles de déploiement des agents

Vous utiliserez trois modèles, souvent en combinaison.

Avant de choisir un environnement d’exécution de production, comparez les [types d’agents Microsoft en un coup d’œil dans la leçon 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Choisissez un agent de prompt Foundry lorsque le modèle, les instructions et les outils suffisent, ou un agent hébergé lorsque vous avez besoin de votre propre framework, état, intergiciel ou orchestration multi-agent. Un agent de prompt avec le harnais Microsoft Copilot (préversion) ajoute une gestion des fichiers, outils et compétences en plusieurs étapes, mais Microsoft ne recommande pas cette préversion pour les charges de travail de production. Le harnais est un choix d’environnement d’exécution pour un agent de prompt, et non un type d’agent distinct.

### 1. Agents hébergés par le client

L’objet agent se trouve dans le processus de *votre* application. Votre code appelle directement le fournisseur du modèle ; la boucle de raisonnement s’exécute dans votre service. C’est ce que faisaient toutes les leçons précédentes.

- **À utiliser lorsque** vous avez besoin d’un contrôle complet de la boucle, d’un intergiciel personnalisé ou que vous intégrez l’agent dans un back-end existant.
- **Compromis** : vous gérez vous-même la mise à l’échelle, l’état et la résilience.

### 2. Agents hébergés (Foundry Agent Service)

Empaquetez votre propre code d’agent et votre framework dans un conteneur. Votre code gère la boucle de raisonnement et l’orchestration ; Foundry exécute le conteneur et fournit le point de terminaison, l’identité, la mise à l’échelle et l’observabilité. Cela diffère d’un agent de prompt, pour lequel Foundry gère également l’orchestration.

- **À utiliser lorsque** vous avez besoin de votre propre framework, état, intergiciel ou orchestration multi-agent avec un hébergement géré par Foundry.
- **Compromis** : vous restez responsable de la logique de votre agent et de ses dépendances, même si Foundry gère l’hébergement.

### 3. Workflows d’agents

Plusieurs agents (et outils) sont assemblés en un graphe doté d’un flux de contrôle explicite — étapes séquentielles, embranchements, nœuds d’approbation humaine et points de contrôle durables pouvant être mis en pause puis repris. Il s’agit de la fonctionnalité **Workflows** de Microsoft Agent Framework appliquée à l’échelle du déploiement.

- **À utiliser lorsque** une tâche unique s’étend sur plusieurs agents spécialisés ou nécessite une étape d’approbation intermédiaire.
- **Compromis** : davantage d’éléments à gérer ; nécessite une observabilité au niveau de l’orchestration.

```mermaid
flowchart TB
    subgraph P1[Client-Hosted]
        A1[Your App Process] --> M1[Model Provider]
    end
    subgraph P2[Hosted Agent]
        A2[Thin Client] --> F2[Foundry Agent Service]
        F2 --> M2[Your Container: Agent Loop + Model and Tool Calls]
    end
    subgraph P3[Agent Workflow]
        A3[Orchestrator] --> S1[Triage Agent]
        S1 --> S2[Resolver Agent]
        S2 --> H[Human Approval Node]
        H --> S3[Action Agent]
    end
```

## Le cycle de vie d’un agent sur Microsoft Foundry

Le déploiement d’un agent n’est pas une opération `push` ponctuelle. C’est une boucle, qui ressemble beaucoup à un cycle de mise en production logicielle, parce que c’est exactement ce qu’elle est.

```mermaid
flowchart LR
    Create[Create / Author] --> Version[Version]
    Version --> Evaluate[Evaluate offline]
    Evaluate -->|passes gate| Deploy[Deploy hosted]
    Evaluate -->|fails gate| Create
    Deploy --> Observe[Observe online]
    Observe --> Improve[Collect failures]
    Improve --> Create
    Deploy --> Retire[Retire old version]
```

L’idée clé, reprise de la [leçon 10](../10-ai-agents-production/README.md) : **l’évaluation hors ligne est un seuil à franchir, pas une réflexion après coup.** Une nouvelle version de l’agent n’est pas publiée si elle ne satisfait pas vos seuils d’évaluation. L’observabilité en ligne renvoie ensuite les défaillances du monde réel dans votre jeu de tests hors ligne. C’est toute la boucle.

## Stratégies de mise à l’échelle

La mise à l’échelle d’un agent diffère de celle d’une API web sans état, car chaque requête peut déclencher plusieurs appels coûteux au modèle et aux outils. Quatre techniques permettent d’absorber l’essentiel de la charge.

**Traitement des requêtes sans état.** Ne conservez aucun état par utilisateur dans la mémoire de votre processus. Persistez les fils de conversation dans le stockage de fils Foundry ou dans un service de mémoire afin que n’importe quelle instance puisse traiter n’importe quelle requête. C’est ce qui permet une mise à l’échelle horizontale — ajoutez des instances, sans sessions persistantes.

**Routage des modèles.** Toutes les requêtes n’ont pas besoin de votre modèle le plus performant (et le plus coûteux). Acheminez les requêtes simples — classification d’intention, réponses factuelles courtes — vers un petit modèle rapide, et réservez le grand modèle aux tâches de raisonnement qui le nécessitent vraiment. Le **Model Router** de Foundry peut s’en charger, ou vous pouvez créer vous-même un classificateur léger. Vous allez créer cette version artisanale dans le laboratoire.

**Mise en cache des réponses.** De nombreuses questions d’assistance sont presque identiques (« comment réinitialiser mon mot de passe ? »). Mettez en cache les réponses aux questions fréquentes et renvoyez-les sans solliciter le modèle. Même un taux de réussite modeste du cache réduit sensiblement les coûts et la latence.

**Concurrence et contrôle de la pression.** Les fournisseurs de modèles imposent des limites de débit. Limitez la concurrence, utilisez des tentatives avec temporisation exponentielle et gérez les échecs avec élégance (une réponse mise en file d’attente du type « nous nous en occupons » vaut mieux qu’une erreur 500).

```mermaid
flowchart LR
    Q[User query] --> C{Cache hit?}
    C -->|yes| R[Return cached answer]
    C -->|no| Router{Complexity?}
    Router -->|simple| SLM[Small model]
    Router -->|complex| LLM[Large model]
    SLM --> Out[Response]
    LLM --> Out
    Out --> Store[Cache + trace]
```

## Observabilité en production

Vous ne pouvez pas exploiter ce que vous ne voyez pas. Comme indiqué dans la leçon 10, Microsoft Agent Framework émet nativement des traces **OpenTelemetry** — chaque appel au modèle, invocation d’outil et étape d’orchestration devient une étendue. En production, vous exportez ces étendues vers Microsoft Foundry (ou n’importe quel back-end compatible OTel) afin de pouvoir :

- Suivre de bout en bout une réclamation client unique à travers chaque appel au modèle et aux outils.
- Surveiller l’évolution dans le temps de la latence p50/p95 et du coût par requête.
- Déclencher des alertes en cas de pics du taux d’erreur et d’anomalies de coûts avant que vos utilisateurs (ou votre équipe financière) ne les remarquent.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Des attributs comme `customer.tier` et `routed.model` transforment un mur de traces en questions auxquelles on peut répondre (« les clients d’entreprise sont-ils trop souvent dirigés vers le petit modèle ? »).

## Optimisation des coûts

En production, les coûts des agents sont principalement liés aux jetons. Trois leviers, par ordre d’impact :

1. **Choisir un modèle de taille adaptée.** Un petit modèle qui franchit votre seuil d’évaluation coûte presque toujours moins cher qu’un grand modèle qui le franchit également. Utilisez l’évaluation pour *prouver* que le petit modèle est suffisamment performant plutôt que de choisir par défaut le modèle le plus puissant par prudence.
2. **Router selon la complexité.** Comme indiqué plus haut — ne payez le prix des grands modèles que pour les requêtes qui nécessitent leur capacité de raisonnement.
3. **Mettre agressivement en cache.** L’appel au modèle le moins cher est celui que vous ne faites jamais.

Les seuils d’évaluation et la maîtrise des coûts relèvent de la même discipline, envisagée sous deux angles : l’évaluation vous indique le *seuil minimal de qualité*, tandis que le routage et la mise en cache vous permettent de vous rapprocher le plus possible du *coût* associé à ce seuil.

## Considérations relatives au déploiement en entreprise

**Gouvernance.** Les agents hébergés héritent du RBAC, de la sécurité du contenu et de la journalisation d’audit de Foundry. Attribuez à chaque agent une identité managée dotée des privilèges minimaux nécessaires — accès en lecture seule à la base de connaissances, accès limité à l’API de gestion des tickets, et rien de plus.

**Intervention humaine.** Certaines actions ont trop de conséquences pour être entièrement automatisées — émettre un remboursement, supprimer un compte, transmettre un dossier à une équipe juridique. Microsoft Agent Framework prend en charge les outils **nécessitant une approbation** : l’agent propose l’action, l’exécution est suspendue, une personne l’approuve ou la rejette, puis le workflow reprend. Vous avez découvert cette fonctionnalité dans la [leçon 6](../06-building-trustworthy-agents/README.md) ; ici, vous la déployez.

**MCP en production.** [MCP](../11-agentic-protocols/README.md) permet à votre agent d’utiliser des outils externes via une interface standard. En production, traitez chaque serveur MCP comme une frontière non fiable : fixez la version du serveur, exécutez-le avec une identité aux autorisations limitées, validez ses sorties et ne lui exposez jamais de secrets. Un serveur MCP est une dépendance, et les dépendances doivent être mises à jour, auditées et soumises à des limites de débit.

```mermaid
flowchart TB
    subgraph Dev[Development Architecture]
        D1[Notebook] --> D2[Agent Framework]
        D2 --> D3[Model Provider]
        D2 --> D4[Local tools]
    end
    subgraph Deploy[Deployment Architecture]
        E1[CI pipeline] --> E2[Evaluation gate]
        E2 -->|pass| E3[Foundry Agent Service]
        E3 --> E4[Versioned hosted agent]
    end
    subgraph Run[Runtime Architecture]
        F1[Client app] --> F2[Hosted agent]
        F2 --> F3[Model Router]
        F2 --> F4[Azure AI Search RAG]
        F2 --> F5[Memory service]
        F2 --> F6[MCP tools]
        F2 --> F7[OTel -> Foundry tracing]
        F2 --> F8[Human approval]
    end
```

Ces trois diagrammes — développement, déploiement, exécution — représentent le même agent à trois étapes de son cycle de vie. Le laboratoire qui suit vous guide dans sa création.

## Atelier pratique : un agent de support client prêt pour la production

Ouvrez [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) et suivez les étapes de bout en bout. Vous allez assembler un **agent de support client Contoso** intégrant tous les aspects de la production :

1. **Appels d’outils** — consulter l’état des commandes et ouvrir des tickets d’assistance.
2. **RAG** — répondre aux questions sur les stratégies à partir d’une base de connaissances (Azure AI Search, avec une solution de repli en mémoire permettant d’exécuter le notebook sans ressource Search).
3. **Mémoire** — se souvenir du client au fil des échanges de la conversation.
4. **Routage des modèles** — un classificateur de complexité dirige chaque requête vers un petit ou un grand modèle.
5. **Mise en cache des réponses** — les questions répétées reçoivent une réponse depuis le cache.
6. **Approbation humaine** — les remboursements dépassant un seuil sont suspendus jusqu’à l’approbation d’une personne.
7. **Pipeline d’évaluation** — un petit jeu de tests hors ligne évalue l’agent et sert de seuil de mise en production.
8. **Observabilité** — traçage OpenTelemetry autour de chaque requête.

### Présentation pas à pas

Le notebook est organisé de sorte que chaque aspect de la production constitue une section autonome et exécutable. Le cœur du notebook est le gestionnaire de requêtes combinant routage et mise en cache :

```python
async def handle_support_request(query: str, customer_id: str) -> str:
    # 1. Serve from cache when we can.
    cached = response_cache.get(normalize(query))
    if cached:
        return cached

    # 2. Route by complexity to control cost.
    model = "gpt-5-nano" if is_simple(query) else "gpt-5-mini"

    # 3. Run the agent inside a trace span for observability.
    with tracer.start_as_current_span("support_request") as span:
        span.set_attribute("routed.model", model)
        span.set_attribute("customer.id", customer_id)
        response = await support_agent.run(query, model=model)

    # 4. Cache and return.
    response_cache.set(normalize(query), response.text)
    return response.text
```

Voici à quoi ressemble le seuil d’évaluation qui protège une mise en production :

```python
async def evaluation_gate(agent, test_cases, threshold: float = 0.8) -> bool:
    passed = 0
    for case in test_cases:
        result = await agent.run(case["input"])
        if score_response(result.text, case["expected"]) >= 0.8:
            passed += 1
    pass_rate = passed / len(test_cases)
    print(f"Evaluation pass rate: {pass_rate:.0%} (gate: {threshold:.0%})")
    return pass_rate >= threshold  # only deploy if the gate passes
```

Lisez chaque ligne — le notebook garde volontairement les fonctionnalités élémentaires afin que rien ne soit caché derrière un appel de framework.

## Valider un agent déployé à l’aide de tests de vérification rapide

Le seuil d’évaluation ci-dessus s’exécute *hors ligne* sur votre objet agent. Une fois l’agent déployé comme agent hébergé, il vous faut une vérification supplémentaire, encore moins coûteuse : **le point de terminaison déployé répond-il réellement ?**

Un déploiement « réussi » prouve uniquement que le plan de contrôle a accepté la définition — il ne prouve pas que l’agent répond. Une dépendance manquante, un mauvais routage de modèle ou une connexion expirée peuvent laisser un déploiement au vert qui ne renvoie rien. Un **test de fumée** détecte cela en quelques secondes, à chaque déploiement, sans le coût d’une évaluation complète.

Ce dépôt fournit un pipeline de test de fumée prêt à l’emploi, basé sur l’action GitHub [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) :

- **Catalogue** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) contient des invites et des assertions pour l’agent de support Contoso (réponses aux questions sur les politiques fondées sur des sources, recherche de commande, respect du sujet et continuité des échanges sur plusieurs tours). Les catalogues des agents des autres leçons se trouvent à côté — voir [`tests/README.md`](../tests/README.md).
- **Flux de travail** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) se connecte avec Azure OIDC et envoie chaque invite en POST au point de terminaison Responses de l’agent, en faisant échouer le travail si une assertion n’est pas satisfaite.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Exécutez-le depuis l’onglet **Actions** une fois votre agent déployé, en fournissant le point de terminaison de votre projet Foundry et le nom de l’agent. L’identité fédérée appelle le point de terminaison sans modifier l’agent : accordez-lui le rôle **Foundry Agent Consumer** sur l’agent, ou sur le projet pour tester plusieurs agents. Pensez aux différentes couches comme à une pyramide : les tests de fumée (le service est-il accessible et répond-il ?) sont exécutés à chaque déploiement, l’évaluation hors ligne (la qualité est-elle suffisante pour la mise en production ?) est exécutée avant la promotion, et l’évaluation en ligne (comment se comporte-t-il en conditions réelles ?) s’exécute en continu.

## Vérification des connaissances

Vérifiez votre compréhension avant de passer au devoir.

**1. Environ quelle part d’un agent de production représente « le modèle », et que représente le reste ?**

<details>
<summary>Réponse</summary>

Le modèle ne représente qu’une petite partie du système — on cite souvent environ 20 %. Le reste constitue le squelette opérationnel : hébergement et gestion des versions, identité et RBAC, état externalisé, gestion des défaillances, suivi des coûts, évaluation et contrôles avec intervention humaine. La mise en production consiste surtout à construire tout ce qui se trouve *autour* de la boucle de raisonnement.
</details>

**2. Dans quel cas choisiriez-vous un agent hébergé plutôt qu’un agent hébergé par le client ?**

<details>
<summary>Réponse</summary>

Choisissez un agent hébergé lorsque vous souhaitez conserver votre propre framework et votre boucle de raisonnement, tandis que Foundry gère l’hébergement du conteneur, le point de terminaison, la mise à l’échelle, l’identité et l’observabilité. Vous restez responsable de votre code et de ses dépendances. Choisissez un agent hébergé par le client lorsque ce code doit rester dans le processus de votre propre application ; choisissez un agent de type prompt lorsque vous souhaitez également confier l’orchestration à Foundry.
</details>

**3. Pourquoi un agent évolutif doit-il être sans état dans la mémoire de son propre processus ?**

<details>
<summary>Réponse</summary>

Ainsi, n’importe quelle instance peut traiter n’importe quelle requête, ce qui permet la mise à l’échelle horizontale sans sessions persistantes. L’état de conversation propre à chaque utilisateur est externalisé vers un magasin de fils de discussion ou un service de mémoire. Si l’état résidait dans la mémoire du processus, vous le perdriez au redémarrage et ne pourriez pas répartir librement la charge.
</details>

**4. Quel problème le routage de modèles résout-il et quel est son lien avec l’évaluation ?**

<details>
<summary>Réponse</summary>

Le routage envoie les requêtes simples vers un modèle petit, rapide et peu coûteux, et réserve le grand modèle aux véritables besoins de raisonnement, ce qui permet de maîtriser à la fois la latence et le coût. Le lien avec l’évaluation est que l’évaluation *prouve* que le petit modèle est assez performant pour une catégorie de requêtes — router sans évaluer revient à deviner.
</details>

**5. Qu’est-ce qu’une « porte d’évaluation » et où se situe-t-elle dans le cycle de vie ?**

<details>
<summary>Réponse</summary>

Une porte d’évaluation exécute un jeu de tests hors ligne sur une nouvelle version de l’agent et bloque le déploiement tant que le taux de réussite n’a pas dépassé un seuil. Elle se situe entre « versionner » et « déployer » dans le cycle de vie, faisant de la qualité une condition préalable à la publication plutôt qu’un élément à vérifier après le lancement.
</details>

**6. Pourquoi faut-il considérer un serveur MCP comme une frontière non fiable en production ?**

<details>
<summary>Réponse</summary>

Parce qu’il s’agit d’une dépendance externe appelée par votre agent. Vous devez fixer sa version, l’exécuter avec une identité aux autorisations restreintes, valider ses résultats, limiter son débit et ne jamais lui exposer de secrets — la même discipline que pour toute dépendance tierce. Ses résultats alimentent le raisonnement de votre agent ; lui faire confiance sans validation représente donc un risque de sécurité.
</details>

**7. Quel changement unique a généralement le plus grand effet sur le coût d’un agent en production, et pourquoi ?**

<details>
<summary>Réponse</summary>

Choisir un modèle de taille adaptée — utiliser le plus petit modèle qui réussit tout de même votre porte d’évaluation. Le coût est principalement déterminé par les jetons, et un modèle plus petit qui atteint le niveau de qualité requis est presque toujours moins cher qu’un modèle plus grand. La mise en cache et le routage permettent ensuite de réduire davantage les coûts, mais le choix du bon modèle de base a l’effet initial le plus important.
</details>

**8. Quel rôle les attributs de portée tels que `customer.tier` et `routed.model` jouent-ils dans l’observabilité ?**

<details>
<summary>Réponse</summary>

Ils transforment les traces brutes en questions métier auxquelles on peut répondre. Sans attributs, vous avez un mur de portées ; avec eux, vous pouvez demander « les clients Entreprise sont-ils trop souvent dirigés vers le petit modèle ? » ou « quel modèle traite nos requêtes les plus lentes ? ». Les attributs permettent de découper les données de télémétrie selon les dimensions importantes pour vos opérations.
</details>

## Devoir

Reprenez l’agent de support client du laboratoire et renforcez-le pour un scénario précis : **un agent de support à la facturation des abonnements pour une entreprise SaaS.**

Votre rendu doit :

1. **Remplacer les outils** par des outils pertinents pour la facturation : `get_subscription_status`, `get_invoice` et `issue_credit` (les crédits supérieurs à 50 $ nécessitent une approbation humaine).
2. **Ajouter trois documents RAG** couvrant la politique de remboursement de l’entreprise, le cycle de facturation et la politique d’annulation.
3. **Étendre le jeu d’évaluation** à au moins huit cas, dont au moins deux qui *devraient* déclencher le processus d’approbation humaine, et vérifier que votre porte d’évaluation réussit ou échoue correctement.
4. **Ajouter un rapport de coûts** : après avoir exécuté dix requêtes variées via l’agent, afficher combien ont été envoyées au petit modèle, combien au grand modèle et combien ont été servies depuis le cache.

Rédigez un court paragraphe (dans une cellule Markdown) expliquant la règle de routage de modèles que vous avez choisie et comment vous la valideriez avec du trafic réel. Il n’y a pas de réponse unique : l’évaluation porte sur la cohérence avec laquelle vous reliez les préoccupations liées à la production.

## Résumé

Dans cette leçon, vous avez fait passer un agent du prototype à la production avec Microsoft Foundry :

- Le passage en production concerne principalement le **squelette opérationnel** autour du modèle — hébergement, identité, état, gestion des défaillances, coûts, qualité et confiance.
- Vous avez découvert les trois **modèles de déploiement** — hébergé par le client, agents hébergés et flux de travail d’agents — et dans quels cas chacun convient.
- Vous avez parcouru le **cycle de vie de l’agent**, où l’**évaluation hors ligne sert de porte de validation avant publication** et où l’observabilité en ligne réinjecte les défaillances dans le jeu de tests.
- Vous avez appliqué des **stratégies de mise à l’échelle** — conception sans état, routage de modèles, mise en cache et concurrence limitée — et les avez reliées à l’**optimisation des coûts**.
- Vous avez intégré des **contrôles d’entreprise** : RBAC, approbation avec intervention humaine et intégration MCP adaptée à la production.
- Vous avez créé un **agent de support client prêt pour la production** qui relie toutes ces préoccupations dans un code exécutable.

La prochaine leçon suit le parcours inverse : au lieu de faire évoluer les agents vers le cloud, vous les ramènerez *sur* une seule machine de développeur et les exécuterez entièrement en local.

## Ressources supplémentaires

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Documentation Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Présentation du service d’agents Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router dans Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">Action GitHub AI Smoke Test</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Leçon précédente

[Créer des agents d’utilisation de l’ordinateur (CUA)](../15-browser-use/README.md)

## Leçon suivante

[Créer des agents IA locaux](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->