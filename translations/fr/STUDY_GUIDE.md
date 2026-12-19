# Guide d’étude « AI Agents for Beginners »

Utilisez ce guide comme compagnon pratique tout au long du cours. Il n’est
pas destiné à remplacer les leçons. Il vous aide à décider par où commencer, ce qu’il faut
rechercher dans chaque leçon et comment relier les idées pour créer une petite démonstration d’agent
fonctionnelle.

Si c’est votre première visite, commencez simplement :

1. Lisez le [Configuration du cours](./00-course-setup/README.md).
2. Suivez les leçons 01 à 06 dans l’ordre.
3. Gardez à l’esprit une petite idée de démonstration pendant votre apprentissage.
4. Après chaque leçon, demandez-vous : « Que peut faire mon agent maintenant qu’il ne pouvait pas faire
   avant ? »

## Une démonstration simple à garder à l’esprit

Pour apprendre les agents, une bonne méthode consiste à suivre une idée de démonstration tout au long du cours.

Exemple de démonstration : **un agent assistant de cours**.

L’utilisateur demande :

> « Je veux apprendre comment les agents utilisent les outils. Trouve les bonnes leçons, résume ce que
> je devrais lire en premier et propose-moi un court exercice pratique. »

Un chatbot ordinaire peut répondre à partir de ce qu’il sait déjà. Un agent peut faire davantage :

1. **Lire ou rechercher dans les fichiers du cours** pour trouver les bonnes leçons.
2. **Utiliser des outils** pour récupérer des liens vers les leçons, des exemples ou des ressources complémentaires.
3. **Planifier** un court parcours d’apprentissage au lieu de fournir une longue réponse.
4. **Utiliser le contexte** de la conversation en cours pour rester concentré sur l’objectif de
   l’apprenant.
5. **Mémoriser des préférences utiles** si l’application prend en charge la mémoire.
6. **Afficher les traces, les citations ou les journaux** pour que l’utilisateur puisse comprendre ce qui s’est passé.
7. **Appliquer des garde-fous** avant d’effectuer des actions risquées ou d’utiliser des données sensibles.

À mesure que vous étudiez chaque leçon, revenez à cette démonstration et demandez-vous : quelle nouvelle capacité
cette leçon apporterait-elle ?

## Ce que vous vous apprêtez à créer

À la fin du cours, vous devriez être capable d’expliquer et de créer des systèmes d’agents
qui combinent les éléments suivants :

| Élément | Signification en termes simples | Dans la démonstration |
|------|------------------------|-------------|
| Modèle | Le moteur de raisonnement qui interprète la demande de l’utilisateur | Comprend que l’apprenant cherche des leçons sur l’utilisation des outils |
| Outils | Fonctions, API, fichiers, navigateurs ou services que l’agent peut utiliser | Recherche dans le dépôt ou récupère le contenu des leçons |
| Connaissances | Documents ou données utilisés pour étayer la réponse | Fichiers README du cours et matériel des leçons |
| Contexte | Informations incluses dans le prochain appel au modèle | L’objectif de l’utilisateur et les résultats des outils |
| Mémoire | Informations enregistrées pour une utilisation ultérieure | L’apprenant préfère les exemples pratiques en Python |
| Planification | Décomposition d’un objectif plus vaste en étapes plus petites | Trouver des leçons, les résumer, proposer un exercice |
| Orchestration | Répartition du travail entre outils, étapes ou agents | Un planificateur appelle un outil de recherche, puis un outil de synthèse |
| Confiance | Sécurité, sûreté, évaluation et observabilité | Consigne les appels aux outils et demande confirmation avant les actions à fort impact |

## Modèles, fournisseurs et connexion

La plupart des exemples Python dans le cloud utilisent le **Microsoft Agent Framework (MAF)** avec
`FoundryChatClient` et un déploiement de modèle dans un projet **Microsoft Foundry** .
Le code de l’agent et les outils s’exécutent dans votre application ou le noyau de votre notebook ; l’appel à
`as_agent()` ne crée pas d’agent Foundry enregistré. Quelques leçons appellent directement Azure
OpenAI via l’API Responses, tandis que la leçon 17 s’exécute localement avec
Foundry Local. Suivez les prérequis de chaque leçon et la [Configuration du cours](./00-course-setup/README.md).

Pour Foundry, connectez-vous avec `az login` dans le même environnement que votre noyau
Jupyter. Un compte Microsoft personnel avec un abonnement Azure est pris en charge ;
vous n’avez pas besoin d’un compte professionnel ou scolaire ni d’un nouveau locataire. Le projet Foundry
doit se trouver dans le locataire et l’abonnement sélectionnés, et l’utilisateur connecté doit disposer du rôle
de **utilisateur Foundry** sur le projet ((anciennement **Azure AI User**) ) ou d’autorisations équivalentes sur le plan de données
du projet. La Configuration du cours explique le choix du locataire, l’attribution facultative
`AZURE_TENANT_ID`, des rôles et la vérification de la configuration.

