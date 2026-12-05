[![Introduction aux Agents IA](../../../translated_images/fr/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Cliquez sur l'image ci-dessus pour regarder la vidéo de cette leçon)_

# Introduction aux Agents IA et Cas d'Utilisation des Agents

Bienvenue dans le cours **Agents IA pour Débutants** ! Ce cours vous donne les connaissances fondamentales — ainsi que du code fonctionnel réel — pour commencer à construire des Agents IA à partir de zéro.

Venez dire bonjour dans la <a href="https://discord.gg/kzRShWzttr" target="_blank">Communauté Discord Azure AI</a> — c'est rempli d'apprenants et de constructeurs d'IA qui sont heureux de répondre aux questions.

Avant de commencer à construire, assurons-nous de bien comprendre ce qu’est un Agent IA *et* quand il est pertinent d’en utiliser un.

---

## Introduction

Cette leçon couvre :

- Ce que sont les Agents IA, et les différents types qui existent
- Quels types de tâches conviennent le mieux aux Agents IA
- Les blocs de construction essentiels que vous utiliserez pour concevoir une solution Agentique

## Objectifs d’apprentissage

À la fin de cette leçon, vous devriez être capable de :

- Expliquer ce qu’est un Agent IA et comment il diffère d’une solution IA classique
- Savoir quand recourir à un Agent IA (et quand ne pas le faire)
- Esquisser une conception basique de solution Agentique pour un problème réel

---

## Définition des Agents IA et Types d’Agents IA

### Qu’est-ce que les Agents IA ?

Voici une manière simple d’y penser :

> **Les Agents IA sont des systèmes qui permettent aux Modèles de Langage Large (LLM) de réellement *faire des choses* — en leur fournissant des outils et des connaissances pour agir sur le monde, pas juste répondre à des consignes.**

Décomposons cela un peu :

- **Système** — Un Agent IA n’est pas juste un élément unique. C’est une collection de parties qui travaillent ensemble. Au cœur, chaque agent a trois composants :
  - **Environnement** — L’espace dans lequel l’agent travaille. Pour un agent de réservation de voyage, ce serait la plateforme de réservation elle-même.
  - **Capteurs** — Comment l’agent lit l’état actuel de son environnement. Notre agent de voyage pourrait vérifier la disponibilité des hôtels ou les prix des vols.
  - **Actionneurs** — Comment l’agent agit. L’agent de voyage pourrait réserver une chambre, envoyer une confirmation, ou annuler une réservation.

![Qu’est-ce que les Agents IA ?](../../../translated_images/fr/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Modèles de Langage Large** — Les agents existaient avant les LLM, mais ce sont les LLM qui rendent les agents modernes si puissants. Ils peuvent comprendre le langage naturel, raisonner sur le contexte, et transformer une demande vague d’utilisateur en plan concret d’action.

- **Exécuter des actions** — Sans un système agent, un LLM génère simplement du texte. Dans un système agent, le LLM peut en fait *exécuter* des étapes — rechercher dans une base de données, appeler une API, envoyer un message.

- **Accès aux Outils** — Les outils que l’agent peut utiliser dépendent (1) de l’environnement dans lequel il fonctionne et (2) de ce que le développeur a choisi de lui fournir. Un agent de voyage pourrait rechercher des vols mais pas modifier des dossiers clients — tout dépend des connexions que vous créez.

- **Mémoire + Connaissance** — Les agents peuvent avoir une mémoire à court terme (la conversation en cours) et une mémoire à long terme (une base de données clients, des interactions passées). L’agent de voyage pourrait « se souvenir » que vous préférez les sièges côté fenêtre.

---

### Les Différents Types d’Agents IA

Tous les agents ne sont pas construits de la même manière. Voici une classification des principaux types, en prenant un agent de réservation de voyage comme exemple :

| **Type d’Agent** | **Ce qu’il fait** | **Exemple d’Agent de voyage** |
|---|---|---|
| **Agents à Réflexe Simple** | Suit des règles codées en dur — pas de mémoire, pas de planification. | Voit un email de plainte → le transmet au service client. C’est tout. |
| **Agents à Réflexe Basés sur Modèle** | Garde un modèle interne du monde et le met à jour au fil des changements. | Suit les prix des vols historiques et signale les trajets qui deviennent soudainement chers. |
| **Agents Basés sur Objectif** | A un objectif en tête et détermine comment l’atteindre étape par étape. | Réserve un voyage complet (vols, voiture, hôtel) à partir de votre position actuelle pour vous amener à votre destination. |
| **Agents Basés sur Utilité** | Ne trouve pas juste *une* solution — trouve la *meilleure* en évaluant les compromis. | Équilibre coût vs commodité pour trouver le voyage qui correspond le mieux à vos préférences. |
| **Agents Apprenants** | S’améliore avec le temps en apprenant des retours. | Ajuste les recommandations futures de réservation en fonction des résultats d’enquêtes post-voyage. |
| **Agents Hiérarchiques** | Un agent de haut niveau divise le travail en sous-tâches et les délègue à des agents de niveau inférieur. | Une demande « annuler voyage » est divisée en : annuler vol, annuler hôtel, annuler location de voiture — chacun géré par un sous-agent. |
| **Systèmes Multi-Agents (MAS)** | Plusieurs agents indépendants travaillant ensemble (ou en compétition). | Coopératif : agents séparés gèrent hôtels, vols, et divertissements. Compétitif : plusieurs agents rivalisent pour remplir les chambres d’hôtel au meilleur prix. |

Les plateformes Microsoft classifient aussi les agents selon qui exécute l’orchestration — la logique qui décide quelle étape vient ensuite. Ces choix de plateforme sont indépendants des types basés sur le comportement ci-dessus : votre assistant de voyage pourrait utiliser l’orchestration de Microsoft ou votre propre code. Comparez les options dans [Types d’agents Microsoft en un coup d’œil à la Leçon 02](../../../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Quand Utiliser les Agents IA

Ce n’est pas parce que vous *pouvez* utiliser un Agent IA que vous *devez* toujours le faire. Voici les situations où les agents excellent vraiment :

![Quand utiliser les Agents IA ?](../../../translated_images/fr/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Problèmes Ouverts** — Quand les étapes pour résoudre un problème ne peuvent pas être préprogrammées. Vous avez besoin que le LLM détermine dynamiquement le chemin.
- **Processus en Plusieurs Étapes** — Tâches requérant l’usage d’outils sur plusieurs tours, pas juste une simple recherche ou génération.
- **Amélioration dans le Temps** — Quand vous voulez que le système devienne plus intelligent en fonction des retours utilisateurs ou des signaux environnementaux.

Nous approfondirons quand (et quand *ne pas*) utiliser les Agents IA dans la leçon **Construire des Agents IA Fiables** plus tard dans le cours.

---

## Notions de Base des Solutions Agentiques

### Développement Agentique

La première étape pour construire un agent est de définir *ce qu’il peut faire* — ses outils, actions, et comportements.

Dans ce cours, nous utilisons le **Microsoft Foundry Agent Service** comme plateforme principale. Il supporte :

- Des modèles de fournisseurs comme OpenAI, Mistral, et Meta (Llama)
- Des données sous licence de fournisseurs comme Tripadvisor
- Des définitions d’outils standardisées OpenAPI 3.0

### Patterns Agentiques

Vous communiquez avec les LLM via des prompts. Avec les agents, vous ne pouvez pas toujours créer chaque prompt manuellement — l’agent doit agir sur plusieurs étapes. C’est là que les **Patterns Agentiques** interviennent. Ce sont des stratégies réutilisables pour orchestrer et promptiser les LLM d’une manière plus évolutive et fiable.

Ce cours est structuré autour des patterns agentiques les plus courants et utiles.

### Frameworks Agentiques

Les Frameworks Agentiques offrent aux développeurs des modèles, outils, et infrastructures prêts à l’emploi pour construire des agents. Ils facilitent :

- La connexion des outils et capacités
- L’observation de ce que l’agent fait (et le débogage en cas de problème)
- La collaboration entre plusieurs agents

Dans ce cours, nous nous concentrons sur le **Microsoft Agent Framework (MAF)** pour construire des agents prêts pour la production.

---

## Exemples de Code

Prêt à voir cela en action ? Voici les exemples de code pour cette leçon :

- 🐍 Python : [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET : [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Des Questions ?

Rejoignez le [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) pour connecter avec d’autres apprenants, participer aux heures de bureau, et obtenir des réponses à vos questions sur les Agents IA de la communauté.


---

## Test de fumée de cet Agent (Optionnel)

Une fois que vous aurez appris à déployer des agents dans la [Leçon 16](../16-deploying-scalable-agents/README.md), vous pourrez ajouter un contrôle rapide post-déploiement pour cet `TravelAgent` de la leçon avec le catalogue prêt à l’emploi [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Voir [`tests/README.md`](../tests/README.md) pour comment l’exécuter.

---

## Leçon Précédente

[Configuration du Cours](../00-course-setup/README.md)

## Leçon Suivante

[Exploration des Frameworks Agentiques](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->