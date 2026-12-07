[![Introduction aux agents IA](../../../translated_images/fr/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Cliquez sur l’image ci-dessus pour regarder la vidéo de cette leçon)_

# Introduction aux agents IA et à leurs cas d’usage

Bienvenue dans le cours **Les agents IA pour débutants** ! Ce cours vous apporte les connaissances fondamentales — et du code fonctionnel — pour commencer à créer des agents IA à partir de zéro.

Venez nous dire bonjour dans la <a href="https://discord.gg/kzRShWzttr" target="_blank">communauté Azure AI sur Discord</a> — elle regorge d’apprenants et de créateurs d’IA qui se feront un plaisir de répondre à vos questions.

Avant de commencer à créer, assurons-nous de bien comprendre ce qu’*est* un agent IA et dans quels cas il est judicieux d’en utiliser un.

---

## Introduction

Cette leçon aborde :

- Ce que sont les agents IA et les différents types qui existent
- Les types de tâches pour lesquelles les agents IA sont les plus adaptés
- Les éléments fondamentaux que vous utiliserez pour concevoir une solution agentique

## Objectifs d’apprentissage

À la fin de cette leçon, vous devriez être capable de :

- Expliquer ce qu’est un agent IA et en quoi il diffère d’une solution IA classique
- Savoir quand faire appel à un agent IA (et quand ne pas le faire)
- Esquisser la conception d’une solution agentique de base pour un problème concret

---

## Définition des agents IA et types d’agents IA

### Que sont les agents IA ?

Voici une façon simple de les concevoir :

> **Les agents IA sont des systèmes qui permettent aux grands modèles de langage (LLM) de *faire réellement des choses* — en leur fournissant des outils et des connaissances pour agir sur le monde, et pas seulement répondre à des invites.**

Détaillons un peu :

- **Système** — Un agent IA n’est pas une chose unique. C’est un ensemble d’éléments qui fonctionnent ensemble. À la base, chaque agent comprend trois éléments :
  - **Environnement** — L’espace dans lequel l’agent travaille. Pour un agent de réservation de voyage, il s’agirait de la plateforme de réservation elle-même.
  - **Capteurs** — La façon dont l’agent lit l’état actuel de son environnement. Notre agent de voyage pourrait vérifier la disponibilité des hôtels ou le prix des billets d’avion.
  - **Actionneurs** — La façon dont l’agent agit. L’agent de voyage pourrait réserver une chambre, envoyer une confirmation ou annuler une réservation.

![Que sont les agents IA ?](../../../translated_images/fr/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Grands modèles de langage** — Les agents existaient avant les LLM, mais ce sont les LLM qui rendent les agents modernes si puissants. Ils peuvent comprendre le langage naturel, raisonner sur le contexte et transformer une demande vague d’un utilisateur en un plan d’action concret.

- **Exécuter des actions** — Sans système d’agent, un LLM ne fait que générer du texte. Dans un système d’agent, le LLM peut réellement *exécuter* des étapes — rechercher dans une base de données, appeler une API, envoyer un message.

- **Accès aux outils** — Les outils que l’agent peut utiliser dépendent (1) de l’environnement dans lequel il s’exécute et (2) de ce que le développeur a choisi de lui fournir. Un agent de voyage pourrait être capable de rechercher des vols, mais pas de modifier les dossiers clients — tout dépend de ce que vous configurez.

- **Mémoire + connaissances** — Les agents peuvent disposer d’une mémoire à court terme (la conversation en cours) et d’une mémoire à long terme (une base de données clients, les interactions passées). L’agent de voyage pourrait se « souvenir » que vous préférez les sièges côté fenêtre.

---

### Les différents types d’agents IA

Tous les agents ne sont pas construits de la même façon. Voici les principaux types, illustrés par l’exemple d’un agent de réservation de voyage :

| **Type d’agent** | **Fonctionnement** | **Exemple d’agent de voyage** |
|---|---|---|
| **Agents réflexes simples** | Suivent des règles codées en dur — sans mémoire ni planification. | Reçoit un courriel de réclamation → le transfère au service client. C’est tout. |
| **Agents réflexes basés sur un modèle** | Conservent un modèle interne du monde et le mettent à jour au gré des changements. | Suivent l’historique des prix des vols et signalent les itinéraires dont le prix augmente soudainement. |
| **Agents basés sur des objectifs** | Ont un objectif en tête et déterminent comment l’atteindre étape par étape. | Réservent un voyage complet (vols, voiture, hôtel) depuis votre emplacement actuel jusqu’à votre destination. |
| **Agents basés sur l’utilité** | Ne trouvent pas simplement *une* solution — ils trouvent la *meilleure* en évaluant les compromis. | Équilibrent le coût et la commodité pour trouver le voyage qui correspond le mieux à vos préférences. |
| **Agents apprenants** | S’améliorent au fil du temps en tirant parti des commentaires. | Ajustent les recommandations de réservation futures en fonction des résultats des enquêtes après le voyage. |
| **Agents hiérarchiques** | Un agent de haut niveau décompose le travail en sous-tâches et les délègue à des agents de niveau inférieur. | Une demande d’« annulation de voyage » est divisée en : annuler le vol, annuler l’hôtel, annuler la location de voiture — chaque tâche étant prise en charge par un sous-agent. |
| **Systèmes multi-agents (MAS)** | Plusieurs agents indépendants travaillent ensemble (ou sont en compétition). | Coopération : des agents distincts s’occupent des hôtels, des vols et des divertissements. Compétition : plusieurs agents rivalisent pour remplir des chambres d’hôtel au meilleur prix. |

Les plateformes Microsoft classent également les agents selon qui exécute l’orchestration — la logique qui détermine quelle étape suit. Ces choix de plateforme sont distincts des types comportementaux ci-dessus : votre assistant de voyage pourrait utiliser l’orchestration de Microsoft ou votre propre code. Comparez les options dans [Les types d’agents Microsoft en un coup d’œil dans la leçon 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Quand utiliser des agents IA

Ce n’est pas parce que vous *pouvez* utiliser un agent IA que vous *devez* toujours le faire. Voici les situations où les agents sont particulièrement efficaces :

![Quand utiliser des agents IA ?](../../../translated_images/fr/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Problèmes ouverts** — Lorsque les étapes pour résoudre un problème ne peuvent pas être préprogrammées. Vous avez besoin que le LLM détermine le chemin à suivre de manière dynamique.
- **Processus en plusieurs étapes** — Tâches qui nécessitent d’utiliser des outils sur plusieurs tours, et pas seulement une recherche ou une génération unique.
- **Amélioration au fil du temps** — Lorsque vous souhaitez que le système devienne plus intelligent en fonction des commentaires des utilisateurs ou des signaux de l’environnement.

Nous approfondirons les situations où utiliser (et où *ne pas* utiliser) des agents IA dans la leçon **Créer des agents IA fiables**, plus loin dans le cours.

---

## Principes de base des solutions agentiques

### Développement d’agents

La première chose à faire lors de la création d’un agent est de définir *ce qu’il peut faire* — ses outils, ses actions et ses comportements.

Dans ce cours, nous utilisons **Microsoft Foundry Agent Service** comme plateforme principale. Il prend en charge :

- Les modèles de fournisseurs comme OpenAI, Mistral et Meta (Llama)
- Les données sous licence de fournisseurs comme Tripadvisor
- Les définitions d’outils OpenAPI 3.0 normalisées

### Modèles agentiques

Vous communiquez avec les LLM au moyen d’invites. Avec les agents, vous ne pouvez pas toujours rédiger manuellement chaque invite — l’agent doit agir en plusieurs étapes. C’est là qu’interviennent les **modèles agentiques**. Ce sont des stratégies réutilisables pour inviter et orchestrer les LLM de manière plus évolutive et fiable.

Ce cours est structuré autour des modèles agentiques les plus courants et les plus utiles.

### Cadres agentiques

Les cadres agentiques fournissent aux développeurs des modèles, des outils et une infrastructure prêts à l’emploi pour créer des agents. Ils facilitent les tâches suivantes :

- Connecter des outils et des fonctionnalités
- Observer ce que fait l’agent (et déboguer en cas de problème)
- Collaborer entre plusieurs agents

Dans ce cours, nous nous concentrons sur le **Microsoft Agent Framework (MAF)** pour créer des agents prêts pour la production.

---

## Exemples de code

Avant d’exécuter le notebook Python, effectuez les [étapes de configuration du cours et de vérification de connexion](../00-course-setup/README.md#verify-your-setup). Un compte Microsoft personnel ayant accès au projet Foundry suffit.

- 🐍 Python : [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET : [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Des questions ?

Rejoignez le [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) pour échanger avec d’autres apprenants, participer aux heures de permanence et obtenir des réponses à vos questions sur les agents IA auprès de la communauté.


---

## Tester rapidement cet agent (facultatif)

Une fois que vous aurez appris à déployer des agents dans la [leçon 16](../16-deploying-scalable-agents/README.md), vous pourrez ajouter une vérification rapide de l’état après déploiement pour le `TravelAgent` de cette leçon grâce au catalogue prêt à l’emploi [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Consultez [`tests/README.md`](../tests/README.md) pour savoir comment l’exécuter.

---

## Leçon précédente

[Configuration du cours](../00-course-setup/README.md)

## Leçon suivante

[Découvrir les cadres agentiques](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->