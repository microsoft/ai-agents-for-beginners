# Déploiement d'agents évolutifs avec Microsoft Foundry

![Déploiement d'agents évolutifs](../../../translated_images/fr/lesson-16-thumbnail.d78cace536bc5d50.webp)

Jusqu'à présent dans ce cours, vous avez construit des agents qui s'exécutent sur votre ordinateur portable, à l'intérieur d'un notebook, pilotés par `az login` et une poignée de variables d'environnement. C'est exactement la bonne façon d'apprendre. Ce n'est pas la bonne façon d'exécuter un agent dont des milliers de clients dépendent à 3 heures du matin.

Cette leçon porte sur l'écart entre « ça marche sur ma machine » et « ça marche, de manière fiable et abordable, en production ». Nous réduisons cet écart en utilisant **Microsoft Foundry** et le **Microsoft Foundry Agent Service**, et nous le faisons en construisant un véritable agent de support client qui dispose d'outils, de récupération, de mémoire, d'évaluation et de surveillance.

## Introduction

Cette leçon couvrira :

- La différence entre un **agent prototype** et un **agent déployé**, et pourquoi la transition porte surtout sur tout ce qui entoure* le modèle.
- **Modèles de déploiement** pour les agents : hébergement client, hébergement en service (agents hébergés) et orchestration par workflow.
- Le **cycle de vie de l'agent** sur Microsoft Foundry — création, version, déploiement, évaluation, observation, retrait.
- **Stratégies d'évolutivité** : routage des modèles, mise en cache, concurrence et conception sans état.
- **Observabilité** avec OpenTelemetry et traçage Foundry.
- **Optimisation des coûts** par sélection de modèle, routage et barrières d’évaluation.
- **Considérations d'entreprise** : gouvernance, approbation humaine, et exécution sécurisée des serveurs MCP en production.

## Objectifs d'apprentissage

Après avoir terminé cette leçon, vous saurez comment :

- Choisir le bon modèle de déploiement pour une charge de travail d'agent donnée.
- Déployer un agent sur le Microsoft Foundry Agent Service afin qu'il soit versionné, gouverné et observable.
- Instrumenter un agent pour le traçage et connecter une pipeline d'évaluation qui s'exécute avant chaque version.
- Appliquer le routage et la mise en cache des modèles pour maîtriser la latence et le coût à l’échelle.
- Ajouter une barrière d'approbation humaine pour les actions à haut risque et intégrer un serveur MCP de façon sécurisée en production.

## Prérequis

Cette leçon suppose que vous avez terminé les leçons précédentes et que vous êtes à l'aise avec :

- Construire des agents avec le [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (leçon 14).
- [Utilisation d'outils](../04-tool-use/README.md) (leçon 4) et [Agentic RAG](../05-agentic-rag/README.md) (leçon 5).
- [Mémoire de l'agent](../13-agent-memory/README.md) (leçon 13) et [Protocoles Agents / MCP](../11-agentic-protocols/README.md) (leçon 11).
- [Observabilité et Évaluation](../10-ai-agents-production/README.md) (leçon 10) — cette leçon s'en appuie directement.

Vous aurez également besoin de :

- Un **abonnement Azure** et un **projet Microsoft Foundry** avec au moins un modèle de chat déployé.
- L’**Azure CLI** authentifié (`az login`).
- Python 3.12+ et les packages du dépôt [`requirements.txt`](../../../requirements.txt).

## Du prototype à la production : ce qui change réellement

Un agent prototype et un agent de production partagent la même boucle centrale — raisonner, appeler les outils, répondre. Ce qui change, c’est tout ce qui entoure cette boucle. Le modèle représente peut-être 20 % d’un agent en production ; les autres 80 % forment le squelette opérationnel.

| Préoccupation | Prototype | Production |
| --- | --- | --- |
| **Hébergement** | S'exécute dans votre notebook | S'exécute en tant que service hébergé, versionné et déployé progressivement |
| **Identité** | Votre jeton `az login` | Identité gérée avec RBAC ciblé |
| **État** | En mémoire, perdu au redémarrage | Externalisé (magasin de threads, service mémoire) |
| **Défaillance** | Vous voyez la trace d'erreur | Réessais, solutions de repli, boîte aux lettres morte, alertes |
| **Coût** | « C’est quelques centimes » | Suivi par requête, routage, mise en cache, budgétisation |
| **Qualité** | Vous évaluez visuellement la sortie | Évalué automatiquement avant chaque version |
| **Confiance** | Vous approuvez chaque action | Politique + intervention humaine pour les actions risquées |

Gardez ce tableau en tête. Chaque section ci-dessous correspond à une de ces lignes.

## Modèles de déploiement des agents

Il existe trois modèles que vous utiliserez, souvent en combinaison.

Avant de choisir un environnement d'exécution en production, comparez les [types d'agents Microsoft en un coup d'œil dans la leçon 02](../../../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Choisissez un agent Foundry prompt lorsque le modèle, les instructions et les outils suffisent, ou un agent hébergé lorsque vous avez besoin de votre propre framework, état, middleware ou orchestration multi-agent. Un agent prompt avec le système Microsoft Copilot (aperçu) ajoute la gestion multi-étapes des fichiers, outils et compétences, mais Microsoft ne recommande pas cet aperçu pour les charges en production. Le système est un choix d'exécution pour un agent prompt, pas un type d'agent distinct.

### 1. Agents hébergés côté client

L'objet agent vit à l'intérieur *de votre* processus d'application. Votre code appelle directement le fournisseur de modèle ; la boucle de raisonnement s'exécute dans votre service. C’est ce que chaque leçon précédente a fait.

- **À utiliser lorsque** vous avez besoin d'un contrôle total de la boucle, d'un middleware personnalisé ou que vous intégrez l'agent dans un backend existant.
- **Inconvénient** : vous gérez vous-même la montée en charge, l’état et la résilience.

### 2. Agents hébergés (Foundry Agent Service)

Emballez votre propre code et framework d’agent dans un conteneur. Votre code possède la boucle de raisonnement et l'orchestration ; Foundry exécute le conteneur et fournit le point de terminaison, l'identité, la montée en charge et l'observabilité. C’est différent d’un agent prompt, où Foundry possède aussi l'orchestration.

- **À utiliser lorsque** vous avez besoin de votre propre framework, état, middleware ou orchestration multi-agent avec hébergement géré par Foundry.
- **Inconvénient** : vous maintenez toujours votre logique d'agent et vos dépendances, même si Foundry gère l'hébergement.

### 3. Workflows d'agents

Plusieurs agents (et outils) sont composés en graphique avec un flux de contrôle explicite — étapes séquentielles, branches, nœuds d'approbation humaine et points de contrôle durables pouvant suspendre et reprendre. C’est la capacité **Workflows** du Microsoft Agent Framework appliquée à l’échelle de déploiement.

- **À utiliser lorsque** une tâche unique couvre plusieurs agents spécialisés ou nécessite une étape d’approbation intermédiaire.
- **Inconvénient** : plus de composants mobiles ; nécessite une observabilité au niveau de l'orchestration.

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

## Le cycle de vie de l'agent sur Microsoft Foundry

Déployer un agent n’est pas un `push` unique. C’est une boucle, et elle ressemble beaucoup à un cycle de sortie logicielle parce que c’en est exactement un.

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

L’idée clé, reprise de la [leçon 10](../10-ai-agents-production/README.md) : **l’évaluation hors ligne est une barrière, pas une réflexion après coup.** Une nouvelle version d’agent n'est pas livrée à moins qu'elle ne franchisse vos seuils d’évaluation. L’observabilité en ligne alimente ensuite les échecs du monde réel dans votre jeu de tests hors ligne. C’est toute la boucle.

## Stratégies d’évolutivité

Faire évoluer un agent est différent de faire évoluer une API web sans état, car chaque requête peut déclencher plusieurs appels coûteux de modèles et d’outils. Quatre techniques portent la plupart de la charge.

**Gestion des requêtes sans état.** Ne conservez aucun état par utilisateur en mémoire de votre processus. Persistez les fils de conversation dans le magasin de threads de Foundry ou un service de mémoire pour que n’importe quelle instance puisse gérer n’importe quelle requête. C’est ce qui vous permet de monter en charge horizontalement — ajoutez des instances, pas de sessions collantes.

**Routage des modèles.** Toutes les requêtes n’ont pas besoin de votre modèle le plus performant (et le plus coûteux). Orientez les requêtes simples — classification d’intention, réponses factuelles courtes — vers un petit modèle rapide, et réservez le grand modèle au vrai raisonnement. Le **Model Router** de Foundry peut le faire pour vous, ou vous pouvez implémenter vous-même un classificateur léger. Vous construirez la version DIY en laboratoire.

**Mise en cache des réponses.** Beaucoup de questions de support sont quasi-duplicates (« comment réinitialiser mon mot de passe ? »). Mettez en cache les réponses aux questions courantes et servez-les sans solliciter le modèle. Même un taux de cache modeste réduit sensiblement le coût et la latence.

**Concurrence et régulation de pression.** Les fournisseurs de modèles ont des limites de débit. Limitez votre concurrence, utilisez des réessais avec backoff exponentiel et échouez avec élégance (une réponse en file d'attente « nous y travaillons » vaut mieux qu’une erreur 500).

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

On ne peut pas exploiter ce que l’on ne voit pas. Comme vu dans la leçon 10, le Microsoft Agent Framework émet nativement des traces **OpenTelemetry** — chaque appel de modèle, invocation d’outil et étape d’orchestration devient un span. En production, vous exportez ces spans vers Microsoft Foundry (ou tout backend compatible OTel) pour pouvoir :

- Tracer une plainte client unique de bout en bout à travers chaque appel de modèle et d’outil.
- Surveiller la latence p50/p95 et le coût par requête dans le temps.
- Alerter sur des pics d’erreur et anomalies de coûts avant que vos utilisateurs (ou votre équipe financière) ne les remarquent.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Des attributs comme `customer.tier` et `routed.model` transforment un mur de traces en questions auxquelles on peut répondre (« les clients entreprise sont-ils trop souvent dirigés vers le petit modèle ? »).

## Optimisation des coûts

Le coût des agents en production est dominé par les jetons. Trois leviers, par ordre d'impact :

1. **Adapter la taille du modèle.** Un petit modèle qui franchit votre barrière d’évaluation est presque toujours moins cher qu’un grand qui passe aussi. Utilisez l’évaluation pour *prouver* que le petit modèle est suffisamment bon, plutôt que de choisir par défaut le plus grand par précaution.
2. **Routage selon la complexité.** Comme ci-dessus — ne payez les prix élevés du grand modèle que pour les requêtes qui nécessitent son raisonnement.
3. **Mise en cache agressive.** L’appel de modèle le moins cher est celui que vous ne faites jamais.

Barrières d’évaluation et contrôle des coûts sont la même discipline vue sous deux angles : l’évaluation vous donne le *plancher de qualité*, le routage et la mise en cache vous maintiennent aussi près que possible du *coût* de ce plancher.

## Considérations d’entreprise pour le déploiement

**Gouvernance.** Les agents hébergés héritent du RBAC, de la sécurité du contenu et de l'audit des logs de Foundry. Attribuez à chaque agent une identité gérée avec le moindre privilège nécessaire — accès en lecture seule à la base de connaissances, accès ciblé à l’API de tickets, rien de plus.

**Intervention humaine.** Certaines actions sont trop critiques pour être automatisées directement — émettre un remboursement, supprimer un compte, escalader à une équipe juridique. Le Microsoft Agent Framework prend en charge les outils **requérant une approbation** : l’agent propose l’action, l’exécution est suspendue, un humain approuve ou rejette, puis le workflow reprend. Vous avez vu le primitif dans la [leçon 6](../06-building-trustworthy-agents/README.md) ; ici vous le déployez.

**MCP en production.** [MCP](../11-agentic-protocols/README.md) permet à votre agent d’utiliser des outils externes via une interface standard. En production, traitez chaque serveur MCP comme une frontière non fiable : fixez la version serveur, exécutez-le avec une identité ciblée, validez ses sorties et ne lui donnez jamais accès aux secrets. Un serveur MCP est une dépendance, et les dépendances sont patchées, auditées et limitées en débit.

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

Ces trois diagrammes — développement, déploiement, exécution — représentent le même agent à trois étapes de sa vie. Le laboratoire suivant vous guide pour le construire.

## Laboratoire pratique : un agent de support client prêt pour la production

Ouvrez [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) et suivez-le de bout en bout. Vous assemblerez un **agent de support client Contoso** avec toutes les préoccupations de production intégrées :

1. **Appels d'outils** — consultation du statut des commandes et ouverture de tickets de support.
2. **RAG** — répondre aux questions de politique à partir d'une base de connaissances (Azure AI Search, avec un fallback en mémoire pour que le notebook fonctionne sans ressource Search).
3. **Mémoire** — se souvenir du client au fil de la conversation.
4. **Routage des modèles** — un classificateur de complexité oriente chaque requête vers un petit ou grand modèle.
5. **Mise en cache des réponses** — les questions répétées sont servies depuis le cache.
6. **Approbation humaine** — les remboursements au-delà d’un seuil attendent une validation humaine.
7. **Pipeline d’évaluation** — un petit jeu de tests hors ligne note l'agent et sert de barrière de sortie.
8. **Observabilité** — traçage OpenTelemetry autour de chaque requête.

### Parcours guidé

Le notebook est organisé de sorte que chaque préoccupation de production soit une section autonome et exécutable. Le cœur est le gestionnaire de requêtes combinant routage et mise en cache :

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

La barrière d’évaluation qui protège une version ressemble à ceci :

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

Lisez chaque ligne — le notebook maintient délibérément les primitives petites pour que rien ne soit caché derrière un appel framework.

## Validation d’un agent déployé par tests de fumée

La barrière d’évaluation ci-dessus s’exécute *hors ligne* contre votre objet agent. Une fois l’agent déployé comme agent hébergé, il faut une vérification supplémentaire, encore moins coûteuse : **le point de terminaison déployé répond-il réellement ?**

Un déploiement « réussi » prouve seulement que le plan de contrôle a accepté la définition — cela ne prouve pas que l’agent répond. Une dépendance manquante, un mauvais routage de modèle ou une connexion expirée peuvent laisser un déploiement vert qui ne renvoie rien. Un **test de fumée** détecte cela en secondes, à chaque déploiement, sans le coût d’une évaluation complète.

Ce dépôt livre une pipeline de test de fumée prête à l’emploi basée sur l'action GitHub [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) :

- **Catalogue** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) contient des invites et des assertions pour l'agent de support Contoso (réponses de politique fondées, recherche de commande, rester dans le sujet, et continuité de fil multi-tours). Les catalogues pour les agents d'autres leçons cohabitent avec celui-ci — voir [`tests/README.md`](../tests/README.md).
- **Flux de travail** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) se connecte avec Azure OIDC et POSTe chaque invite au point de terminaison Responses de l'agent, échouant la tâche en cas de violation d'une assertion.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Lancez-le depuis l'onglet **Actions** une fois que votre agent est déployé, en fournissant le point de terminaison de votre projet Foundry et le nom de l'agent. L'identité fédérée doit avoir le rôle **Azure AI User** au niveau du projet Foundry. Pensez à ces couches comme une pyramide : les tests rapides (accessible et répond-il ?) s'exécutent à chaque déploiement, l'évaluation hors ligne (suffisamment bon pour la production ?) s'exécute avant la promotion, et l'évaluation en ligne (comment se comporte-t-il en conditions réelles ?) s'exécute en continu.

## Vérification des connaissances

Testez votre compréhension avant de passer à l'exercice.

**1. Quelle part environ du travail d'un agent en production revient "au modèle", et qu'est-ce qui constitue le reste ?**

<details>
<summary>Réponse</summary>

Le modèle représente une minorité du système — souvent cité comme environ 20%. Le reste est le squelette opérationnel : hébergement et gestion des versions, identité et RBAC, état externalisé, gestion des pannes, suivi des coûts, évaluation et contrôles humains en boucle. Passer en production consiste principalement à construire tout *autour* de la boucle de raisonnement.
</details>

**2. Quand choisiriez-vous un agent hébergé plutôt qu'un agent hébergé côté client ?**

<details>
<summary>Réponse</summary>

Choisissez un agent hébergé lorsque vous souhaitez conserver votre propre framework et boucle de raisonnement pendant que Foundry gère l'hébergement des conteneurs, le point de terminaison, la montée en charge, l'identité et l'observabilité. Vous conservez votre code et vos dépendances. Choisissez un agent hébergé côté client quand ce code doit rester dans votre propre processus applicatif ; choisissez un agent prompt quand vous voulez que Foundry prenne aussi en charge l'orchestration.
</details>

**3. Pourquoi un agent scalable doit-il être sans état dans sa propre mémoire de processus ?**

<details>
<summary>Réponse</summary>

Pour que n'importe quelle instance puisse traiter n'importe quelle requête, ce qui permet la scalabilité horizontale sans sessions persistantes. L'état des conversations par utilisateur est externalisé dans un magasin de fils ou un service de mémoire. Si l'état vivait en mémoire de processus, vous le perdriez au redémarrage et ne pourriez pas distribuer librement la charge.
</details>

**4. Quel problème résout le routage du modèle, et quel lien cela a-t-il avec l'évaluation ?**

<details>
<summary>Réponse</summary>

Le routage envoie les requêtes simples à un petit modèle peu coûteux et rapide et réserve le grand modèle pour un vrai raisonnement, contrôlant la latence et le coût. Cela a un rapport avec l’évaluation car celle-ci est ce qui *prouve* que le petit modèle est assez bon pour une catégorie de requêtes — un routage sans évaluation est une supposition.
</details>

**5. Qu'est-ce qu'une "passerelle d'évaluation" et où se situe-t-elle dans le cycle de vie ?**

<details>
<summary>Réponse</summary>

Une passerelle d'évaluation exécute un jeu de tests hors ligne sur une nouvelle version d'agent et bloque le déploiement à moins que le taux de réussite ne dépasse un seuil. Elle se situe entre "version" et "déploiement" dans le cycle de vie, faisant de la qualité une condition préalable à la mise en production plutôt qu'une vérification a posteriori.
</details>

**6. Pourquoi un serveur MCP doit-il être traité comme une frontière non fiable en production ?**

<details>
<summary>Réponse</summary>

Parce qu'il s'agit d'une dépendance externe que votre agent appelle. Vous devez verrouiller sa version, l'exécuter avec une identité limitée, valider ses sorties, limiter son débit, et ne jamais lui exposer de secrets — la même discipline que vous appliqueriez à toute dépendance tierce. Ses sorties alimentent le raisonnement de votre agent, donc une confiance non validée est un risque de sécurité.
</details>

**7. Quel changement unique a généralement le plus grand impact sur le coût d'un agent en production, et pourquoi ?**

<details>
<summary>Réponse</summary>

Ajuster la taille du modèle — utiliser le plus petit modèle qui passe encore votre passerelle d’évaluation. Le coût est dominé par les jetons, et un modèle plus petit qui atteint le niveau de qualité est presque toujours moins cher qu'un modèle plus grand. La mise en cache et le routage réduisent ensuite le coût, mais choisir le bon modèle de base a le plus grand effet de premier ordre.
</details>

**8. Quel rôle jouent les attributs de span comme `customer.tier` et `routed.model` dans l'observabilité ?**

<details>
<summary>Réponse</summary>

Ils transforment les traces brutes en questions métier exploitables. Sans attributs, vous avez un mur de spans ; avec eux, vous pouvez demander "les clients entreprises sont-ils trop souvent routés vers le petit modèle ?" ou "quel modèle gère nos requêtes les plus lentes ?" Les attributs servent à découper la télémétrie selon les dimensions essentielles à votre exploitation.
</details>

## Exercice

Prenez l'agent de support client du laboratoire et renforcez-le pour un scénario précis : **un agent de support pour facturation des abonnements d'une entreprise SaaS.**

Votre soumission doit :

1. **Remplacer les outils** par ceux pertinents à la facturation : `get_subscription_status`, `get_invoice`, et `issue_credit` (les crédits supérieurs à 50 $ requièrent une validation humaine).
2. **Ajouter trois documents RAG** couvrant la politique de remboursement, le cycle de facturation et la politique d'annulation de l'entreprise.
3. **Étendre le jeu d'évaluation** à au moins huit cas, incluant au moins deux qui *devraient* déclencher le chemin d'approbation humaine, et confirmer que votre passerelle d'évaluation valide ou rejette correctement.
4. **Ajouter un rapport de coûts** : après avoir fait passer dix requêtes mixtes à l'agent, imprimer combien sont allées au petit modèle, combien au grand modèle, et combien ont été servies depuis le cache.

Rédigez un paragraphe court (dans une cellule markdown) expliquant quelle règle de routage de modèle vous avez choisie et comment vous la valideriez avec du trafic réel. Il n'y a pas une seule réponse correcte — vous êtes évalué sur la cohérence du lien entre les préoccupations de production.

## Résumé

Dans cette leçon, vous avez fait passer un agent du prototype à la production avec Microsoft Foundry :

- Le passage en production concerne surtout le **squelette opérationnel** autour du modèle — hébergement, identité, état, gestion des pannes, coûts, qualité et confiance.
- Vous avez appris les trois **patterns de déploiement** — client-hosted, Hosted Agents et Agent Workflows — et quand chacun s'applique.
- Vous avez parcouru le **cycle de vie de l'agent**, où l’évaluation hors ligne **sert de passerelle de livraison** et l'observabilité en ligne intègre les échecs dans le jeu de tests.
- Vous avez appliqué des **stratégies de mise à l'échelle** — conception sans état, routage de modèles, mise en cache et concurrence bornée — et lié cela à **l'optimisation des coûts**.
- Vous avez intégré des **contrôles entreprise** : RBAC, validation humaine en boucle, et intégration MCP sûre en production.
- Vous avez construit un **agent de support client prêt pour la production** qui lie toutes ces préoccupations dans du code exécutable.

La leçon suivante prend le chemin inverse: au lieu de monter les agents dans le cloud, vous les ferez *descendre* sur une machine développeur unique et les exécuterez entièrement localement.

## Ressources supplémentaires

- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Documentation Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/agents/overview" target="_blank">Présentation du Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/ai-foundry/openai/concepts/model-router" target="_blank">Model Router dans Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">Action GitHub AI Smoke Test</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Leçon précédente

[Construire des agents d'utilisation informatique (CUA)](../15-browser-use/README.md)

## Leçon suivante

[Créer des agents Ia localement](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->