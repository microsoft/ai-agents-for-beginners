# Déployer des agents évolutifs avec Microsoft Foundry

![Déployer des agents évolutifs](../../../translated_images/fr/lesson-16-thumbnail.d78cace536bc5d50.webp)

Jusqu’ici dans le cours, vous avez créé des agents qui s’exécutent sur votre ordinateur portable, dans un notebook, pilotés par `az login` et quelques variables d’environnement. C’est exactement la bonne façon d’apprendre. Mais ce n’est pas la bonne façon d’exécuter un agent dont des milliers de clients dépendent à 3 heures du matin.

Cette leçon porte sur l’écart entre « ça fonctionne sur ma machine » et « ça fonctionne de manière fiable et abordable en production ». Nous comblons cet écart à l’aide de **Microsoft Foundry** et de **Microsoft Foundry Agent Service**, en créant un véritable agent de support client doté d’outils, de récupération, de mémoire, d’évaluation et de surveillance.

## Introduction

Cette leçon abordera :

- La différence entre un **agent prototype** et un **agent déployé**, et pourquoi la transition concerne surtout tout ce qui se trouve *autour du* modèle.
- **Modèles de déploiement** pour les agents : hébergé par le client, hébergé par un service (Agents hébergés), et orchestré par un workflow.
- Le **cycle de vie d’un agent** sur Microsoft Foundry — création, gestion des versions, déploiement, évaluation, observation et retrait.
- **Stratégies de mise à l’échelle**: routage des modèles, mise en cache, concurrence et conception sans état.
- **Observabilité** avec OpenTelemetry et le traçage Foundry.
- **Optimisation des coûts** grâce au choix des modèles, au routage et aux seuils d’évaluation.
- **Considérations relatives aux entreprises**: gouvernance, approbation humaine et exécution sécurisée des serveurs MCP en production.

## Objectifs d’apprentissage

À la fin de cette leçon, vous saurez comment :

- Choisir le modèle de déploiement adapté à une charge de travail d’agent donnée.
- Déployer un agent sur Microsoft Foundry Agent Service afin qu’il soit versionné, gouverné et observable.
- Instrumenter un agent pour le traçage et mettre en place un pipeline d’évaluation qui s’exécute avant chaque mise en production.
- Appliquer le routage des modèles et la mise en cache pour maîtriser la latence et les coûts à grande échelle.
- Ajouter une étape d’approbation humaine pour les actions à haut risque et intégrer un serveur MCP de manière sécurisée en production.

## Prérequis

Cette leçon suppose que vous avez suivi les leçons précédentes et que vous êtes à l’aise avec :

- La création d’agents avec le [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Leçon 14).
- [Utilisation des outils](../04-tool-use/README.md) (Leçon 4) et [RAG agentique](../05-agentic-rag/README.md) (Leçon 5).
- [Mémoire des agents](../13-agent-memory/README.md) (Leçon 13) et [Protocoles agentiques / MCP](../11-agentic-protocols/README.md) (Leçon 11).
- [Observabilité et évaluation](../10-ai-agents-production/README.md) (Leçon 10) — cette leçon s’appuie directement sur ces notions.

Vous aurez également besoin de :

