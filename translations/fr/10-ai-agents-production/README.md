# Agents IA en production : observabilité et évaluation

[![Agents IA en production](../../../translated_images/fr/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

À mesure que les agents IA passent du stade de prototypes expérimentaux à celui d’applications concrètes, il devient important de pouvoir comprendre leur comportement, surveiller leurs performances et évaluer systématiquement leurs résultats.

## Objectifs d’apprentissage

À la fin de cette leçon, vous saurez/comprendre :
- Les concepts fondamentaux de l’observabilité et de l’évaluation des agents
- Les techniques permettant d’améliorer les performances, les coûts et l’efficacité des agents
- Quoi évaluer et comment évaluer systématiquement vos agents IA
- Comment maîtriser les coûts lors du déploiement d’agents IA en production
- Comment instrumenter les agents créés avec Microsoft Agent Framework

L’objectif est de vous donner les connaissances nécessaires pour transformer vos agents « boîtes noires » en systèmes transparents, gérables et fiables.

_**Remarque:** Il est important de déployer des agents IA sûrs et dignes de confiance. Consultez également la leçon [Créer des agents IA dignes de confiance](../06-building-trustworthy-agents/README.md) à ce sujet._

## Traces et spans

Les outils d’observabilité tels que [Langfuse](https://langfuse.com/) ou [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) représentent généralement les exécutions des agents sous forme de traces et de spans.

- **Une trace** représente une tâche complète de l’agent, du début à la fin (par exemple, le traitement d’une requête utilisateur).
- **Les spans** sont les étapes individuelles d’une trace (par exemple, l’appel à un modèle de langage ou la récupération de données).

![Arbre de traces dans Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Sans observabilité, un agent IA peut ressembler à une « boîte noire » : son état interne et son raisonnement sont opaques, ce qui complique le diagnostic des problèmes et l’optimisation des performances. Grâce à l’observabilité, les agents deviennent des « boîtes de verre » qui offrent la transparence indispensable pour instaurer la confiance et garantir qu’ils fonctionnent comme prévu. 

## Pourquoi l’observabilité est importante en production

Le passage des agents IA à la production s’accompagne d’un nouvel ensemble de défis et d’exigences. L’observabilité n’est plus un simple « plus », mais une capacité essentielle :

*   **Débogage et analyse des causes profondes**: Lorsqu’un agent échoue ou produit un résultat inattendu, les outils d’observabilité fournissent les traces nécessaires pour localiser la source de l’erreur. C’est particulièrement important pour les agents complexes qui peuvent faire intervenir plusieurs appels à des LLM, des interactions avec des outils et une logique conditionnelle.
*   **Gestion de la latence et des coûts**: Les agents IA dépendent souvent de LLM et d’autres API externes facturés au jeton ou à l’appel. L’observabilité permet de suivre précisément ces appels et d’identifier les opérations excessivement lentes ou coûteuses. Les équipes peuvent ainsi optimiser les prompts, choisir des modèles plus efficaces ou repenser les flux de travail afin de maîtriser les coûts opérationnels et de garantir une bonne expérience utilisateur.
*   **Confiance, sécurité et conformité**: Dans de nombreuses applications, il est important de veiller à ce que les agents se comportent de manière sûre et éthique. L’observabilité fournit une piste d’audit des actions et des décisions des agents. Elle peut servir à détecter et à atténuer des problèmes tels que l’injection de prompt, la génération de contenu préjudiciable ou la mauvaise gestion des informations personnelles identifiables (PII). Par exemple, vous pouvez examiner les traces pour comprendre pourquoi un agent a fourni une certaine réponse ou utilisé un outil précis.
*   **Boucles d’amélioration continue**: Les données d’observabilité constituent le fondement d’un processus de développement itératif. En surveillant les performances des agents dans le monde réel, les équipes peuvent cerner les points à améliorer, recueillir des données pour le réglage fin des modèles et valider l’impact des changements. Cela crée une boucle de rétroaction dans laquelle les informations issues de l’évaluation en ligne en production orientent l’expérimentation et l’amélioration hors ligne, ce qui permet d’améliorer progressivement les performances des agents.

## Indicateurs clés à suivre

Pour surveiller et comprendre le comportement des agents, il convient de suivre différents indicateurs et signaux. Les indicateurs précis peuvent varier selon l’objectif de l’agent, mais certains sont importants dans tous les cas.

Voici quelques-uns des indicateurs les plus couramment surveillés par les outils d’observabilité :

**Latence:** À quelle vitesse l’agent répond-il ? Les longues attentes nuisent à l’expérience utilisateur. Vous devriez mesurer la latence des tâches et des étapes individuelles en traçant les exécutions de l’agent. Par exemple, un agent qui met 20 secondes pour effectuer tous ses appels de modèle pourrait être accéléré en utilisant un modèle plus rapide ou en exécutant les appels de modèle en parallèle.

**Coûts:** Quel est le coût par exécution de l’agent ? Les agents IA s’appuient sur des appels à des LLM facturés au jeton ou sur des API externes. L’utilisation fréquente d’outils ou de multiples prompts peut rapidement faire grimper les coûts. Par exemple, si un agent appelle un LLM cinq fois pour obtenir une amélioration marginale de la qualité, vous devez déterminer si le coût est justifié ou si vous pourriez réduire le nombre d’appels ou utiliser un modèle moins cher. La surveillance en temps réel peut également aider à repérer les hausses inattendues (par exemple, des bogues qui provoquent un nombre excessif de boucles d’appels API).

**Erreurs de requête:** Combien de requêtes l’agent a-t-il échoué à traiter ? Cela peut inclure des erreurs d’API ou des appels d’outils ayant échoué. Pour rendre votre agent plus robuste en production face à ces problèmes, vous pouvez prévoir des solutions de repli ou des tentatives supplémentaires. Par exemple, si le fournisseur de LLM A est en panne, vous pouvez basculer vers le fournisseur de LLM B comme solution de secours.

**Commentaires des utilisateurs:** La mise en place d’évaluations directes par les utilisateurs fournit de précieuses informations. Il peut s’agir de notes explicites (👍 pouce levé/👎 pouce baissé, ⭐ de 1 à 5 étoiles) ou de commentaires écrits. Des retours négatifs répétés devraient vous alerter, car ils indiquent que l’agent ne fonctionne pas comme prévu. 

**Commentaires implicites des utilisateurs:** Les comportements des utilisateurs fournissent des commentaires indirects, même en l’absence de notes explicites. Il peut s’agir de reformulations immédiates de questions, de requêtes répétées ou de clics sur un bouton de nouvelle tentative. Par exemple, si vous constatez que les utilisateurs posent plusieurs fois la même question, cela indique que l’agent ne fonctionne pas comme prévu.

**Précision:** À quelle fréquence l’agent produit-il des résultats corrects ou souhaitables ? La définition de la précision varie (par exemple, la justesse de la résolution de problèmes, la précision de la recherche d’informations ou la satisfaction des utilisateurs). La première étape consiste à définir ce que signifie la réussite pour votre agent. Vous pouvez suivre la précision à l’aide de vérifications automatisées, de scores d’évaluation ou d’étiquettes d’achèvement des tâches. Par exemple, en marquant les traces comme « réussies » ou « échouées ». 

**Indicateurs d’évaluation automatisée:** Vous pouvez également mettre en place des évaluations automatisées. Par exemple, vous pouvez utiliser un LLM pour noter le résultat de l’agent, notamment pour déterminer s’il est utile et précis. Il existe aussi plusieurs bibliothèques open source qui vous aident à évaluer différents aspects de l’agent. Par exemple, [RAGAS](https://docs.ragas.io/) pour les agents RAG, ou [LLM Guard](https://github.com/protectai/llm-guard) pour détecter le langage préjudiciable ou les injections de prompt. 

En pratique, combiner ces indicateurs permet d’obtenir l’évaluation la plus complète de l’état de santé d’un agent IA. Dans le chapitre [exemple de notebook](./code_samples/10-expense_claim-demo.ipynb), nous vous montrerons à quoi ressemblent ces indicateurs dans des exemples concrets. Mais d’abord, nous verrons à quoi ressemble un processus d’évaluation type.

## Instrumenter votre agent

Pour recueillir des données de traçage, vous devrez instrumenter votre code. L’objectif est d’instrumenter le code de l’agent afin qu’il émette des traces et des métriques pouvant être capturées, traitées et visualisées par une plateforme d’observabilité.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) s’est imposé comme une norme du secteur pour l’observabilité des LLM. Il fournit un ensemble d’API, de SDK et d’outils permettant de générer, de collecter et d’exporter des données de télémétrie. 

De nombreuses bibliothèques d’instrumentation enveloppent les frameworks d’agents existants et facilitent l’exportation de spans OpenTelemetry vers un outil d’observabilité. Microsoft Agent Framework intègre OpenTelemetry de manière native. Voici un exemple d’instrumentation d’un agent MAF :

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Le [exemple de notebook](./code_samples/10-expense_claim-demo.ipynb) de ce chapitre montrera comment instrumenter votre agent MAF.

**Création manuelle de spans:** Les bibliothèques d’instrumentation fournissent une bonne base, mais il est souvent nécessaire d’ajouter des informations plus détaillées ou personnalisées. Vous pouvez créer manuellement des spans pour ajouter une logique applicative personnalisée. Plus important encore, vous pouvez enrichir les spans créés automatiquement ou manuellement avec des attributs personnalisés (également appelés balises ou métadonnées). Ces attributs peuvent inclure des données propres à l’entreprise, des calculs intermédiaires ou tout contexte utile au débogage ou à l’analyse, tel que `user_id`, `session_id`, ou `model_version`.

Exemple de création manuelle de traces et de spans avec le [SDK Python Langfuse](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Évaluation des agents

L’observabilité nous fournit des métriques, mais l’évaluation consiste à analyser ces données (et à effectuer des tests) pour déterminer les performances d’un agent IA et la façon dont elles peuvent être améliorées. Autrement dit, une fois ces traces et ces métriques obtenues, comment les utiliser pour évaluer l’agent et prendre des décisions ? 

Une évaluation régulière est importante, car les agents IA sont souvent non déterministes et peuvent évoluer (à la suite de mises à jour ou de dérives du comportement du modèle) – sans évaluation, vous ne sauriez pas si votre « agent intelligent » fait réellement bien son travail ou si ses performances ont régressé.

Il existe deux catégories d’évaluation des agents IA : **l’évaluation en ligne** et **l’évaluation hors ligne**. Les deux sont utiles et complémentaires. Nous commençons généralement par l’évaluation hors ligne, qui constitue le minimum nécessaire avant le déploiement d’un agent.

### Évaluation hors ligne

![Éléments d’un jeu de données dans Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Cette approche consiste à évaluer l’agent dans un environnement contrôlé, généralement à l’aide de jeux de données de test plutôt que de requêtes réelles d’utilisateurs. Vous utilisez des jeux de données soigneusement constitués, pour lesquels vous connaissez le résultat attendu ou le comportement correct, puis vous y exécutez votre agent. 

Par exemple, si vous avez créé un agent chargé de résoudre des problèmes mathématiques formulés sous forme de texte, vous pourriez disposer d’un [jeu de données de test](https://huggingface.co/datasets/openai/gsm8k) de 100 problèmes dont les réponses sont connues. L’évaluation hors ligne est souvent réalisée pendant le développement (et peut faire partie des pipelines/CI/CD) pour vérifier les améliorations ou prévenir les régressions. Son avantage est qu’elle est **reproductible et permet d’obtenir des mesures de précision claires, puisque vous disposez des réponses de référence**. Vous pouvez également simuler des requêtes d’utilisateurs et comparer les réponses de l’agent à des réponses idéales, ou utiliser les indicateurs automatisés décrits plus haut. 

La principale difficulté de l’évaluation hors ligne consiste à s’assurer que le jeu de données de test est complet et reste pertinent : l’agent peut donner de bons résultats sur un jeu de test fixe, mais rencontrer des requêtes très différentes en production. Vous devriez donc mettre à jour les jeux de test avec de nouveaux cas limites et des exemples représentatifs de situations réelles. Il est utile de combiner de petits cas de « test rapide » et des jeux d’évaluation plus importants : les petits jeux servent à effectuer des vérifications rapides et les plus grands à obtenir des indicateurs de performance plus généraux.

### Évaluation en ligne 

![Vue d’ensemble des métriques d’observabilité](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Il s’agit d’évaluer l’agent dans un environnement réel, c’est-à-dire pendant son utilisation effective en production. L’évaluation en ligne consiste à surveiller en continu les performances de l’agent lors des interactions réelles avec les utilisateurs et à analyser les résultats. 

Par exemple, vous pouvez suivre les taux de réussite, les scores de satisfaction des utilisateurs ou d’autres indicateurs sur le trafic réel. L’avantage de l’évaluation en ligne est qu’elle **permet de saisir des éléments que vous n’auriez pas pu prévoir dans un environnement de laboratoire** – vous pouvez observer l’évolution du modèle au fil du temps (si l’efficacité de l’agent diminue à mesure que les types d’entrées évoluent) et repérer des requêtes ou des situations inattendues qui ne figuraient pas dans vos données de test. Elle donne une image fidèle du comportement de l’agent dans des conditions réelles. 

L’évaluation en ligne consiste souvent à recueillir les commentaires implicites et explicites des utilisateurs, comme indiqué précédemment, et éventuellement à effectuer des tests en mode fantôme ou des tests A/B (dans lesquels une nouvelle version de l’agent s’exécute en parallèle afin d’être comparée à l’ancienne). La difficulté est qu’il peut être délicat d’obtenir des étiquettes ou des scores fiables pour les interactions en direct : vous devrez peut-être vous appuyer sur les commentaires des utilisateurs ou sur des indicateurs en aval (comme le fait que l’utilisateur ait cliqué ou non sur le résultat). 

### Combiner les deux

Les évaluations en ligne et hors ligne ne s’excluent pas mutuellement ; elles sont très complémentaires. Les enseignements tirés de la surveillance en ligne (par exemple, de nouveaux types de requêtes d’utilisateurs pour lesquels l’agent obtient de mauvais résultats) peuvent servir à compléter et à améliorer les jeux de données de test hors ligne. À l’inverse, les agents qui réussissent bien les tests hors ligne peuvent ensuite être déployés avec davantage de confiance et surveillés en ligne. 

En fait, de nombreuses équipes adoptent une boucle : 

_évaluer hors ligne -> déployer -> surveiller en ligne -> recueillir de nouveaux cas d’échec -> les ajouter au jeu de données hors ligne -> améliorer l’agent -> recommencer_.

## Problèmes courants

Lors du déploiement d’agents IA en production, vous pouvez rencontrer divers problèmes. Voici quelques problèmes courants et leurs solutions potentielles :

| **Problème**    | **Solution potentielle**   |
| ------------- | ------------------ |
| L’agent IA n’effectue pas les tâches de manière cohérente | - Affinez le prompt fourni à l’agent IA ; définissez clairement les objectifs.<br>- Déterminez si la division des tâches en sous-tâches, confiées à plusieurs agents, pourrait être utile. |
| L’agent IA entre dans des boucles sans fin  | - Veillez à définir clairement les conditions d’arrêt afin que l’agent sache quand interrompre le processus.<br>- Pour les tâches complexes nécessitant raisonnement et planification, utilisez un modèle plus grand spécialisé dans les tâches de raisonnement. |
| Les appels d’outils de l’agent IA ne fonctionnent pas bien   | - Testez et validez les résultats des outils en dehors du système d’agents.<br>- Affinez les paramètres définis, les prompts et les noms des outils.  |
| Le système multi-agents ne fonctionne pas de manière cohérente | - Affinez les prompts fournis à chaque agent afin qu’ils soient spécifiques et distincts les uns des autres.<br>- Créez un système hiérarchique utilisant un agent de « routage » ou un agent contrôleur pour déterminer quel agent convient le mieux. |

Bon nombre de ces problèmes peuvent être détectés plus efficacement grâce à l’observabilité. Les traces et les métriques abordées précédemment permettent de localiser précisément les problèmes dans le flux de travail de l’agent, ce qui rend le débogage et l’optimisation beaucoup plus efficaces.

## Maîtriser les coûts

Voici quelques stratégies pour maîtriser les coûts du déploiement d’agents IA en production :

**Utiliser des modèles plus petits:** Petits modèles de langage (SLMs) peuvent être performants pour certains cas d’usage agentiques et réduire considérablement les coûts. Comme indiqué précédemment, créer un système d’évaluation pour déterminer et comparer leurs performances à celles de modèles plus grands est le meilleur moyen de comprendre dans quelle mesure un SLM répondra à votre cas d’usage. Envisagez d’utiliser des SLM pour des tâches plus simples, comme la classification d’intentions ou l’extraction de paramètres, et de réserver les modèles plus grands aux tâches de raisonnement complexes.

**Utiliser un modèle routeur:** Une stratégie similaire consiste à utiliser une diversité de modèles et de tailles. Vous pouvez utiliser un LLM/SLM ou une fonction sans serveur pour acheminer les requêtes vers les modèles les mieux adaptés en fonction de leur complexité. Cela contribuera également à réduire les coûts tout en garantissant de bonnes performances pour les tâches concernées. Par exemple, acheminez les requêtes simples vers des modèles plus petits et plus rapides, et n’utilisez des modèles volumineux et coûteux que pour les tâches de raisonnement complexes.

**Mettre les réponses en cache:** Repérer les requêtes et les tâches courantes, puis fournir les réponses avant qu’elles ne passent par votre système agentique, est un bon moyen de réduire le volume de requêtes similaires. Vous pouvez même mettre en place un flux pour déterminer à quel point une requête ressemble à celles déjà en cache, à l’aide de modèles d’IA plus simples. Cette stratégie peut réduire considérablement les coûts liés aux questions fréquemment posées ou aux flux de travail courants.

## Voyons comment cela fonctionne en pratique

Pour exécuter le [carnet d’évaluation Foundry](./code_samples/10-python-agent-framework.ipynb), terminez la [configuration du cours](../00-course-setup/README.md#verify-your-setup). Son évaluateur utilise le même déploiement de modèle et ne nécessite aucun service externe de télémétrie.

Dans le [carnet d’exemple de cette section](./code_samples/10-expense_claim-demo.ipynb), nous verrons des exemples d’utilisation des outils d’observabilité pour surveiller et évaluer notre agent.


### Vous avez d’autres questions sur les agents IA en production ?

Rejoignez le [Discord de Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) pour rencontrer d’autres apprenants, participer aux heures de permanence et obtenir des réponses à vos questions sur les agents IA.

## Prêt à passer à la production ?

Vous savez maintenant comment observer un agent à l’aide de traces, de spans et de métriques, et comment l’évaluer hors ligne et en ligne. Ces notions sont approfondies dans les leçons suivantes, notamment la leçon 16 consacrée au déploiement à grande échelle. Pour suivre un cours distinct et complet qui rassemble les pratiques de production autour d’un seul agent, découvrez :

**[Créer des agents IA, de zéro à la production](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** est conçu pour être suivi dans l’ordre, à partir d’un seul exemple : un agent d’ **intégration des développeurs**. Il accompagne cet agent tout au long de son cycle de vie :

- **Concevoir**, puis **construire** avec Microsoft Agent Framework.
- **Évaluer** dans Microsoft Foundry, en appliquant les notions d’évaluation hors ligne et en ligne présentées dans cette leçon.
- **Déployer** en tant qu’agent hébergé et le préparer à la production : gouvernance, mémoire, boîte à outils via MCP et A2A.

Ce cours présente les concepts de production au fil de plusieurs leçons, tandis que Zero To Production les réunit dans un parcours complet autour d’un seul agent.

## Leçon précédente

[Modèle de conception de métacognition](../09-metacognition/README.md)

## Leçon suivante

[Protocoles agentiques](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->