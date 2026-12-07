# Agents IA pour débutants - Guide d’étude

Utilisez ce guide comme compagnon pratique tout au long du cours. Il
ne remplace pas les leçons. Il vous aide à choisir par où commencer, ce qu’il faut
rechercher dans chaque leçon et comment relier les concepts pour créer une petite
démo d’agent fonctionnelle.

Si vous découvrez ce cours, commencez simplement :

1. Lisez la [Configuration du cours](./00-course-setup/README.md).
2. Suivez les leçons 01 à 06 dans l’ordre.
3. Gardez une petite idée de démo à l’esprit pendant votre apprentissage.
4. Après chaque leçon, demandez-vous : « Que peut faire mon agent maintenant qu’il ne pouvait pas faire
   avant ? »

## Une démo simple à garder à l’esprit

Pour bien apprendre à créer des agents, vous pouvez suivre une même idée de démo tout au long du cours.

Exemple de démo : **un agent assistant de cours**.

L’utilisateur demande :

> « Je veux comprendre comment les agents utilisent des outils. Trouve les bonnes leçons, résume ce que
> je devrais lire en premier et propose-moi un court exercice pratique. »

Un chatbot classique peut répondre à partir de ce qu’il sait déjà. Un agent peut faire davantage :

1. **Lire les fichiers du cours ou y effectuer des recherches** pour trouver les bonnes leçons.
2. **Utiliser des outils** pour récupérer des liens vers les leçons, des exemples ou des ressources complémentaires.
3. **Planifier** un court parcours d’apprentissage au lieu de fournir une seule longue réponse.
4. **Utiliser le contexte** de la conversation en cours pour rester concentré sur l’objectif de
   l’apprenant.
5. **Mémoriser les préférences utiles** si l’application prend en charge la mémoire.
6. **Afficher des traces, des citations ou des journaux** pour que l’utilisateur puisse comprendre ce qui s’est passé.
7. **Appliquer des garde-fous** avant d’effectuer des actions risquées ou d’utiliser des données sensibles.

En étudiant chaque leçon, revenez à cette démo et demandez-vous : quelle nouvelle capacité
cette leçon lui apporterait-elle ?

## Ce que vous allez construire

À la fin du cours, vous devriez être capable d’expliquer et de construire des systèmes d’agents
qui combinent les éléments suivants :

| Élément | Signification en termes simples | Dans la démo |
|------|------------------------|-------------|
| Modèle | Le moteur de raisonnement qui interprète la demande de l’utilisateur | Comprend que l’apprenant veut des leçons sur l’utilisation des outils |
| Outils | Fonctions, API, fichiers, navigateurs ou services que l’agent peut utiliser | Effectue des recherches dans le dépôt ou récupère le contenu des leçons |
| Connaissances | Documents ou données servant à étayer la réponse | Fichiers README du cours et contenu des leçons |
| Contexte | Informations incluses dans le prochain appel au modèle | L’objectif de l’utilisateur et les résultats des outils |
| Mémoire | Informations enregistrées pour une utilisation ultérieure | L’apprenant préfère les exemples pratiques en Python |
| Planification | Décomposition d’un objectif plus vaste en étapes plus petites | Trouver des leçons, les résumer et suggérer un exercice |
| Orchestration | Répartition du travail entre outils, étapes ou agents | Un planificateur appelle un outil de recherche, puis un outil de synthèse |
| Confiance | Sûreté, sécurité, évaluation et observabilité | Consigne les appels d’outils et demande confirmation avant les actions à fort impact |

## Modèles, fournisseurs et connexion

La plupart des exemples Python dans le cloud utilisent **Microsoft Agent Framework (MAF)** avec
`FoundryChatClient` et un déploiement de modèle dans un projet **Microsoft Foundry** .
Le code et les outils de l’agent s’exécutent dans votre application ou le noyau de votre notebook ; appeler
`as_agent()` ne crée pas d’agent Foundry enregistré. Certaines leçons appellent Azure
OpenAI directement via l’API Responses, tandis que la leçon 17 s’exécute localement avec
Foundry Local. Suivez les prérequis de chaque leçon et la [Configuration du cours](./00-course-setup/README.md).

Pour Foundry, connectez-vous avec `az login` dans le même environnement que votre noyau Jupyter
. Un compte Microsoft personnel avec un abonnement Azure est pris en charge ;
vous n’avez pas besoin d’un compte professionnel ou scolaire ni d’un nouveau locataire. Le projet Foundry
doit se trouver dans le locataire et l’abonnement sélectionnés, et l’utilisateur connecté doit disposer
du rôle **Foundry User** sur le projet (anciennement **Azure AI User**) ou d’autorisations équivalentes sur le plan de données
. La configuration du cours explique la sélection du locataire, l’utilisation facultative de
`AZURE_TENANT_ID`, l’attribution des rôles et la vérification de la configuration.

