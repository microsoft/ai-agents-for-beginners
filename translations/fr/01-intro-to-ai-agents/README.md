[![Introduction aux agents IA](../../../translated_images/fr/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Cliquez sur l’image ci-dessus pour regarder la vidéo de cette leçon)_

# Introduction aux agents IA et à leurs cas d’utilisation

Bienvenue dans le cours **Les agents IA pour débutants** !! Ce cours vous apporte les connaissances fondamentales — ainsi que du code fonctionnel — pour commencer à créer des agents IA à partir de zéro.

Venez nous dire bonjour dans la <a href="https://discord.gg/kzRShWzttr" target="_blank">communauté Azure AI sur Discord</a> — elle regorge d’apprenants et de concepteurs d’IA qui seront ravis de répondre à vos questions.

Avant de nous lancer dans la création, assurons-nous de bien comprendre ce qu’est un agent IA *et* quand il est judicieux d’en utiliser un.

---

## Introduction

Cette leçon aborde les points suivants :

- Ce que sont les agents IA et les différents types qui existent
- Les types de tâches auxquels les agents IA sont le mieux adaptés
- Les composants fondamentaux que vous utiliserez pour concevoir une solution agentique

## Objectifs pédagogiques

À la fin de cette leçon, vous devriez être en mesure de :

- Expliquer ce qu’est un agent IA et en quoi il diffère d’une solution d’IA classique
- Savoir quand faire appel à un agent IA (et quand ne pas le faire)
- Esquisser la conception d’une solution agentique de base pour un problème du monde réel

---

## Définition des agents IA et types d’agents IA

### Que sont les agents IA ?

Voici une façon simple de voir les choses :

> **Les agents IA sont des systèmes qui permettent aux grands modèles de langage (LLM) d’ *agir réellement* — en leur fournissant des outils et des connaissances pour agir sur le monde, et pas seulement répondre à des invites.**

Examinons cela de plus près :

- **Système** — Un agent IA n’est pas une chose unique. C’est un ensemble d’éléments qui fonctionnent ensemble. À la base, chaque agent comporte trois éléments :
  - **Environnement** — L’espace dans lequel l’agent fonctionne. Pour un agent de réservation de voyage, il s’agirait de la plateforme de réservation elle-même.
  - **Capteurs** — La façon dont l’agent lit l’état actuel de son environnement. Notre agent de voyage pourrait vérifier la disponibilité des hôtels ou les tarifs des vols.
  - **Actionneurs** — La façon dont l’agent agit. L’agent de voyage pourrait réserver une chambre, envoyer une confirmation ou annuler une réservation.

![Que sont les agents IA ?](../../../translated_images/fr/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Grands modèles de langage** — Les agents existaient avant les LLM, mais ce sont les LLM qui rendent les agents modernes si puissants. Ils peuvent comprendre le langage naturel, raisonner en tenant compte du contexte et transformer une demande utilisateur vague en plan d’action concret.

- **Effectuer des actions** — Sans système d’agent, un LLM ne fait que générer du texte. Dans un système d’agent, le LLM peut réellement *exécuter* des étapes — rechercher dans une base de données, appeler une API, envoyer un message.

- **Accès aux outils** — Les outils qu’un agent peut utiliser dépendent de (1) l’environnement dans lequel il s’exécute et de (2) ce que le développeur a choisi de lui fournir. Un agent de voyage pourrait rechercher des vols, mais pas modifier les dossiers des clients — tout dépend de ce que vous configurez.

- **Mémoire et connaissances** — Les agents peuvent disposer d’une mémoire à court terme (la conversation en cours) et d’une mémoire à long terme (une base de données clients, les interactions passées). L’agent de voyage pourrait « se souvenir » que vous préférez les sièges côté fenêtre.

---

### Les différents types d’agents IA

Les agents ne sont pas tous conçus de la même façon. Voici un aperçu des principaux types, avec un agent de réservation de voyage comme exemple :

| **Type d’agent** | **Fonctionnement** | **Exemple d’agent de voyage** |
|---|---|---|
| **Agents réflexes simples** | Suivent des règles codées en dur — sans mémoire ni planification. | Détecte un courriel de réclamation → le transmet au service client. Rien de plus. |
| **Agents réflexes fondés sur un modèle** | Conservent un modèle interne du monde et le mettent à jour au fil des changements. | Suivent l’historique des prix des vols et signalent les itinéraires dont le prix augmente soudainement. |
| **Agents fondés sur des objectifs** | Ont un objectif en tête et déterminent comment l’atteindre étape par étape. | Réserve un voyage complet (vols, voiture, hôtel) au départ de votre emplacement actuel pour vous conduire à destination. |
| **Agents fondés sur l’utilité** | Ne se contentent pas de trouver *une* solution — ils trouvent la *meilleure* en évaluant les compromis. | Équilibrent le coût et la commodité pour trouver le voyage qui répond le mieux à vos préférences. |
| **Agents apprenants** | S’améliorent avec le temps en tirant des enseignements des commentaires. | Ajustent les recommandations de réservation futures en fonction des résultats des enquêtes après le voyage. |
| **Agents hiérarchiques** | Un agent de haut niveau décompose le travail en sous-tâches et les délègue à des agents de niveau inférieur. | Une demande d’« annulation du voyage » est répartie en plusieurs tâches : annuler le vol, l’hôtel et la location de voiture — chacune étant prise en charge par un sous-agent. |
| **Systèmes multi-agents (SMA)** | Plusieurs agents indépendants travaillent ensemble (ou sont en concurrence). | Coopération : des agents distincts s’occupent des hôtels, des vols et des loisirs. Concurrence : plusieurs agents rivalisent pour réserver des chambres d’hôtel au meilleur prix. |

Les plateformes Microsoft classent également les agents selon l’entité qui exécute l’orchestration — la logique qui détermine quelle étape vient ensuite. Ces choix de plateforme sont distincts des types définis ci-dessus selon leur comportement : votre assistant de voyage pourrait utiliser l’orchestration de Microsoft ou votre propre code. Comparez les options dans [Aperçu des types d’agents Microsoft dans la leçon 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Quand utiliser des agents IA

Le fait que vous *puissiez* utiliser un agent IA ne signifie pas que vous *devriez toujours le*. . Voici les situations où les agents excellent vraiment :

![Quand utiliser des agents IA ?](../../../translated_images/fr/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Problèmes ouverts** — Lorsque les étapes de résolution d’un problème ne peuvent pas être préprogrammées. Le LLM doit déterminer le chemin à suivre de manière dynamique.
- **Processus en plusieurs étapes** — Tâches qui nécessitent d’utiliser des outils à plusieurs étapes, et pas seulement une recherche ou une génération unique.
- **Amélioration au fil du temps** — Lorsque vous souhaitez que le système gagne en intelligence grâce aux commentaires des utilisateurs ou aux signaux de l’environnement.

Nous verrons plus en détail quand (et quand *ne pas*) utiliser des agents IA dans la leçon **Créer des agents IA fiables** plus loin dans le cours.

---

## Notions de base des solutions agentiques

### Développement d’agents

La première chose à faire pour créer un agent est de définir *ce qu’il peut faire* — ses outils, ses actions et ses comportements.

Dans ce cours, nous utilisons le **Microsoft Foundry Agent Service** comme plateforme principale. Il prend en charge :

- Les modèles de fournisseurs tels qu’OpenAI, Mistral et Meta (Llama)
- Les données sous licence de fournisseurs comme Tripadvisor
- Les définitions d’outils OpenAPI 3.0 standardisées

### Modèles agentiques

Vous communiquez avec les LLM au moyen d’invites. Avec les agents, vous ne pouvez pas toujours rédiger manuellement chaque invite : l’agent doit agir en plusieurs étapes. C’est là qu’interviennent les **modèles agentiques** . Ce sont des stratégies réutilisables pour inviter les LLM et orchestrer leur fonctionnement de façon plus évolutive et fiable.

Ce cours s’articule autour des modèles agentiques les plus courants et les plus utiles.

### Cadres agentiques

Les cadres agentiques fournissent aux développeurs des modèles, des outils et une infrastructure prêts à l’emploi pour créer des agents. Ils facilitent les tâches suivantes :

- Configurer les outils et les capacités
- Observer ce que fait l’agent (et déboguer les problèmes éventuels)
- Collaborer entre plusieurs agents

Dans ce cours, nous nous concentrons sur le **Microsoft Agent Framework (MAF)** pour créer des agents prêts pour la production.

---

## Exemples de code

Avant d’exécuter le notebook Python, effectuez les [étapes de configuration du cours et les vérifications de connexion](../00-course-setup/README.md#verify-your-setup). Un compte Microsoft personnel ayant accès au projet Foundry suffit.

- 🐍 Python : [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET : [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Des questions ?

Rejoignez le [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) pour échanger avec d’autres apprenants, participer aux permanences et obtenir des réponses de la communauté à vos questions sur les agents IA.


---

## Test rapide de cet agent (Facultatif)

Une fois que vous aurez appris à déployer des agents dans la [leçon 16](../16-deploying-scalable-agents/README.md), vous pourrez ajouter une vérification rapide de l’état de santé après le déploiement pour l’agent de cette leçon `TravelAgent` à l’aide du catalogue prêt à l’emploi [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Consultez [`tests/README.md`](../tests/README.md) pour savoir comment l’exécuter.

---

## Leçon précédente

[Configuration du cours](../00-course-setup/README.md)

## Leçon suivante

[Exploration des cadres agentiques](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->