- Un **abonnement Azure** et d’un **projet Microsoft Foundry** avec au moins un modèle de conversation déployé.
- L’ **Azure CLI** connectée au répertoire du projet, avec le rôle **Foundry User** sur le projet. Suivez les [étapes de configuration du cours et les vérifications de connexion](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ et les packages du dépôt [`requirements.txt`](../../../requirements.txt).

Un déploiement et les données de stratégie en mémoire suffisent pour l’ensemble du notebook. Pour essayer deux niveaux de routage, définissez `AZURE_AI_SMALL_MODEL` et `AZURE_AI_LARGE_MODEL` sur les noms de déploiement réels du même projet, par exemple `gpt-6-luna` pour le niveau inférieur et `gpt-5-mini` pour le niveau supérieur. Consultez le [calendrier de retrait des modèles Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) avant de faire votre choix. Pour utiliser Azure AI Search en option, fournissez les deux éléments suivants : `AZURE_SEARCH_SERVICE_ENDPOINT` et une clé de requête en lecture seule dans `AZURE_SEARCH_API_KEY`. L’index existant (`contoso-policies`, ou `AZURE_SEARCH_INDEX_NAME`) doit contenir du texte de stratégie consultable et le renvoyer dans un champ `content` . Le notebook interroge l’index ; il ne le crée pas et ne le remplit pas.

## Du prototype à la production : qu’est-ce qui change réellement ?

Un agent prototype et un agent de production partagent la même boucle centrale — raisonner, appeler des outils, répondre. Ce qui change, c’est tout ce qui entoure cette boucle. Le modèle ne représente peut-être que 20 % d’un agent de production ; les 80 % restants constituent son ossature opérationnelle.

| Aspect | Prototype | Production |
| --- | --- | --- |
| **Hébergement** | S’exécute dans votre notebook | S’exécute comme un service hébergé, versionné et déployé progressivement |
| **Identité** | Votre `az login` jeton | Identité managée avec RBAC limité à des rôles précis |
| **État** | En mémoire, perdu au redémarrage | Externalisé (magasin de threads, service de mémoire) |
| **Défaillance** | Vous voyez la trace de la pile d’appels | Tentatives, solutions de repli, file d’attente des messages non distribuables, alertes |
| **Coût** | « Ça ne coûte que quelques centimes » | Suivi par requête, routé, mis en cache et budgétisé |
| **Qualité** | Vous vérifiez le résultat à l’œil | Évalué automatiquement avant chaque mise en production |
| **Confiance** | Vous approuvez chaque action | Stratégies et intervention humaine pour les actions à risque |

Gardez ce tableau à l’esprit. Chaque section ci-dessous correspond à l’une de ces lignes.

## Modèles de déploiement des agents

Vous utiliserez souvent ces trois modèles en combinaison.

Avant de choisir un environnement d’exécution de production, comparez les [types d’agents Microsoft en un coup d’œil dans la leçon 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Choisissez un agent d’invite Foundry lorsque le modèle, les instructions et les outils suffisent, ou un agent hébergé si vous avez besoin de votre propre framework, de votre propre état, d’intergiciels ou d’une orchestration multi-agent. Un agent d’invite doté du harnais Microsoft Copilot en (préversion) ajoute la gestion de fichiers, d’outils et de compétences en plusieurs étapes, mais Microsoft ne recommande pas cette préversion pour les charges de travail de production. Le harnais est un choix d’environnement d’exécution pour un agent d’invite, et non un type d’agent distinct.

### 1. Agents hébergés par le client

L’objet agent se trouve dans *votre* processus d’application. Votre code appelle directement le fournisseur du modèle ; la boucle de raisonnement s’exécute dans votre service. C’est ce que faisaient toutes les leçons précédentes.

- **À utiliser lorsque** vous avez besoin d’un contrôle total sur la boucle, d’intergiciels personnalisés ou que vous intégrez l’agent dans un backend existant.
- **Compromis**: vous gérez vous-même la mise à l’échelle, l’état et la résilience.

### 2. Agents hébergés (Foundry Agent Service)

Empaquetez votre propre code d’agent et votre framework dans un conteneur. Votre code gère la boucle de raisonnement et l’orchestration ; Foundry exécute le conteneur et fournit le point de terminaison, l’identité, la mise à l’échelle et l’observabilité. Cela diffère d’un agent d’invite, pour lequel Foundry gère également l’orchestration.

- **À utiliser lorsque** vous avez besoin de votre propre framework, de votre propre état, d’intergiciels ou d’une orchestration multi-agent avec un hébergement géré par Foundry.
- **Compromis**: vous devez toujours assurer la maintenance de la logique de votre agent et de ses dépendances, même si Foundry gère l’hébergement.

### 3. Workflows d’agents

Plusieurs agents (et outils) sont assemblés dans un graphe avec un flux de contrôle explicite — étapes séquentielles, embranchements, nœuds d’approbation humaine et points de contrôle durables permettant de mettre le processus en pause puis de le reprendre. Il s’agit de la fonctionnalité **Workflows** de Microsoft Agent Framework appliquée à l’échelle du déploiement.

- **À utiliser lorsque** une tâche unique s’étend sur plusieurs agents spécialisés ou nécessite une étape d’approbation en cours de traitement.
- **Compromis**: davantage d’éléments à gérer ; nécessite une observabilité au niveau de l’orchestration.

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

## Cycle de vie des agents sur Microsoft Foundry

Le déploiement d’un agent n’est pas une opération ponctuelle `push`. C’est un cycle, qui ressemble beaucoup à un cycle de mise en production logicielle, parce que c’en est précisément un.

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

L’idée essentielle, reprise de la [leçon 10](../10-ai-agents-production/README.md): **est que l’évaluation hors ligne est un critère de validation, pas une réflexion après coup.** Une nouvelle version de l’agent n’est pas publiée tant qu’elle n’a pas atteint vos seuils d’évaluation. L’observabilité en ligne permet ensuite d’intégrer les défaillances réelles à votre jeu de tests hors ligne. Voilà le cycle complet.

## Stratégies de mise à l’échelle

La mise à l’échelle d’un agent diffère de celle d’une API Web sans état, car chaque requête peut déclencher plusieurs appels coûteux à des modèles et à des outils. Quatre techniques permettent d’absorber l’essentiel de la charge.

**Traitement des requêtes sans état.** Ne conservez aucun état par utilisateur dans la mémoire de votre processus. Enregistrez les conversations dans le magasin de threads Foundry ou dans un service de mémoire afin que n’importe quelle instance puisse traiter n’importe quelle requête. C’est ce qui vous permet d’effectuer une mise à l’échelle horizontale — ajoutez des instances sans sessions persistantes.

**Routage des modèles.** Toutes les requêtes ne nécessitent pas votre modèle (le plus performant et le plus coûteux) . Dirigez les requêtes simples — classification des intentions, réponses factuelles courtes — vers un modèle rapide de petite taille, et réservez le grand modèle aux véritables tâches de raisonnement. Le **Model Router** de Foundry peut le faire pour vous, ou vous pouvez implémenter vous-même un classificateur léger. Vous créerez la version personnalisée dans le laboratoire.

**Mise en cache des réponses.** De nombreuses requêtes d’assistance sont presque identiques (« comment réinitialiser mon mot de passe ? »). Mettez en cache les réponses aux questions fréquentes et fournissez-les sans appeler le modèle. Même un taux de succès du cache modeste réduit sensiblement les coûts et la latence.

**Concurrence et contrôle de la pression.** Les fournisseurs de modèles imposent des limites de débit. Limitez la concurrence, effectuez des tentatives avec un délai exponentiel et gérez les échecs avec élégance (une réponse en attente du type « nous nous en occupons » vaut mieux qu’une erreur 500).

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

Impossible d’exploiter ce que l’on ne voit pas. Comme expliqué dans la leçon 10, Microsoft Agent Framework émet des traces **OpenTelemetry** nativement — chaque appel de modèle, invocation d’outil et étape d’orchestration devient une étendue. En production, vous exportez ces étendues vers Microsoft Foundry (ou vers tout backend compatible avec OTel) afin de pouvoir :

- Suivre de bout en bout une réclamation client, à travers chaque appel de modèle et d’outil.
- Surveiller la latence p50/et la latence p95 ainsi que le coût par requête au fil du temps.
- Déclencher des alertes en cas de pics du taux d’erreur et d’anomalies de coût avant que vos utilisateurs (ou votre équipe financière) ne s’en aperçoivent.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-6-luna")
    # agent execution is traced automatically inside this span
```

Des attributs comme `customer.tier` et `routed.model` transforment un flot de traces en questions auxquelles on peut répondre (« les clients d’entreprise sont-ils trop souvent dirigés vers le petit modèle ? »).

## Optimisation des coûts

En production, les coûts des agents sont principalement dus aux jetons. Trois leviers, par ordre d’importance :

1. **Choisir un modèle de taille adaptée.** Un petit modèle qui franchit votre seuil d’évaluation coûte presque toujours moins cher qu’un grand modèle qui le franchit aussi. Servez-vous de l’évaluation pour *démontrer* que le petit modèle suffit, plutôt que de choisir par défaut le plus grand par excès de prudence.
2. **Router selon la complexité.** Comme indiqué plus haut, ne payez le tarif des grands modèles que pour les requêtes qui nécessitent leur capacité de raisonnement.
3. **Mettre largement en cache.** L’appel de modèle le moins cher est celui que vous ne faites jamais.

Les seuils d’évaluation et la maîtrise des coûts relèvent de la même démarche, envisagée sous deux angles : l’évaluation vous indique le *niveau de qualité minimal*, et le routage ainsi que la mise en cache vous permettent de rester au plus près de ce niveau en matière de *coût* que possible.

## Considérations relatives au déploiement en entreprise

**Gouvernance.** Les agents hébergés héritent du RBAC, de la sécurité du contenu et de la journalisation d’audit de Foundry. Attribuez à chaque agent une identité managée dotée des privilèges minimaux nécessaires — accès en lecture seule à la base de connaissances, accès limité à l’API de gestion des tickets, rien de plus.

**Intervention humaine.** Certaines actions ont trop de conséquences pour être entièrement automatisées — émettre un remboursement, supprimer un compte, transmettre un dossier à une équipe juridique. Microsoft Agent Framework prend en charge les outils **nécessitant une approbation** : l’agent propose l’action, son exécution est suspendue, une personne l’approuve ou la rejette, puis le workflow reprend. Vous avez découvert ce mécanisme dans la [leçon 6](../06-building-trustworthy-agents/README.md); ici, vous le déployez.

**MCP en production.** [MCP](../11-agentic-protocols/README.md) permet à votre agent d’utiliser des outils externes via une interface standard. En production, considérez chaque serveur MCP comme une frontière non fiable : verrouillez sa version, exécutez-le avec une identité aux accès limités, validez ses résultats et ne lui exposez jamais de secrets. Un serveur MCP est une dépendance, et les dépendances doivent être mises à jour, auditées et limitées en débit.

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

Ces trois diagrammes — développement, déploiement, exécution — représentent le même agent à trois étapes de sa vie. Le laboratoire qui suit vous guide dans sa création.

## Laboratoire pratique : un agent de support client prêt pour la production

Ouvrez [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) et suivez-le de bout en bout. Vous allez assembler un **agent de support client Contoso** intégrant tous les aspects de la production :

1. **Appels d’outils** — consulter l’état des commandes et ouvrir des tickets d’assistance.
2. **RAG** — répondre aux questions sur les politiques à partir d’une base de connaissances (Azure AI Search, avec une solution de repli en mémoire pour que le notebook fonctionne sans ressource Search).
3. **Mémoire** — se souvenir du client d’un tour de conversation à l’autre.
4. **Routage des modèles** — un classificateur de complexité dirige chaque requête vers un petit ou un grand modèle.
5. **Mise en cache des réponses** — les questions répétées reçoivent une réponse depuis le cache.
6. **Approbation humaine** — chaque remboursement est suspendu dans l’attente d’une décision, et les remboursements dépassant un seuil sont soumis à l’approbation d’une personne.
7. **Pipeline d’évaluation** — un petit jeu de tests hors ligne évalue l’agent et sert de critère de mise en production.
8. **Observabilité** — traçage OpenTelemetry autour de chaque requête.

### Présentation pas à pas

Le notebook est organisé de sorte que chaque préoccupation liée à la production soit présentée dans une section autonome et exécutable. Son élément central est le gestionnaire de requêtes combinant routage et mise en cache :

```python
async def handle_support_request(query: str, customer_id: str) -> str:
    # 1. Serve from cache when we can.
    cached = response_cache.get(normalize(query))
    if cached:
        return cached

    # 2. Route by complexity to control cost.
    model = "gpt-6-luna" if is_simple(query) else "gpt-5-mini"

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

Lisez chaque ligne — les mécanismes de base du notebook restent volontairement simples, afin que rien ne soit masqué derrière un appel de framework.

## Valider un agent déployé avec des tests de fumée

Le garde-fou d’évaluation ci-dessus s’exécute *hors ligne* sur votre objet agent. Une fois l’agent déployé en tant qu’agent hébergé, il vous faut une vérification supplémentaire, encore moins coûteuse : **le point de terminaison déployé répond-il réellement?**

Un déploiement « réussi » prouve uniquement que le plan de contrôle a accepté la définition — pas que l’agent répond. Une dépendance manquante, un mauvais routage vers le modèle ou une connexion expirée peuvent produire un déploiement signalé comme réussi, mais qui ne renvoie rien. Un **test de fumée** détecte cela en quelques secondes à chaque déploiement, sans le coût d’une évaluation complète.

Ce dépôt fournit un pipeline de test de fumée prêt à l’emploi, basé sur l’ [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action :

- **Catalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) contient des invites et des assertions pour l’agent d’assistance Contoso (des réponses aux questions sur les politiques fondées sur les documents, une recherche de commande, le respect du sujet et la continuité d’un échange à plusieurs tours). Les catalogues des agents des autres leçons se trouvent à côté — consultez [`tests/README.md`](../tests/README.md).
- **Workflow** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) se connecte avec Azure OIDC et envoie chaque invite par POST au point de terminaison Responses de l’agent ; le travail échoue si une assertion n’est pas satisfaite.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Exécutez-le depuis l’onglet **Actions** une fois votre agent déployé, en fournissant le point de terminaison de votre projet Foundry et le nom de l’agent. L’identité fédérée appelle le point de terminaison sans modifier l’agent : attribuez-lui le rôle **Foundry Agent Consumer** à l’agent ou au projet pour tester plusieurs agents. Voyez ces couches comme une pyramide : les tests de fumée vérifient si l’agent (est accessible et répond) s’exécutent à chaque déploiement, l’évaluation hors ligne vérifie si le résultat (est suffisamment bon pour être livré) s’exécute avant la mise en production et l’évaluation en ligne vérifie (comment il se comporte en conditions réelles) en continu.

## Vérification des connaissances

Vérifiez votre compréhension avant de passer au travail pratique.

**1. Quelle part représente approximativement « le modèle » dans un agent de production, et que représente le reste?**

<details>
<summary>Réponse</summary>

Le modèle ne constitue qu’une petite partie du système — on estime souvent qu’il représente environ 20 %. Le reste, c’est le socle opérationnel : hébergement et gestion des versions, identité et RBAC, état externalisé, gestion des défaillances, suivi des coûts, évaluation et contrôles avec intervention humaine. Le passage en production consiste surtout à construire tout ce qui se trouve *autour de* la boucle de raisonnement.
</details>

**2. Dans quels cas choisir un agent hébergé plutôt qu’un agent hébergé par le client?**

<details>
<summary>Réponse</summary>

Choisissez un agent hébergé si vous souhaitez conserver votre propre framework et votre boucle de raisonnement, tout en laissant Foundry gérer l’hébergement du conteneur, le point de terminaison, la mise à l’échelle, l’identité et l’observabilité. Vous restez responsable de votre code et de ses dépendances. Choisissez un agent hébergé par le client si ce code doit rester dans le processus de votre propre application ; choisissez un agent basé sur une invite si vous voulez également confier l’orchestration à Foundry.
</details>

**3. Pourquoi un agent évolutif doit-il être sans état dans la mémoire de son propre processus?**

<details>
<summary>Réponse</summary>

Ainsi, n’importe quelle instance peut traiter n’importe quelle requête, ce qui permet une mise à l’échelle horizontale sans affinité de session. L’état des conversations par utilisateur est externalisé dans un magasin de fils de discussion ou un service de mémoire. Si l’état résidait dans la mémoire du processus, vous le perdriez au redémarrage et ne pourriez pas répartir librement la charge.
</details>

**4. Quel problème le routage des modèles résout-il et quel est son lien avec l’évaluation?**

<details>
<summary>Réponse</summary>

Le routage envoie les requêtes simples à un modèle petit, rapide et peu coûteux, et réserve le grand modèle aux véritables tâches de raisonnement, ce qui permet de maîtriser à la fois la latence et le coût. Le lien avec l’évaluation, c’est que l’évaluation *prouve* que le petit modèle est assez performant pour une catégorie de requêtes — sans évaluation, le routage relève de la supposition.
</details>

**5. Qu’est-ce qu’un « garde-fou d’évaluation » et à quel moment intervient-il dans le cycle de vie?**

<details>
<summary>Réponse</summary>

Un garde-fou d’évaluation exécute un jeu de tests hors ligne sur une nouvelle version de l’agent et bloque le déploiement tant que le taux de réussite n’atteint pas le seuil fixé. Il intervient entre « versionner » et « déployer » dans le cycle de vie, faisant de la qualité une condition préalable à la mise en production plutôt qu’un élément vérifié après coup.
</details>

**6. Pourquoi faut-il considérer un serveur MCP comme une frontière non fiable en production?**

<details>
<summary>Réponse</summary>

Parce qu’il s’agit d’une dépendance externe appelée par votre agent. Vous devez fixer sa version, l’exécuter avec une identité aux autorisations limitées, valider ses sorties, limiter son débit et ne jamais lui exposer de secrets — appliquez-lui les mêmes précautions qu’à toute dépendance tierce. Ses sorties alimentent le raisonnement de votre agent ; lui faire confiance sans validation constitue donc un risque de sécurité.
</details>

**7. Quel changement a généralement le plus grand impact sur le coût d’un agent en production, et pourquoi?**

<details>
<summary>Réponse</summary>

Choisir un modèle de taille adaptée — le plus petit modèle qui réussit toujours votre garde-fou d’évaluation. Le coût est principalement déterminé par les jetons, et un modèle plus petit qui atteint le niveau de qualité requis coûte presque toujours moins cher qu’un modèle plus grand. La mise en cache et le routage réduisent ensuite encore les coûts, mais le choix du bon modèle de base a le plus grand effet initial.
</details>

**8. Quel rôle jouent les attributs de span tels que `customer.tier` et `routed.model` dans l’observabilité?**

<details>
<summary>Réponse</summary>

Ils transforment les traces brutes en questions métier auxquelles on peut répondre. Sans attributs, vous n’avez qu’un mur de spans ; avec eux, vous pouvez demander « les clients professionnels sont-ils trop souvent dirigés vers le petit modèle ? » ou « quel modèle traite nos requêtes les plus lentes ? ». Les attributs permettent de segmenter la télémétrie selon les dimensions importantes pour vos opérations.
</details>

## Travail pratique

À partir de l’agent d’assistance clientèle du laboratoire, renforcez-le pour un scénario précis : **un agent d’assistance à la facturation des abonnements d’une entreprise SaaS.**

Votre travail devra :

1. **Remplacer les outils** par des outils pertinents pour la facturation : `get_subscription_status`, `get_invoice`, et `issue_credit` (les crédits supérieurs à $50 nécessitent une approbation humaine).
2. **Ajouter trois documents RAG** portant sur la politique de remboursement, le cycle de facturation et la politique d’annulation de l’entreprise.
3. **Étendre le jeu d’évaluation** à au moins huit cas, dont au moins deux qui *devraient* déclencher le processus d’approbation humaine, puis confirmer que votre garde-fou d’évaluation réussit ou échoue correctement.
4. **Ajouter un rapport de coûts**: après avoir exécuté dix requêtes variées dans l’agent, indiquant le nombre de requêtes traitées par le petit modèle, par le grand modèle et depuis le cache.

Rédiger un court paragraphe (dans une cellule Markdown) expliquant la règle de routage des modèles choisie et comment vous la valideriez avec du trafic réel. Il n’y a pas de réponse unique : l’évaluation portera sur la cohérence avec laquelle vous reliez les préoccupations de production.

## Résumé

Dans cette leçon, vous avez fait passer un agent du stade de prototype à celui de production avec Microsoft Foundry :

- Le passage en production concerne surtout le **socle opérationnel** qui entoure le modèle : hébergement, identité, état, gestion des défaillances, coût, qualité et confiance.
- Vous avez découvert les trois **modèles de déploiement** — hébergé par le client, agents hébergés et workflows d’agent — et dans quels cas chacun convient.
- Vous avez parcouru le **cycle de vie de l’agent**, où l’évaluation hors ligne **sert de garde-fou avant la mise en production** et où l’observabilité en ligne permet de réintégrer les défaillances dans le jeu de tests.
- Vous avez appliqué des **stratégies de mise à l’échelle** — conception sans état, routage des modèles, mise en cache et concurrence limitée — et les avez associées à l’ **optimisation des coûts**.
- Vous avez intégré des **contrôles d’entreprise**: : RBAC, approbation avec intervention humaine et intégration MCP sécurisée pour la production.
- Vous avez construit un **agent d’assistance clientèle prêt pour la production** qui réunit toutes ces préoccupations dans du code exécutable.

La prochaine leçon suit le parcours inverse : au lieu de faire passer les agents à l’échelle dans le cloud, vous les ferez *redescendre* sur la machine d’un seul développeur, où ils s’exécuteront entièrement en local.

## Ressources supplémentaires

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Documentation Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Présentation du service Microsoft Foundry Agent</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router dans Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Prêt à passer en production ?

Vous avez découvert le socle opérationnel d’un agent de production : modèles de déploiement, garde-fous d’évaluation, observabilité, maîtrise des coûts et mesures de protection pour les entreprises. Les leçons 17 et 18 poursuivent ce cours avec les agents locaux et la sécurité des agents. Pour suivre séparément un parcours de production complet qui réunit ces pratiques autour d’un seul agent, découvrez :

**[Créer des agents IA, de zéro à la production](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** est conçu pour être suivi dans l’ordre, à partir d’un seul exemple : un **agent d’intégration des développeurs**. Il accompagne cet agent tout au long du cycle de vie :

- **Concevoir**, puis **construire** avec Microsoft Agent Framework.
- **Évaluer** dans Microsoft Foundry, selon le même principe de garde-fou avant mise en production que celui utilisé dans cette leçon.
- **Déployer** en tant qu’agent hébergé et le préparer à la production : gouvernance, mémoire, boîte à outils via MCP et A2A.

Ce cours relie les préoccupations de production abordées ici tout au long du cycle de vie d’un agent.

## Leçon précédente

[Créer des agents capables d’utiliser un ordinateur (CUA)](../15-browser-use/README.md)

## Leçon suivante

[Créer des agents IA locaux](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->