Le cours fixe les versions de ses dépendances SDK principales dans [`requirements.txt`](../../requirements.txt).
Certaines leçons ont des prérequis distincts. Par exemple, le workflow de la leçon 11
illustre une collaboration en processus et ne nécessite pas le SDK A2A ; installez les dépendances A2A
facultatives, dont les versions sont fixées séparément, [facultatives pour A2A](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
uniquement lorsque vous vous connectez à un agent A2A distant.

Choisissez un fournisseur en fonction de la leçon et de votre environnement :

- **Microsoft Foundry** — le principal parcours cloud pour les notebooks agent-framework.
- **Azure OpenAI** — utilisé directement par certains exemples ; son point de terminaison et ses paramètres de déploiement
  sont distincts des paramètres du projet Foundry.
- **Foundry Local** — exécute des modèles sur l’appareil via une API compatible avec OpenAI,
  sans projet cloud. Consultez la [Configuration du cours](./00-course-setup/README.md).
- **MiniMax** — un fournisseur facultatif compatible avec OpenAI pour certains exemples.

Les exemples du cours n’utilisent plus GitHub Models, qui a été retiré en juillet 2026 et
ne prend pas en charge l’API Responses. Les notes de publication historiques peuvent encore mentionner
la migration.

Pour comparer les **agents à invites Foundry**, **agents hébergés**, et le runtime facultatif du
**harnais Microsoft Copilot** , commencez par [la présentation des types d’agents de la leçon 02
du cours](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
Le harnais est un choix de runtime pour un agent à invites, et non un type d’agent distinct ;
il reste en préversion et n’est pas recommandé pour les charges de travail en production.

## Choisissez votre parcours d’apprentissage

Vous pouvez suivre le cours complet dans l’ordre ou passer directement à un parcours selon ce que vous souhaitez
créer.

| Si votre objectif est de… | Commencez par | Puis étudiez |
|-----------------------|------------|------------|
| Comprendre ce que sont les agents | 01, 02, 03 | 04, 05, 06 |
| Créer un agent qui utilise des outils | 04 | 05, 07, 14 |
| Créer un agent basé sur RAG | 05 | 04, 06, 12 |
| Concevoir des workflows en plusieurs étapes | 07 | 08, 09, 14 |
| Comprendre les systèmes multi-agents | 08 | 07, 09, 11 |
| Préparer les agents pour la production | 06, 10 | 12, 13, 16, 18 |
| Déployer et mettre à l’échelle des agents sur Foundry | 10, 16 | 06, 13, 18 |
| Créer des agents locaux / fonctionnant hors ligne en priorité | 17 | 04, 05, 11 |
| Explorer les protocoles et l’automatisation du navigateur | 11, 15 | 10, 18 |

Conseil : si vous débutez avec les agents, ne faites pas l’impasse sur les leçons 01 à 06. Elles vous donnent le
vocabulaire dont vous aurez besoin pour la suite du cours.

## Guide leçon par leçon

| Leçon | Ce que vous apprendrez | À essayer après la leçon |
|--------|----------------|---------------------------|
| [01 - Introduction aux agents IA](./01-intro-to-ai-agents/README.md) | Ce qui distingue un agent d’un chatbot élémentaire. | Présentez votre idée de démonstration comme un agent, et pas seulement comme une application de chat. |
| [02 - Frameworks agentiques](./02-explore-agentic-frameworks/README.md) | Comment les frameworks facilitent l’utilisation des modèles, des outils, de l’état et des workflows, et quelles sont les différences entre les types d’agents Microsoft. | Déterminez si votre démonstration nécessite un agent en processus, un agent à invites enregistré, le runtime de harnais en préversion ou un agent hébergé. |
| [03 - Modèles de conception agentiques](./03-agentic-design-patterns/README.md) | Modèles courants pour concevoir le comportement des agents. | Esquissez le parcours utilisateur avant d’écrire du code. |
| [04 - Utilisation des outils](./04-tool-use/README.md) | Comment les agents appellent des outils pour obtenir des données ou agir. | Définissez un outil dont votre agent de démonstration aurait besoin. |
| [05 - RAG agentique](./05-agentic-rag/README.md) | Comment la recherche documentaire ancre les réponses des agents dans des documents ou des données. | Décidez quelle source de connaissances votre démonstration devrait consulter. |
| [06 - Agents dignes de confiance](./06-building-trustworthy-agents/README.md) | Comment ajouter des garde-fous, une supervision et un comportement plus sûr. | Ajoutez une règle précisant quand l’agent doit d’abord demander à l’utilisateur. |
| [07 - Conception de la planification](./07-planning-design/README.md) | Comment les agents décomposent les objectifs complexes en étapes plus petites. | Rédigez un plan en trois étapes pour la demande de votre démonstration. |
| [08 - Conception multi-agents](./08-multi-agent/README.md) | Comment les dépendances séquentielles et la répartition simultanée des tâches/suivie de leur regroupement coordonnent des agents spécialisés. | Déterminez si les agents peuvent travailler indépendamment ou si l’un doit recevoir le résultat d’un autre. |
| [09 - Métacognition](./09-metacognition/README.md) | Comment les agents peuvent examiner et améliorer leurs propres résultats. | Ajoutez une vérification finale avant que l’agent ne réponde. |
| [10 - Agents IA en production](./10-ai-agents-production/README.md) | Ce qui change lorsqu’un agent passe de la démonstration à la production. | Énumérez les éléments à surveiller : qualité, coût, latence, échecs. |
| [11 - Protocoles agentiques](./11-agentic-protocols/README.md) | Comment MCP, A2A et NLWeb connectent les agents aux outils, aux données et à d’autres agents. Les exemples MCP utilisent le SDK Python 2.x actuel ; le workflow du notebook s’exécute en processus et les dépendances A2A distantes sont facultatives. | Repérez où un protocole standard pourrait simplifier l’intégration et distinguez la collaboration locale de la communication A2A à distance. |
| [12 - Ingénierie du contexte](./12-context-engineering/README.md) | Comment sélectionner, réduire, isoler et gérer le contexte. | Décidez ce qui doit figurer dans l’invite et ce qui doit en être exclu. |
| [13 - Mémoire des agents](./13-agent-memory/README.md) | Comment les agents peuvent enregistrer des informations utiles entre les interactions. | Choisissez une préférence sans risque dont votre démonstration pourrait se souvenir. |
| [14 - Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Composants de base propres au framework pour les agents et les workflows, ainsi que l’hébergement d’agents LangChain/et LangGraph sur Microsoft Foundry. | Associez les étapes de votre démonstration aux concepts du framework. |
| [15 - Agents utilisant un ordinateur](./15-browser-use/README.md) | Comment les agents peuvent interagir avec des navigateurs ou des interfaces utilisateur, y compris des exemples concrets comme Microsoft Project Opal. | Choisissez une tâche de navigateur qui devrait toujours nécessiter la confirmation de l’utilisateur. |
| [16 - Déploiement d’agents évolutifs](./16-deploying-scalable-agents/README.md) | Comment faire passer un agent du prototype à un déploiement évolutif et observable en production sur Microsoft Foundry (agents hébergés, routage des modèles, mise en cache, seuils d’évaluation, tests de fumée). | Énumérez les aspects de production encore à prendre en compte pour votre démonstration : hébergement, routage, coût, évaluation. |
| [17 - Création d’agents IA locaux](./17-creating-local-ai-agents/README.md) | Comment créer des agents privilégiant le local qui s’exécutent entièrement sur votre machine avec Foundry Local et Qwen (outils locaux, RAG local, MCP local). | Décidez quelles parties de votre démonstration devraient rester privées et s’exécuter localement. |
| [18 - Sécurisation des agents IA](./18-securing-ai-agents/README.md) | Comment rendre les actions des agents plus faciles à auditer et à protéger contre toute falsification. | Décidez quelles actions de votre démonstration devraient être journalisées ou faire l’objet d’un reçu. |

## Validation des agents déployés avec des tests de fumée

Lorsque vous déployez un agent (leçon 16), un **test de fumée** est la première vérification la moins coûteuse pour
confirmer que le déploiement répond effectivement. Ce dépôt fournit des catalogues prêts à l’emploi
dans [tests/](./tests/README.md) pour les agents déployables des leçons
01, 04, 05 et 16, intégrés à l’
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) action GitHub
. Exécutez-les depuis l’onglet **Actions** après avoir déployé l’agent de la leçon.
Les tests de fumée constituent un premier filtre — les évaluations hors ligne et en ligne des (leçons 10 et 16)
vous indiquent à quel point *l’agent est* performant.

## Idées clés expliquées simplement

### Outils

Un outil est une fonction que l’agent peut appeler pour effectuer des tâches en dehors du modèle. Un bon outil
a un nom clair, une tâche précise, des entrées typées, une sortie prévisible et une méthode sûre
pour gérer les échecs.

Pour la démonstration de l’assistant de cours, un outil pourrait :

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG et connaissances

Le RAG aide l’agent à répondre à partir de sources documentaires plutôt que de deviner. Dans ce
cours, ces sources peuvent être les fichiers README des leçons, des exemples de code ou des ressources externes
liées aux leçons.

Utilisez le RAG lorsque la réponse doit s’appuyer sur des documents, des données ou des fichiers
du projet à jour.

### Planification

La planification est utile lorsque la demande comporte plusieurs étapes. Gardez les plans courts et
suffisamment visibles pour qu’un développeur ou un utilisateur puisse les examiner.

Pour la démonstration, un plan pourrait être :

1. Trouver les leçons portant sur l’utilisation des outils.
2. Résumer les leçons les plus pertinentes.
3. Recommander un exercice pratique.

### Contexte

Le contexte correspond à ce que le modèle voit à cet instant. Un contexte trop limité peut amener l’agent à
passer à côté de détails importants. Un contexte trop abondant peut rendre l’agent plus lent, plus coûteux
ou plus facile à perturber.

Une bonne ingénierie du contexte consiste à choisir les bonnes informations pour le prochain appel
au modèle.

### Mémoire

La mémoire correspond aux informations enregistrées pour plus tard. N’enregistrez pas tout. Ne sauvegardez des informations
que si elles sont utiles, sans risque et faciles à mettre à jour ou à supprimer.

Par exemple, il peut être utile de retenir que « l’apprenant préfère les exemples en Python ».
En général, il ne faut pas mémoriser les données personnelles sensibles.

### Évaluation et observabilité

L’évaluation pose la question suivante : l’agent a-t-il fait ce qu’il fallait ?

L’observabilité pose la question suivante : peut-on voir comment cela s’est passé ?

Pour les agents en production, suivez les appels au modèle, les appels aux outils, le contexte récupéré,
la latence, le coût, les échecs et les commentaires des utilisateurs.

### Confiance et sécurité

Des agents dignes de confiance ont besoin de plus qu’un prompt utile. Utilisez des outils aux privilèges minimaux,
une approbation humaine pour les actions à fort impact, la suppression des données si nécessaire, ainsi que des journaux ou
des justificatifs pour les actions qui doivent être auditées.

## Une routine de révision de 15 minutes

Suivez cette routine après chaque leçon :

1. **Résumer la leçon en une phrase.**
2. **Nommer la nouvelle capacité de l’agent.** Par exemple : l’utilisation d’outils, la recherche d’informations,
   la planification, la mémoire, l’observabilité ou la sécurité.
3. **L’ajouter à la démo de l’assistant de cours.** Qu’est-ce qui change maintenant dans la démo ?
4. **Repérer le risque.** Que pourrait-il se passer si cette capacité était mal utilisée ?
5. **Rédiger une question de test.** Comment vérifieriez-vous que l’agent se comporte correctement ?

## Autoévaluation rapide

Avant de poursuivre, essayez de répondre à ces questions :

1. Que peut faire un agent qu’un chatbot classique ne peut pas faire seul ?
2. De quel outil votre agent aurait-il besoin en premier, et pourquoi ?
3. Quelle source de connaissances devrait étayer la réponse de l’agent ?
4. Quel contexte faut-il inclure dans le prochain appel au modèle ?
5. Que devrait mémoriser l’agent, et qu’est-ce qu’il devrait éviter de stocker ?
6. Dans quels cas l’agent devrait-il demander l’approbation d’un humain ?
7. Quels journaux, traces ou justificatifs vous aideraient à déboguer ou à auditer l’agent plus tard ?

## Exercice de projet de fin de cours suggéré

À la fin du cours, créez un petit agent qui aide un apprenant à parcourir ce
dépôt.

Version minimale :

- Accepter un sujet proposé par l’utilisateur.
- Trouver les leçons les plus pertinentes.
- Résumer ce qu’il faut lire en premier.
- Proposer un exercice pratique à réaliser.
- Indiquer les fichiers de leçon ou les liens utilisés.

Version avancée :

- Mémoriser le langage de programmation préféré de l’apprenant.
- Établir un plan simple avant de répondre.
- Ajouter une étape d’autoévaluation avant la réponse finale.
- Consigner les appels aux outils et les sources récupérées.
- Demander confirmation avant d’ouvrir le navigateur ou de lancer des tâches d’automatisation de l’interface utilisateur.

Cela vous offre une façon simple, mais réaliste, de mettre en pratique les outils, le RAG, la planification,
le contexte, la mémoire, l’observabilité et la confiance dans un même projet.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->