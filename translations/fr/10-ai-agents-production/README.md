# Agents d’IA en production : observabilité et évaluation

[![Agents d’IA en production](../../../translated_images/fr/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

À mesure que les agents d’IA passent du stade de prototypes expérimentaux à celui d’applications concrètes, il devient important de pouvoir comprendre leur comportement, surveiller leurs performances et évaluer systématiquement leurs résultats.

## Objectifs d’apprentissage

À la fin de cette leçon, vous saurez comprendre :
- les concepts fondamentaux de l’observabilité et de l’évaluation des agents
- les techniques permettant d’améliorer les performances, les coûts et l’efficacité des agents
- quoi évaluer chez vos agents d’IA et comment le faire systématiquement
- comment maîtriser les coûts lors du déploiement d’agents d’IA en production
- comment instrumenter les agents créés avec Microsoft Agent Framework

L’objectif est de vous apporter les connaissances nécessaires pour transformer vos agents « boîtes noires » en systèmes transparents, faciles à gérer et fiables.

_**Remarque :** Il est important de déployer des agents d’IA sûrs et dignes de confiance. Consultez également la leçon [Créer des agents d’IA dignes de confiance](../06-building-trustworthy-agents/README.md)._

## Traces et spans

Les outils d’observabilité tels que [Langfuse](https://langfuse.com/) ou [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) représentent généralement les exécutions des agents sous forme de traces et de spans.

- **Trace** : représente une tâche complète de l’agent, du début à la fin (comme le traitement d’une requête utilisateur).
- **Spans** : étapes individuelles au sein de la trace (comme l’appel à un modèle de langage ou la récupération de données).

![Arborescence de traces dans Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Sans observabilité, un agent d’IA peut sembler être une « boîte noire » : son état interne et son raisonnement sont opaques, ce qui rend difficile le diagnostic des problèmes ou l’optimisation des performances. Grâce à l’observabilité, les agents deviennent des « boîtes de verre » et offrent la transparence essentielle pour instaurer la confiance et garantir qu’ils fonctionnent comme prévu. 

## Pourquoi l’observabilité est importante en production

Le passage des agents d’IA en production introduit de nouveaux défis et de nouvelles exigences. L’observabilité n’est plus un simple « plus », mais une capacité essentielle :

*   **Débogage et analyse des causes profondes** : lorsqu’un agent échoue ou produit un résultat inattendu, les outils d’observabilité fournissent les traces nécessaires pour déterminer l’origine de l’erreur. C’est particulièrement important pour les agents complexes qui peuvent faire intervenir plusieurs appels à des LLM, des interactions avec des outils et une logique conditionnelle.
*   **Gestion de la latence et des coûts** : les agents d’IA s’appuient souvent sur des LLM et d’autres API externes facturées par jeton ou par appel. L’observabilité permet de suivre ces appels avec précision et d’identifier les opérations excessivement lentes ou coûteuses. Les équipes peuvent ainsi optimiser les prompts, choisir des modèles plus efficaces ou repenser les flux de travail afin de maîtriser les coûts d’exploitation et de garantir une bonne expérience utilisateur.
*   **Confiance, sécurité et conformité** : dans de nombreuses applications, il est important de veiller à ce que les agents se comportent de manière sûre et éthique. L’observabilité fournit une piste d’audit des actions et des décisions des agents. Elle peut servir à détecter et à atténuer des problèmes comme l’injection de prompt, la génération de contenu préjudiciable ou la mauvaise gestion des informations personnelles identifiables (PII). Vous pouvez, par exemple, examiner les traces pour comprendre pourquoi un agent a fourni une réponse donnée ou utilisé un outil spécifique.
*   **Boucles d’amélioration continue** : les données d’observabilité constituent le fondement d’un processus de développement itératif. En surveillant les performances des agents dans des conditions réelles, les équipes peuvent repérer les points à améliorer, recueillir des données pour le réglage fin des modèles et valider l’impact des modifications. Cela crée une boucle de rétroaction dans laquelle les enseignements tirés des évaluations en ligne en production alimentent l’expérimentation et l’amélioration hors ligne, ce qui permet d’améliorer progressivement les performances des agents.

## Principales métriques à suivre

Pour surveiller et comprendre le comportement des agents, il faut suivre un éventail de métriques et de signaux. Les métriques spécifiques peuvent varier selon la fonction de l’agent, mais certaines sont importantes dans tous les cas.

Voici quelques-unes des métriques les plus courantes surveillées par les outils d’observabilité :

**Latence :** À quelle vitesse l’agent répond-il ? Les longues attentes nuisent à l’expérience utilisateur. Vous devez mesurer la latence des tâches et des étapes individuelles en traçant les exécutions de l’agent. Par exemple, si un agent met 20 secondes pour effectuer tous les appels au modèle, vous pourriez l’accélérer en utilisant un modèle plus rapide ou en exécutant les appels au modèle en parallèle.

**Coûts :** Quel est le coût d’une exécution de l’agent ? Les agents d’IA s’appuient sur des appels à des LLM facturés par jeton ou sur des API externes. L’utilisation fréquente d’outils ou de plusieurs prompts peut rapidement faire grimper les coûts. Par exemple, si un agent appelle un LLM cinq fois pour une amélioration marginale de la qualité, vous devez déterminer si le coût est justifié ou si vous pourriez réduire le nombre d’appels ou utiliser un modèle moins coûteux. La surveillance en temps réel peut également aider à repérer les hausses inattendues (p. ex., des bogues provoquant des boucles d’appels API excessives).

**Erreurs de requête :** Combien de requêtes l’agent a-t-il échoué à traiter ? Cela peut inclure des erreurs d’API ou des échecs d’appels d’outils. Pour rendre votre agent plus robuste face à ces problèmes en production, vous pouvez ensuite configurer des mécanismes de secours ou des tentatives répétées. Par exemple, si le fournisseur de LLM A est en panne, vous basculez vers le fournisseur de LLM B comme solution de secours.

**Commentaires des utilisateurs :** La mise en place d’évaluations directes par les utilisateurs fournit des informations précieuses. Il peut s’agir de notes explicites (👍pouce levé/👎pouce baissé, ⭐1 à 5 étoiles) ou de commentaires écrits. Des commentaires négatifs récurrents doivent vous alerter, car ils indiquent que l’agent ne fonctionne pas comme prévu. 

**Commentaires implicites des utilisateurs :** Les comportements des utilisateurs fournissent des commentaires indirects, même en l’absence de notes explicites. Cela peut inclure le fait de reformuler immédiatement une question, de poser des requêtes répétées ou de cliquer sur un bouton de nouvelle tentative. Par exemple, si vous constatez que les utilisateurs posent plusieurs fois la même question, cela indique que l’agent ne fonctionne pas comme prévu.

**Précision :** À quelle fréquence l’agent produit-il des résultats corrects ou souhaitables ? La définition de la précision varie (p. ex., exactitude de la résolution de problèmes, précision de la récupération d’informations, satisfaction des utilisateurs). La première étape consiste à définir ce que signifie la réussite pour votre agent. Vous pouvez suivre la précision au moyen de vérifications automatisées, de scores d’évaluation ou d’étiquettes de réussite des tâches. Par exemple, en marquant les traces comme « réussies » ou « échouées ». 

**Métriques d’évaluation automatisée :** Vous pouvez également configurer des évaluations automatisées. Par exemple, vous pouvez utiliser un LLM pour noter la sortie de l’agent et déterminer si elle est utile, exacte ou non. Il existe également plusieurs bibliothèques open source qui vous aident à évaluer différents aspects de l’agent. Par exemple, [RAGAS](https://docs.ragas.io/) pour les agents RAG ou [LLM Guard](https://github.com/protectai/llm-guard) pour détecter les propos préjudiciables ou les injections de prompt. 

En pratique, une combinaison de ces métriques offre la meilleure couverture de l’état de santé d’un agent d’IA. Dans le [bloc-notes d’exemple](./code_samples/10-expense_claim-demo.ipynb) de ce chapitre, nous vous montrerons à quoi ressemblent ces métriques dans des exemples concrets. Mais d’abord, nous verrons à quoi ressemble un flux de travail d’évaluation typique.

## Instrumenter votre agent

Pour recueillir des données de traçage, vous devez instrumenter votre code. L’objectif est d’instrumenter le code de l’agent afin qu’il émette des traces et des métriques pouvant être capturées, traitées et visualisées par une plateforme d’observabilité.

**OpenTelemetry (OTel) :** [OpenTelemetry](https://opentelemetry.io/) est devenu une norme du secteur pour l’observabilité des LLM. Il fournit un ensemble d’API, de SDK et d’outils permettant de générer, de collecter et d’exporter des données de télémétrie. 

Il existe de nombreuses bibliothèques d’instrumentation qui enveloppent les frameworks d’agents existants et facilitent l’exportation de spans OpenTelemetry vers un outil d’observabilité. Microsoft Agent Framework s’intègre nativement à OpenTelemetry. Voici un exemple d’instrumentation d’un agent MAF :

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Le [bloc-notes d’exemple](./code_samples/10-expense_claim-demo.ipynb) de ce chapitre montrera comment instrumenter votre agent MAF.

**Création manuelle de spans :** si les bibliothèques d’instrumentation fournissent une bonne base, il est souvent nécessaire d’obtenir des informations plus détaillées ou personnalisées. Vous pouvez créer manuellement des spans pour ajouter une logique applicative personnalisée. Plus important encore, ils peuvent enrichir les spans créés automatiquement ou manuellement avec des attributs personnalisés (également appelés étiquettes ou métadonnées). Ces attributs peuvent inclure des données propres à l’entreprise, des calculs intermédiaires ou tout contexte utile au débogage ou à l’analyse, comme `user_id`, `session_id` ou `model_version`.

Exemple de création manuelle de traces et de spans avec le [SDK Python Langfuse](https://langfuse.com/docs/sdk/python/sdk-v3) : 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Évaluation des agents

L’observabilité nous fournit des métriques, mais l’évaluation consiste à analyser ces données (et à effectuer des tests) pour déterminer les performances d’un agent d’IA et les moyens de les améliorer. Autrement dit, une fois que vous disposez de ces traces et de ces métriques, comment les utiliser pour évaluer l’agent et prendre des décisions ? 

Une évaluation régulière est importante, car les agents d’IA sont souvent non déterministes et peuvent évoluer (à la suite de mises à jour ou d’une dérive du comportement des modèles). Sans évaluation, vous ne sauriez pas si votre « agent intelligent » fait réellement bien son travail ou si ses performances ont régressé.

Il existe deux catégories d’évaluation des agents d’IA : **l’évaluation en ligne** et **l’évaluation hors ligne**. Toutes deux sont utiles et se complètent. Nous commençons généralement par l’évaluation hors ligne, car il s’agit de l’étape minimale nécessaire avant le déploiement d’un agent.

### Évaluation hors ligne

![Éléments d’un jeu de données dans Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Elle consiste à évaluer l’agent dans un environnement contrôlé, généralement à l’aide de jeux de données de test plutôt que de requêtes d’utilisateurs réels. Vous utilisez des jeux de données sélectionnés pour lesquels vous connaissez le résultat attendu ou le comportement correct, puis vous y exécutez votre agent. 

Par exemple, si vous avez créé un agent de résolution de problèmes mathématiques, vous pourriez disposer d’un [jeu de données de test](https://huggingface.co/datasets/openai/gsm8k) contenant 100 problèmes dont les réponses sont connues. L’évaluation hors ligne a souvent lieu pendant le développement (et peut faire partie des pipelines CI/CD) afin de vérifier les améliorations ou d’éviter les régressions. Son avantage est qu’elle est **reproductible et permet d’obtenir des métriques de précision claires, puisque vous disposez de la vérité terrain**. Vous pouvez également simuler des requêtes utilisateur et comparer les réponses de l’agent à des réponses idéales, ou utiliser les métriques automatisées décrites ci-dessus. 

Le principal défi de l’évaluation hors ligne consiste à s’assurer que votre jeu de données de test est complet et reste pertinent : l’agent peut obtenir de bons résultats sur un jeu de test fixe, mais rencontrer des requêtes très différentes en production. Vous devez donc actualiser les jeux de test avec de nouveaux cas limites et des exemples représentatifs de situations réelles​. Il est utile de combiner de petits cas de « test rapide » et des jeux d’évaluation plus vastes : les petits jeux permettent d’effectuer des vérifications rapides et les grands, d’obtenir des métriques de performance plus générales​.

### Évaluation en ligne 

![Aperçu des métriques d’observabilité](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Il s’agit d’évaluer l’agent dans un environnement réel, c’est-à-dire pendant son utilisation effective en production. L’évaluation en ligne consiste à surveiller les performances de l’agent lors d’interactions réelles avec des utilisateurs et à analyser en continu les résultats. 

Par exemple, vous pouvez suivre les taux de réussite, les scores de satisfaction des utilisateurs ou d’autres métriques sur le trafic réel. L’avantage de l’évaluation en ligne est qu’elle **permet de saisir des éléments que vous n’auriez peut-être pas anticipés dans un environnement de laboratoire** : vous pouvez observer la dérive du modèle au fil du temps (si l’efficacité de l’agent diminue à mesure que les types d’entrées évoluent) et détecter les requêtes ou les situations inattendues qui ne figuraient pas dans vos données de test​. Elle donne une image fidèle du comportement de l’agent dans des conditions réelles. 

L’évaluation en ligne implique souvent de recueillir les commentaires implicites et explicites des utilisateurs, comme indiqué, et éventuellement d’effectuer des tests en mode fantôme ou des tests A/B (où une nouvelle version de l’agent s’exécute en parallèle afin d’être comparée à l’ancienne). Le défi consiste à obtenir des étiquettes ou des scores fiables pour les interactions réelles : vous devrez peut-être vous fier aux commentaires des utilisateurs ou aux métriques en aval (par exemple, l’utilisateur a-t-il cliqué sur le résultat ?). 

### Combiner les deux

Les évaluations en ligne et hors ligne ne s’excluent pas mutuellement ; elles sont très complémentaires. Les enseignements tirés de la surveillance en ligne (p. ex., les nouveaux types de requêtes utilisateur pour lesquels l’agent obtient de mauvais résultats) peuvent servir à enrichir et à améliorer les jeux de données de test hors ligne. À l’inverse, les agents qui obtiennent de bons résultats lors des tests hors ligne peuvent ensuite être déployés et surveillés en ligne avec davantage de confiance. 

En fait, de nombreuses équipes adoptent une boucle :

_évaluer hors ligne -> déployer -> surveiller en ligne -> recueillir de nouveaux cas d’échec -> les ajouter au jeu de données hors ligne -> affiner l’agent -> recommencer_.

## Problèmes courants

Lors du déploiement d’agents d’IA en production, vous pourriez rencontrer divers défis. Voici quelques problèmes courants et leurs solutions potentielles :

| **Problème**    | **Solution potentielle**   |
| ------------- | ------------------ |
| L’agent d’IA n’effectue pas les tâches de manière cohérente | - Affinez le prompt fourni à l’agent d’IA ; définissez clairement les objectifs.<br>- Déterminez si la décomposition des tâches en sous-tâches et leur prise en charge par plusieurs agents peuvent être utiles. |
| L’agent d’IA s’exécute en boucle sans fin  | - Définissez clairement les conditions d’arrêt afin que l’agent sache quand interrompre le processus.<br>- Pour les tâches complexes nécessitant du raisonnement et de la planification, utilisez un modèle plus grand, spécialisé dans les tâches de raisonnement. |
| Les appels aux outils de l’agent d’IA ne fonctionnent pas bien   | - Testez et validez la sortie de l’outil en dehors du système d’agent.<br>- Affinez les paramètres définis, les prompts et les noms des outils.  |
| Le système multi-agent ne fonctionne pas de manière cohérente | - Affinez les prompts fournis à chaque agent pour vous assurer qu’ils sont précis et distincts les uns des autres.<br>- Créez un système hiérarchique faisant appel à un agent de « routage » ou de contrôle pour déterminer quel agent convient. |

Bon nombre de ces problèmes peuvent être repérés plus efficacement grâce à l’observabilité. Les traces et les métriques évoquées précédemment permettent de localiser précisément les problèmes dans le flux de travail de l’agent, ce qui rend le débogage et l’optimisation beaucoup plus efficaces.

## Gestion des coûts

Voici quelques stratégies pour maîtriser les coûts de déploiement des agents d’IA en production :

**Utiliser des modèles plus petits :** Les petits modèles de langage (SLM) peuvent être performants dans certains cas d’utilisation agentiques et réduire considérablement les coûts. Comme indiqué précédemment, créer un système d’évaluation pour déterminer et comparer les performances par rapport à celles de modèles plus grands est le meilleur moyen de comprendre les performances d’un SLM dans votre cas d’utilisation. Envisagez d’utiliser des SLM pour des tâches plus simples, comme la classification des intentions ou l’extraction de paramètres, tout en réservant les modèles plus grands aux raisonnements complexes.

**Utiliser un modèle routeur :** Une stratégie similaire consiste à utiliser différents modèles de tailles variées. Vous pouvez utiliser un LLM/SLM ou une fonction sans serveur pour acheminer les requêtes selon leur complexité vers les modèles les mieux adaptés. Cela contribuera également à réduire les coûts tout en garantissant de bonnes performances pour les tâches appropriées. Par exemple, acheminer les requêtes simples vers des modèles plus petits et plus rapides, et n’utiliser des modèles volumineux coûteux que pour les tâches de raisonnement complexe.

**Mettre les réponses en cache :** Repérer les requêtes et les tâches courantes, puis fournir les réponses avant qu’elles ne passent par votre système agentique, est un bon moyen de réduire le volume de requêtes similaires. Vous pouvez même mettre en place un processus permettant de déterminer la similarité entre une requête et celles présentes dans votre cache à l’aide de modèles d’IA plus simples. Cette stratégie peut réduire considérablement les coûts liés aux questions fréquemment posées ou aux flux de travail courants.

## Voyons comment cela fonctionne en pratique

Pour exécuter le [bloc-notes d’évaluation Foundry](./code_samples/10-python-agent-framework.ipynb), effectuez la [configuration du cours](../00-course-setup/README.md#verify-your-setup). Son évaluateur utilise le même déploiement de modèle et ne nécessite aucun service de télémétrie externe.

Dans le [bloc-notes d’exemple de cette section](./code_samples/10-expense_claim-demo.ipynb), nous verrons des exemples d’utilisation des outils d’observabilité pour surveiller et évaluer notre agent.


### Vous avez d’autres questions sur les agents IA en production ?

Rejoignez le [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) pour rencontrer d’autres apprenants, participer aux permanences et obtenir des réponses à vos questions sur les agents IA.

## Leçon précédente

[Modèle de conception de la métacognition](../09-metacognition/README.md)

## Leçon suivante

[Protocoles agentiques](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->