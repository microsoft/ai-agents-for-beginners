# Agents IA en production : observabilité et évaluation

[![Agents IA en production](../../../translated_images/fr/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

À mesure que les agents IA passent du stade de prototypes expérimentaux à celui d’applications concrètes, il devient important de pouvoir comprendre leur comportement, surveiller leurs performances et évaluer systématiquement leurs résultats.

## Objectifs d’apprentissage

À l’issue de cette leçon, vous saurez/comprendre :
- Les concepts fondamentaux de l’observabilité et de l’évaluation des agents
- Les techniques permettant d’améliorer les performances, les coûts et l’efficacité des agents
- Quoi évaluer et comment évaluer systématiquement vos agents IA
- Comment maîtriser les coûts lors du déploiement d’agents IA en production
- Comment instrumenter les agents créés avec Microsoft Agent Framework

L’objectif est de vous donner les connaissances nécessaires pour transformer vos agents « boîte noire » en systèmes transparents, maîtrisables et fiables.

_**Remarque:** Il est important de déployer des agents IA sûrs et dignes de confiance. Consultez également la leçon [Créer des agents IA dignes de confiance](../06-building-trustworthy-agents/README.md) .._

## Traces et spans

Les outils d’observabilité tels que [Langfuse](https://langfuse.com/) ou [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) représentent généralement les exécutions des agents sous forme de traces et de spans.

- **Une trace** représente une tâche complète de l’agent, du début à la fin (comme le traitement d’une requête utilisateur).
- **Les spans** sont les étapes individuelles d’une trace (comme l’appel à un modèle de langage ou la récupération de données).

![Arborescence de traces dans Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Sans observabilité, un agent IA peut donner l’impression d’être une « boîte noire » : son état interne et son raisonnement sont opaques, ce qui rend difficile le diagnostic des problèmes ou l’optimisation des performances. Avec l’observabilité, les agents deviennent des « boîtes de verre » qui offrent la transparence essentielle pour instaurer la confiance et garantir qu’ils fonctionnent comme prévu. 

## Pourquoi l’observabilité est importante en production

Le passage des agents IA à la production entraîne de nouveaux défis et exigences. L’observabilité n’est plus un simple « plus », mais une capacité essentielle :

*   **Débogage et analyse des causes profondes**: Lorsqu’un agent échoue ou produit un résultat inattendu, les outils d’observabilité fournissent les traces nécessaires pour localiser l’origine de l’erreur. C’est particulièrement important pour les agents complexes qui peuvent impliquer plusieurs appels à des LLM, des interactions avec des outils et une logique conditionnelle.
*   **Gestion de la latence et des coûts**: Les agents IA s’appuient souvent sur des LLM et d’autres API externes facturés par jeton ou par appel. L’observabilité permet un suivi précis de ces appels et aide à repérer les opérations excessivement lentes ou coûteuses. Les équipes peuvent ainsi optimiser les invites, choisir des modèles plus efficaces ou repenser les flux de travail afin de maîtriser les coûts d’exploitation et d’offrir une bonne expérience utilisateur.
*   **Confiance, sécurité et conformité**: Dans de nombreuses applications, il est important de veiller à ce que les agents se comportent de manière sûre et éthique. L’observabilité fournit une piste d’audit des actions et des décisions de l’agent. Celle-ci peut servir à détecter et à atténuer des problèmes tels que l’injection d’invite, la génération de contenu préjudiciable ou la mauvaise gestion d’informations permettant d’identifier une personne (PII). Par exemple, vous pouvez examiner les traces pour comprendre pourquoi un agent a donné une certaine réponse ou utilisé un outil précis.
*   **Boucles d’amélioration continue**: Les données d’observabilité constituent le fondement d’un processus de développement itératif. En surveillant les performances des agents en conditions réelles, les équipes peuvent repérer les points à améliorer, recueillir des données pour affiner les modèles et valider l’impact des changements. Cela crée une boucle de rétroaction où les enseignements tirés de l’évaluation en ligne en production orientent l’expérimentation et l’amélioration hors ligne, ce qui permet d’améliorer progressivement les performances des agents.

## Principales métriques à suivre

Pour surveiller et comprendre le comportement des agents, il convient de suivre une série de métriques et de signaux. Les métriques précises peuvent varier selon l’objectif de l’agent, mais certaines sont importantes dans tous les cas.

Voici quelques-unes des métriques les plus couramment surveillées par les outils d’observabilité :

**Latence:** À quelle vitesse l’agent répond-il ? Les longs délais d’attente nuisent à l’expérience utilisateur. Vous devriez mesurer la latence des tâches et des étapes individuelles en traçant les exécutions de l’agent. Par exemple, un agent qui met 20 secondes à effectuer tous ses appels de modèle pourrait être accéléré en utilisant un modèle plus rapide ou en exécutant les appels de modèle en parallèle.

**Coûts:** Quel est le coût par exécution de l’agent ? Les agents IA s’appuient sur des appels à des LLM facturés par jeton ou sur des API externes. Une utilisation fréquente des outils ou de nombreuses invites peuvent rapidement faire grimper les coûts. Par exemple, si un agent appelle un LLM cinq fois pour obtenir une amélioration marginale de la qualité, vous devez déterminer si le coût est justifié ou si vous pourriez réduire le nombre d’appels ou utiliser un modèle moins cher. La surveillance en temps réel peut aussi aider à repérer les hausses inattendues (par exemple, des bogues provoquant des boucles d’appels API excessives).

**Erreurs de requête:** Combien de requêtes l’agent a-t-il échoué à traiter ? Cela peut inclure des erreurs d’API ou des échecs d’appels d’outils. Pour rendre votre agent plus robuste en production, vous pouvez ensuite configurer des solutions de repli ou des tentatives de nouvelle exécution. Par exemple, si le fournisseur de LLM A est indisponible, vous basculez vers le fournisseur de LLM B comme solution de secours.

**Commentaires des utilisateurs:** La mise en place d’évaluations directes par les utilisateurs fournit des informations précieuses. Cela peut inclure des évaluations explicites (👍 pouce levé/👎 pouce baissé, ⭐ de 1 à 5 étoiles) ou des commentaires textuels. Des commentaires négatifs répétés devraient vous alerter, car ils indiquent que l’agent ne fonctionne pas comme prévu. 

**Commentaires implicites des utilisateurs:** Le comportement des utilisateurs fournit des commentaires indirects, même en l’absence d’évaluations explicites. Cela peut inclure la reformulation immédiate d’une question, des requêtes répétées ou un clic sur un bouton de nouvelle tentative. Par exemple, si vous constatez que les utilisateurs posent plusieurs fois la même question, cela indique que l’agent ne fonctionne pas comme prévu.

**Précision:** À quelle fréquence l’agent produit-il des résultats corrects ou souhaitables ? La définition de la précision varie (par exemple, exactitude dans la résolution de problèmes, précision de la recherche d’informations, satisfaction des utilisateurs). La première étape consiste à définir à quoi ressemble la réussite pour votre agent. Vous pouvez suivre la précision au moyen de vérifications automatisées, de scores d’évaluation ou d’étiquettes d’achèvement des tâches. Par exemple, en marquant les traces comme « réussies » ou « échouées ». 

**Métriques d’évaluation automatisée:** Vous pouvez également configurer des évaluations automatisées. Par exemple, vous pouvez utiliser un LLM pour noter le résultat de l’agent, notamment pour déterminer s’il est utile, exact ou non. Plusieurs bibliothèques open source permettent aussi d’évaluer différents aspects de l’agent. Par exemple, [RAGAS](https://docs.ragas.io/) pour les agents RAG ou [LLM Guard](https://github.com/protectai/llm-guard) pour détecter le langage préjudiciable ou l’injection d’invite. 

En pratique, la combinaison de ces métriques offre la meilleure couverture de l’état de santé d’un agent IA. Dans le cahier d’exemples de ce chapitre, [cahier d’exemples](./code_samples/10-expense_claim-demo.ipynb), nous verrons à quoi ressemblent ces métriques dans des exemples concrets, mais nous allons d’abord découvrir le déroulement habituel d’un processus d’évaluation.

## Instrumenter votre agent

Pour recueillir des données de traçage, vous devrez instrumenter votre code. L’objectif est d’instrumenter le code de l’agent afin qu’il émette des traces et des métriques pouvant être capturées, traitées et visualisées par une plateforme d’observabilité.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) s’est imposé comme une norme du secteur pour l’observabilité des LLM. Il fournit un ensemble d’API, de SDK et d’outils permettant de générer, de collecter et d’exporter des données de télémétrie. 

Il existe de nombreuses bibliothèques d’instrumentation qui enveloppent les frameworks d’agents existants et facilitent l’exportation des spans OpenTelemetry vers un outil d’observabilité. Microsoft Agent Framework intègre OpenTelemetry de manière native. Voici un exemple d’instrumentation d’un agent MAF :

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Le [cahier d’exemples](./code_samples/10-expense_claim-demo.ipynb) de ce chapitre montrera comment instrumenter votre agent MAF.

**Création manuelle de spans:** Les bibliothèques d’instrumentation constituent une bonne base, mais il est souvent nécessaire d’obtenir des informations plus détaillées ou personnalisées. Vous pouvez créer manuellement des spans pour ajouter une logique applicative personnalisée. Plus important encore, vous pouvez enrichir les spans créés automatiquement ou manuellement avec des attributs personnalisés (également appelés balises ou métadonnées). Ces attributs peuvent inclure des données spécifiques à l’entreprise, des calculs intermédiaires ou tout contexte utile au débogage ou à l’analyse, tel que `user_id`, `session_id`, ou `model_version`.

Exemple de création manuelle de traces et de spans avec le [SDK Python de Langfuse](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Évaluation des agents

L’observabilité nous fournit des métriques, mais l’évaluation consiste à analyser ces données (et à effectuer des tests) pour déterminer dans quelle mesure un agent IA fonctionne et comment l’améliorer. En d’autres termes, une fois que vous disposez de ces traces et métriques, comment les utiliser pour évaluer l’agent et prendre des décisions ? 

Une évaluation régulière est importante, car les agents IA sont souvent non déterministes et peuvent évoluer (à la suite de mises à jour ou d’une dérive du comportement du modèle) – sans évaluation, vous ne sauriez pas si votre « agent intelligent » fait réellement bien son travail ou si ses performances ont régressé.

Il existe deux catégories d’évaluation des agents IA : **l’évaluation en ligne** et **l’évaluation hors ligne**. Les deux sont utiles et complémentaires. Nous commençons généralement par l’évaluation hors ligne, qui constitue l’étape minimale nécessaire avant le déploiement d’un agent.

### Évaluation hors ligne

![Éléments d’un jeu de données dans Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Elle consiste à évaluer l’agent dans un environnement contrôlé, généralement à l’aide de jeux de données de test plutôt que de requêtes d’utilisateurs réels. Vous utilisez des jeux de données sélectionnés pour lesquels vous connaissez le résultat attendu ou le comportement correct, puis vous y exécutez votre agent. 

Par exemple, si vous avez créé un agent chargé de résoudre des problèmes mathématiques formulés sous forme d’énoncés, vous pourriez disposer d’un [jeu de données de test](https://huggingface.co/datasets/openai/gsm8k) composé de 100 problèmes dont les réponses sont connues. L’évaluation hors ligne est souvent effectuée pendant le développement (et peut faire partie des pipelines d’intégration continue/et de livraison continue) pour vérifier les améliorations ou prévenir les régressions. Son avantage est qu’elle est **reproductible et permet d’obtenir des métriques de précision claires, puisque vous disposez des réponses de référence**. Vous pouvez également simuler des requêtes d’utilisateurs et comparer les réponses de l’agent à des réponses idéales, ou utiliser des métriques automatisées comme indiqué ci-dessus. 

Le principal défi de l’évaluation hors ligne consiste à s’assurer que le jeu de données de test est complet et reste pertinent : l’agent peut bien fonctionner sur un jeu de test fixe, mais rencontrer en production des requêtes très différentes. Vous devriez donc mettre à jour les jeux de test en y ajoutant de nouveaux cas limites et des exemples représentatifs de situations réelles. Il est utile de combiner de petits tests de vérification rapide et des jeux d’évaluation plus vastes : les premiers pour des contrôles rapides, les seconds pour obtenir des métriques de performance plus étendues.

### Évaluation en ligne 

![Vue d’ensemble des métriques d’observabilité](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Il s’agit d’évaluer l’agent dans un environnement réel, c’est-à-dire pendant son utilisation effective en production. L’évaluation en ligne consiste à surveiller les performances de l’agent lors d’interactions réelles avec les utilisateurs et à analyser les résultats en continu. 

Par exemple, vous pourriez suivre les taux de réussite, les scores de satisfaction des utilisateurs ou d’autres métriques sur le trafic réel. L’avantage de l’évaluation en ligne est qu’elle **permet de saisir des éléments que vous n’auriez peut-être pas anticipés en laboratoire** – vous pouvez observer la dérive du modèle au fil du temps (si l’efficacité de l’agent diminue à mesure que les profils d’entrée évoluent) et repérer les requêtes ou situations inattendues qui ne figuraient pas dans vos données de test. Elle donne une image fidèle du comportement réel de l’agent. 

L’évaluation en ligne consiste souvent à recueillir les commentaires implicites et explicites des utilisateurs, comme indiqué, et éventuellement à réaliser des tests en mode fantôme ou des tests A/B (où une nouvelle version de l’agent s’exécute en parallèle pour être comparée à l’ancienne). Le défi consiste à obtenir des étiquettes ou des scores fiables pour les interactions en direct : vous pourriez devoir vous appuyer sur les commentaires des utilisateurs ou sur des métriques en aval (comme le fait que l’utilisateur ait cliqué sur le résultat). 

### Combiner les deux

Les évaluations en ligne et hors ligne ne s’excluent pas mutuellement ; elles sont très complémentaires. Les informations issues de la surveillance en ligne (par exemple, de nouveaux types de requêtes d’utilisateurs pour lesquels l’agent fonctionne mal) peuvent servir à enrichir et à améliorer les jeux de données de test hors ligne. À l’inverse, les agents qui réussissent bien les tests hors ligne peuvent ensuite être déployés avec davantage de confiance et surveillés en ligne. 

En fait, de nombreuses équipes adoptent une boucle : 

_évaluer hors ligne -> déployer -> surveiller en ligne -> recueillir de nouveaux cas d’échec -> les ajouter au jeu de données hors ligne -> améliorer l’agent -> recommencer_.

## Problèmes courants

Lors du déploiement d’agents IA en production, vous pouvez rencontrer divers défis. Voici quelques problèmes courants et leurs solutions possibles :

| **Problème**    | **Solution possible**   |
| ------------- | ------------------ |
| L’agent IA n’effectue pas les tâches de manière cohérente | - Affinez l’invite fournie à l’agent IA ; définissez clairement les objectifs.<br>- Repérez les cas où la division des tâches en sous-tâches et leur prise en charge par plusieurs agents peut être utile. |
| L’agent IA est pris dans des boucles continues  | - Définissez clairement les conditions d’arrêt afin que l’agent sache quand interrompre le processus.<br>- Pour les tâches complexes nécessitant du raisonnement et de la planification, utilisez un modèle plus grand, spécialisé dans les tâches de raisonnement. |
| Les appels d’outils de l’agent IA ne fonctionnent pas bien   | - Testez et validez le résultat de l’outil en dehors du système d’agents.<br>- Affinez les paramètres définis, les invites et les noms des outils.  |
| Le système multi-agents ne fonctionne pas de manière cohérente | - Affinez les invites fournies à chaque agent afin qu’elles soient précises et distinctes les unes des autres.<br>- Créez un système hiérarchique utilisant un agent de « routage » ou contrôleur pour déterminer quel agent est le plus approprié. |

Bon nombre de ces problèmes peuvent être plus facilement identifiés grâce à l’observabilité. Les traces et les métriques évoquées précédemment permettent de repérer précisément les étapes du flux de travail de l’agent où les problèmes surviennent, ce qui rend le débogage et l’optimisation beaucoup plus efficaces.

## Maîtriser les coûts

Voici quelques stratégies pour maîtriser les coûts du déploiement d’agents IA en production :

**Utiliser des modèles plus petits:** Petits modèles de langage (SLM) peuvent donner de bons résultats pour certains cas d’usage agentiques et réduire considérablement les coûts. Comme indiqué précédemment, créer un système d’évaluation permettant de déterminer et de comparer les performances avec celles de modèles plus grands est la meilleure façon de comprendre les résultats qu’un SLM donnera dans votre cas d’usage. Envisagez d’utiliser des SLM pour des tâches plus simples, comme la classification des intentions ou l’extraction de paramètres, et de réserver les modèles plus grands aux raisonnements complexes.

**Utiliser un modèle routeur:** Une stratégie similaire consiste à utiliser une diversité de modèles et de tailles. Vous pouvez utiliser un LLM/un SLM ou une fonction sans serveur pour acheminer les requêtes en fonction de leur complexité vers les modèles les mieux adaptés. Cela permettra également de réduire les coûts tout en garantissant de bonnes performances pour les tâches appropriées. Par exemple, acheminez les requêtes simples vers des modèles plus petits et plus rapides, et n’utilisez des modèles volumineux et coûteux que pour les tâches de raisonnement complexes.

**Mettre les réponses en cache:** Repérer les requêtes et les tâches courantes, puis fournir les réponses avant qu’elles ne passent par votre système agentique est un bon moyen de réduire le volume de requêtes similaires. Vous pouvez même mettre en place un flux qui utilise des modèles d’IA plus simples pour déterminer dans quelle mesure une requête ressemble à celles déjà en cache. Cette stratégie peut réduire considérablement les coûts liés aux questions fréquentes ou aux flux de travail courants.

## Voyons comment cela fonctionne en pratique

Pour exécuter le [notebook d’évaluation Foundry](./code_samples/10-python-agent-framework.ipynb), terminez la [configuration du cours](../00-course-setup/README.md#verify-your-setup). Son évaluateur utilise le même déploiement de modèle et ne nécessite aucun service de télémétrie externe.

Dans le [notebook d’exemple de cette section](./code_samples/10-expense_claim-demo.ipynb), nous verrons des exemples d’utilisation d’outils d’observabilité pour surveiller et évaluer notre agent.


### Vous avez d’autres questions sur les agents IA en production ?

Rejoignez le [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) pour rencontrer d’autres apprenants, participer aux permanences et obtenir des réponses à vos questions sur les agents IA.

## Prêt à passer à la production ?

Vous savez maintenant comment observer un agent à l’aide de traces, de spans et de métriques, et comment l’évaluer hors ligne et en ligne. Ces concepts se complètent dans les leçons suivantes, notamment dans la leçon 16, consacrée au déploiement à grande échelle. Pour suivre un cours distinct et complet, de bout en bout, qui rassemble les pratiques de production autour d’un seul agent, découvrez :

**[Créer des agents IA, de zéro à la production](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** est conçu pour être suivi dans l’ordre, à partir d’un seul exemple : un agent **d’intégration des développeurs**. Il accompagne cet agent tout au long de son cycle de vie :

- **Conception**, puis **création** avec Microsoft Agent Framework.
- **Évaluation** dans Microsoft Foundry, en appliquant les principes d’évaluation hors ligne et en ligne de cette leçon.
- **Déploiement** en tant qu’agent hébergé, prêt pour la production : gouvernance, mémoire, boîte à outils sur MCP et A2A.

Ce cours présente les concepts de production au fil de plusieurs leçons, tandis que De zéro à la production les rassemble dans un parcours complet autour d’un seul agent.

## Leçon précédente

[Modèle de conception de métacognition](../09-metacognition/README.md)

## Leçon suivante

[Protocoles agentiques](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->