Le cours fixe les versions de ses dépendances SDK principales dans [`requirements.txt`](../../requirements.txt).
Certaines leçons ont des prérequis distincts. Par exemple, le workflow de la leçon 11
illustre une collaboration dans le même processus et ne nécessite pas le SDK A2A ; installez
les [dépendances A2A facultatives](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
dont les versions sont fixées séparément uniquement pour vous connecter à un agent A2A distant.

Choisissez un fournisseur en fonction de la leçon et de votre environnement :

- **Microsoft Foundry** — l’option cloud principale pour les notebooks agent-framework.
- **Azure OpenAI** — utilisé directement par certains exemples ; ses paramètres de point de terminaison et de déploiement
  sont distincts des paramètres du projet Foundry.
- **Foundry Local** — exécute des modèles sur l’appareil via une API compatible avec OpenAI,
  sans projet cloud. Consultez la [Configuration du cours](./00-course-setup/README.md).
- **MiniMax** — un fournisseur facultatif compatible avec OpenAI pour certains exemples.

Les exemples du cours n’utilisent plus GitHub Models, retiré en juillet 2026 et
qui ne prend pas en charge l’API Responses. D’anciennes notes de version peuvent encore mentionner
la migration.

Pour comparer les **agents de prompt Foundry**, **agents hébergés**, et l’environnement d’exécution facultatif
**Microsoft Copilot harness** , commencez par [l’aperçu des types d’agents
de la leçon 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
Le harness est un environnement d’exécution pour un agent de prompt, et non un type d’agent distinct ;
il reste en préversion et n’est pas recommandé pour les charges de travail en production.

## Choisissez votre parcours d’apprentissage

Vous pouvez suivre le cours complet dans l’ordre ou choisir directement un parcours selon ce que vous souhaitez
construire.

| Si votre objectif est de... | Commencez par | Puis étudiez |
|-----------------------|------------|------------|
| Comprendre ce que sont les agents | 01, 02, 03 | 04, 05, 06 |
| Construire un agent qui utilise des outils | 04 | 05, 07, 14 |
| Construire un agent fondé sur le RAG | 05 | 04, 06, 12 |
| Concevoir des workflows à plusieurs étapes | 07 | 08, 09, 14 |
| Comprendre les systèmes multi-agents | 08 | 07, 09, 11 |
| Préparer les agents pour la production | 06, 10 | 12, 13, 16, 18 |
| Déployer et dimensionner des agents sur Foundry | 10, 16 | 06, 13, 18 |
| Construire des agents locaux / privilégiant le fonctionnement hors ligne | 17 | 04, 05, 11 |
| Explorer les protocoles et l’automatisation du navigateur | 11, 15 | 10, 18 |

Conseil : si vous débutez avec les agents, ne sautez pas les leçons 01 à 06. Elles vous donnent le
vocabulaire nécessaire pour la suite du cours.

## Guide leçon par leçon

| Leçon | Ce que vous apprenez | À essayer après la leçon |
|--------|----------------|---------------------------|
| [01 - Introduction aux agents IA](./01-intro-to-ai-agents/README.md) | Ce qui distingue un agent d’un chatbot classique. | Expliquez votre idée de démo en tant qu’agent, et non comme une simple application de chat. |
| [02 - Frameworks agentiques](./02-explore-agentic-frameworks/README.md) | Comment les frameworks facilitent la gestion des modèles, outils, états et workflows, et les différences entre les types d’agents Microsoft. | Choisissez si votre démo nécessite un agent dans le même processus, un agent de prompt enregistré, l’environnement harness en préversion ou un agent hébergé. |
| [03 - Modèles de conception agentiques](./03-agentic-design-patterns/README.md) | Modèles courants pour concevoir le comportement des agents. | Esquissez le parcours utilisateur avant d’écrire du code. |
| [04 - Utilisation des outils](./04-tool-use/README.md) | Comment les agents appellent des outils pour obtenir des données ou agir. | Définissez un outil dont votre agent de démo aurait besoin. |
| [05 - RAG agentique](./05-agentic-rag/README.md) | Comment la recherche d’informations permet d’étayer les réponses des agents avec des documents ou des données. | Décidez quelle source de connaissances votre démo devrait interroger. |
| [06 - Agents dignes de confiance](./06-building-trustworthy-agents/README.md) | Comment ajouter des garde-fous, une supervision et des comportements plus sûrs. | Ajoutez une règle précisant quand l’agent doit d’abord demander l’avis de l’utilisateur. |
| [07 - Conception de la planification](./07-planning-design/README.md) | Comment les agents décomposent des objectifs plus vastes en étapes plus petites. | Rédigez un plan en trois étapes pour la demande de votre démo. |
| [08 - Conception multi-agents](./08-multi-agent/README.md) | Comment les dépendances séquentielles et les workflows de répartition concurrente/et de regroupement coordonnent des agents spécialisés. | Déterminez si les agents peuvent travailler indépendamment ou si l’un doit recevoir le résultat d’un autre. |
| [09 - Métacognition](./09-metacognition/README.md) | Comment les agents peuvent examiner et améliorer leurs propres résultats. | Ajoutez une dernière auto-vérification avant que l’agent ne réponde. |
| [10 - Agents IA en production](./10-ai-agents-production/README.md) | Ce qui change lorsqu’un agent passe de la démo à la production. | Listez les éléments à surveiller : qualité, coût, latence, échecs. |
| [11 - Protocoles agentiques](./11-agentic-protocols/README.md) | Comment MCP, A2A et NLWeb connectent les agents aux outils, aux données et à d’autres agents. Les exemples MCP utilisent le SDK Python actuel 2.x ; le workflow du notebook s’exécute dans le même processus et les dépendances A2A distantes sont facultatives. | Identifiez où un protocole standard pourrait simplifier l’intégration et distinguez la collaboration locale de la communication A2A distante. |
| [12 - Ingénierie du contexte](./12-context-engineering/README.md) | Comment sélectionner, réduire, isoler et gérer le contexte. | Déterminez ce qui doit figurer dans le prompt et ce qui doit en être exclu. |
| [13 - Mémoire des agents](./13-agent-memory/README.md) | Comment les agents peuvent enregistrer des informations utiles d’une interaction à l’autre. | Choisissez une préférence non sensible que votre démo pourrait mémoriser. |
| [14 - Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Composants propres au framework pour les agents et les workflows, ainsi que l’hébergement d’agents LangChain/LangGraph sur Microsoft Foundry. | Associez les étapes de votre démo aux concepts du framework. |
| [15 - Agents utilisant un ordinateur](./15-browser-use/README.md) | Comment les agents peuvent interagir avec un navigateur ou une interface utilisateur, avec des exemples concrets comme Microsoft Project Opal. | Choisissez une tâche dans le navigateur qui devrait toujours nécessiter une confirmation de l’utilisateur. |
| [16 - Déploiement d’agents évolutifs](./16-deploying-scalable-agents/README.md) | Comment faire passer un agent du prototype à un déploiement de production évolutif et observable sur Microsoft Foundry (agents hébergés, routage des modèles, mise en cache, contrôles d’évaluation, tests de vérification). | Listez les aspects de production dont votre démo doit encore tenir compte : hébergement, routage, coût, évaluation. |
| [17 - Création d’agents IA locaux](./17-creating-local-ai-agents/README.md) | Comment construire des agents privilégiant l’exécution locale, entièrement sur votre machine avec Foundry Local et Qwen (outils locaux, RAG local, MCP local). | Déterminez quelles parties de votre démo doivent rester privées et s’exécuter localement. |
| [18 - Sécurisation des agents IA](./18-securing-ai-agents/README.md) | Comment rendre les actions des agents plus faciles à auditer et les altérations plus faciles à détecter. | Déterminez quelles actions de votre démo doivent être journalisées ou faire l’objet d’un reçu. |

## Validation des agents déployés avec des tests de vérification

Lorsque vous déployez un agent (leçon 16), un **test de vérification** est le premier contrôle le moins coûteux
pour vérifier que le déploiement répond réellement. Ce dépôt fournit des catalogues prêts à l’emploi
dans [tests/](./tests/README.md) pour les agents déployables des leçons
01, 04, 05 et 16, reliés à l’action GitHub
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) .
Exécutez-les depuis l’onglet **Actions** après avoir déployé l’agent de la leçon.
Les tests de vérification constituent un premier contrôle : l’évaluation hors ligne et en ligne (leçons 10 et 16)
vous indique à quel point *performant* est l’agent.

## Les concepts clés en termes simples pour débutants

### Outils

Un outil est quelque chose que l’agent peut appeler pour effectuer une tâche en dehors du modèle. Un bon outil
a un nom clair, une fonction précise, des entrées typées, une sortie prévisible et une manière sûre
de gérer les échecs.

Pour la démo de l’assistant de cours, un outil pourrait être :

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG et connaissances

Le RAG aide l’agent à répondre à partir de sources plutôt que de faire des suppositions. Dans ce
cours, ces sources peuvent être les fichiers README des leçons, des exemples de code ou des ressources
externes liées depuis les leçons.

Utilisez le RAG lorsque la réponse doit s’appuyer sur des documents, des données ou les fichiers actuels
du projet.

### Planification

La planification est utile lorsque la demande comporte plusieurs étapes. Gardez les plans courts et
suffisamment visibles pour qu’un développeur ou un utilisateur puisse les examiner.

Pour la démo, un plan pourrait être :

1. Trouver les leçons liées à l’utilisation des outils.
2. Résumer les leçons les plus pertinentes.
3. Recommander un exercice pratique.

### Contexte

Le contexte est ce que le modèle voit à un instant donné. Trop peu de contexte peut amener l’agent à
manquer des détails importants. Trop de contexte peut rendre l’agent plus lent, plus coûteux
ou plus facile à désorienter.

Une bonne ingénierie du contexte consiste à choisir les bonnes informations pour le prochain
appel au modèle.

### Mémoire

La mémoire correspond aux informations enregistrées pour plus tard. N’enregistrez pas tout. Enregistrez des informations
uniquement lorsqu’elles sont utiles, sûres et faciles à mettre à jour ou à supprimer.

Par exemple, mémoriser que « l’apprenant préfère les exemples en Python » peut être utile.
Il n'est généralement pas nécessaire de mémoriser des données personnelles sensibles.

### Évaluation et observabilité

L’évaluation pose la question suivante : l’agent a-t-il fait ce qu’il fallait ?

L’observabilité pose la question suivante : peut-on voir comment cela s’est passé ?

Pour les agents en production, suivez les appels au modèle, les appels aux outils, le contexte récupéré,
la latence, le coût, les échecs et les commentaires des utilisateurs.

### Confiance et sécurité

Les agents dignes de confiance ont besoin de plus qu’une instruction utile. Utilisez des outils aux privilèges minimaux,
une approbation humaine pour les actions à fort impact, la suppression des données sensibles si nécessaire, ainsi que des journaux ou
des reçus pour les actions qui doivent faire l’objet d’un audit.

## Une routine de révision de 15 minutes

Suivez cette routine après chaque leçon :

1. **Résumez la leçon en une phrase.**
2. **Nommez la nouvelle capacité de l’agent.** Par exemple : utilisation d’outils, récupération,
   planification, mémoire, observabilité ou sécurité.
3. **Ajoutez-la à la démo de l’assistant du cours.** Qu’est-ce qui change maintenant dans la démo ?
4. **Trouvez le risque.** Que pourrait-il se passer si cette capacité était mal utilisée ?
5. **Rédigez une question de test.** Comment vérifieriez-vous que l’agent se comporte bien ?

## Auto-évaluation rapide

Avant de poursuivre, essayez de répondre à ces questions :

1. Que peut faire un agent qu’un chatbot classique ne peut pas faire seul ?
2. De quel outil votre agent aurait-il besoin en premier, et pourquoi ?
3. Quelle source de connaissances devrait étayer la réponse de l’agent ?
4. Quel contexte devrait être inclus dans le prochain appel au modèle ?
5. De quoi l’agent devrait-il se souvenir, et que devrait-il éviter de stocker ?
6. Quand l’agent devrait-il demander une approbation humaine ?
7. Quels journaux, traces ou reçus vous aideraient à déboguer l’agent ou à effectuer un audit ultérieurement ?

## Exercice de synthèse suggéré

À la fin du cours, créez un petit agent qui aide un apprenant à parcourir ce
dépôt.

Version minimale :

- Accepter un sujet proposé par l’utilisateur.
- Trouver les leçons les plus pertinentes.
- Résumer ce qu’il faut lire en premier.
- Proposer une activité pratique à réaliser.
- Indiquer les fichiers de leçon ou les liens utilisés.

Version avancée :

- Mémoriser le langage de programmation préféré de l’apprenant.
- Utiliser un plan simple avant de répondre.
- Ajouter une étape d’auto-évaluation avant la réponse finale.
- Consigner les appels aux outils et les sources récupérées.
- Demander une confirmation avant les tâches d’ouverture du navigateur ou d’automatisation de l’interface utilisateur.

Cela vous donne un moyen simple mais réaliste de mettre en pratique les outils, le RAG, la planification,
le contexte, la mémoire, l’observabilité et la confiance dans un seul projet.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->