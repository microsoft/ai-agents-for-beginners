[![Conception multi-agents](../../../translated_images/fr/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Cliquez sur l’image ci-dessus pour voir la vidéo de cette leçon)_

# Modèles de conception multi-agents

Dès que vous commencez à travailler sur un projet impliquant plusieurs agents, vous devez envisager le modèle de conception multi-agents. Toutefois, il n’est pas toujours évident de savoir quand passer à plusieurs agents ni quels en sont les avantages.

## Introduction

Le [carnet multi-agents](./code_samples/08-python-agent-framework.ipynb) utilise un déploiement Foundry pour tous les agents. Terminez la [configuration du cours](../00-course-setup/README.md#verify-your-setup); aucune connexion Bing n’est nécessaire pour ce carnet.

Dans cette leçon, nous allons répondre aux questions suivantes :

- Dans quels cas l’utilisation de plusieurs agents est-elle pertinente ?
- Quels sont les avantages d’utiliser plusieurs agents plutôt qu’un seul agent chargé d’effectuer plusieurs tâches ?
- Quels sont les éléments constitutifs de la mise en œuvre du modèle de conception multi-agents ?
- Comment pouvons-nous observer les interactions entre plusieurs agents ?

## Objectifs d’apprentissage

À la fin de cette leçon, vous devriez être en mesure de :

- Repérer les cas où l’utilisation de plusieurs agents est pertinente
- Reconnaître les avantages d’utiliser plusieurs agents plutôt qu’un seul agent.
- Comprendre les éléments constitutifs de la mise en œuvre du modèle de conception multi-agents.

Quelle est la vision d’ensemble ?

*Les systèmes multi-agents sont un modèle de conception qui permet à plusieurs agents de travailler ensemble pour atteindre un objectif commun*.

Ce modèle est largement utilisé dans divers domaines, notamment la robotique, les systèmes autonomes et l’informatique distribuée.

## Cas où l’utilisation de plusieurs agents est pertinente

Dans quels cas l’utilisation de plusieurs agents est-elle appropriée ? Il existe de nombreux cas où le recours à plusieurs agents est bénéfique, notamment les suivants :

- **Charges de travail importantes**: Les charges de travail importantes peuvent être divisées en tâches plus petites et confiées à différents agents, ce qui permet un traitement parallèle et une exécution plus rapide. Le traitement d’un grand volume de données en est un exemple.
- **Tâches complexes**: Comme les charges de travail importantes, les tâches complexes peuvent être décomposées en sous-tâches plus petites et confiées à différents agents, chacun étant spécialisé dans un aspect particulier de la tâche. Les véhicules autonomes en sont un bon exemple : différents agents gèrent la navigation, la détection des obstacles et la communication avec les autres véhicules.
- **Expertises variées**: Les agents peuvent avoir des expertises variées, ce qui leur permet de gérer différents aspects d’une tâche plus efficacement qu’un agent unique. Dans le domaine de la santé, par exemple, des agents peuvent prendre en charge le diagnostic, les plans de traitement et le suivi des patients.

## Avantages de plusieurs agents par rapport à un agent unique

Un système à agent unique peut bien fonctionner pour les tâches simples, mais pour les tâches plus complexes, l’utilisation de plusieurs agents présente plusieurs avantages :

- **Spécialisation**: Chaque agent peut être spécialisé dans une tâche précise. Lorsqu’un agent unique n’est pas spécialisé, il peut tout faire, mais risque de ne pas savoir quoi faire face à une tâche complexe. Il pourrait, par exemple, finir par effectuer une tâche qui ne lui convient pas le mieux.
- **Évolutivité**: Il est plus facile de faire évoluer les systèmes en ajoutant des agents plutôt qu’en surchargeant un seul agent.
- **Tolérance aux pannes**: Si un agent tombe en panne, les autres peuvent continuer à fonctionner, ce qui garantit la fiabilité du système.

Prenons un exemple : réservons un voyage pour un utilisateur. Un système à agent unique devrait gérer tous les aspects du processus de réservation, de la recherche de vols à la réservation d’hôtels et de voitures de location. Pour y parvenir avec un seul agent, celui-ci aurait besoin d’outils pour accomplir toutes ces tâches. Le système pourrait alors devenir complexe et monolithique, donc difficile à maintenir et à faire évoluer. En revanche, un système multi-agents pourrait comporter différents agents spécialisés dans la recherche de vols, la réservation d’hôtels et la location de voitures. Le système serait ainsi plus modulaire, plus facile à maintenir et plus évolutif.

Comparons cela à une agence de voyages familiale et à une agence exploitée sous forme de franchise. Dans l’agence familiale, un seul agent gérerait tous les aspects du processus de réservation, tandis que dans la franchise, différents agents prendraient en charge différents aspects de ce processus.

## Éléments constitutifs de la mise en œuvre du modèle de conception multi-agents

Avant de mettre en œuvre le modèle de conception multi-agents, vous devez comprendre les éléments qui le constituent.

Pour rendre cela plus concret, reprenons l’exemple de la réservation d’un voyage pour un utilisateur. Dans ce cas, les éléments constitutifs seraient les suivants :

- **Communication entre agents**: Les agents chargés de trouver des vols, de réserver des hôtels et de louer des voitures doivent communiquer et partager des informations sur les préférences et les contraintes de l’utilisateur. Vous devez choisir les protocoles et les méthodes à utiliser pour cette communication. Concrètement, l’agent chargé de trouver des vols doit communiquer avec celui qui réserve les hôtels afin de s’assurer que l’hôtel est réservé aux mêmes dates que le vol. Les agents doivent donc partager les dates de voyage de l’utilisateur ; vous devez alors décider *quels agents partagent des informations et comment ils les partagent*.
- **Mécanismes de coordination**: Les agents doivent coordonner leurs actions pour tenir compte des préférences et des contraintes de l’utilisateur. Par exemple, l’utilisateur peut préférer un hôtel proche de l’aéroport, tandis qu’une contrainte peut être que les voitures de location ne sont disponibles qu’à l’aéroport. L’agent chargé de réserver les hôtels doit donc se coordonner avec celui qui réserve les voitures de location afin de tenir compte des préférences et des contraintes de l’utilisateur. Vous devez donc décider *comment les agents coordonnent leurs actions*.
- **Architecture des agents**: Les agents doivent disposer d’une structure interne leur permettant de prendre des décisions et d’apprendre de leurs interactions avec l’utilisateur. Cela signifie que l’agent chargé de trouver des vols doit disposer d’une structure interne lui permettant de décider quels vols recommander à l’utilisateur. Vous devez donc décider *comment les agents prennent des décisions et apprennent de leurs interactions avec l’utilisateur*. Par exemple, l’agent chargé de trouver des vols pourrait utiliser un modèle d’apprentissage automatique pour recommander à l’utilisateur des vols en fonction de ses préférences passées.
- **Visibilité sur les interactions entre agents**: Vous devez pouvoir observer les interactions entre les différents agents. Pour cela, vous avez besoin d’outils et de techniques permettant de suivre leurs activités et leurs interactions. Il peut s’agir d’outils de journalisation et de surveillance, d’outils de visualisation et de mesures de performance.
- **Modèles multi-agents**: Il existe différents modèles de mise en œuvre des systèmes multi-agents, tels que les architectures centralisées, décentralisées et hybrides. Vous devez choisir le modèle qui correspond le mieux à votre cas d’utilisation.
- **Intervention humaine**: Dans la plupart des cas, une personne intervient dans le processus et vous devez indiquer aux agents quand demander une intervention humaine. Par exemple, un utilisateur peut demander un hôtel ou un vol en particulier que les agents n’ont pas recommandé, ou demander une confirmation avant la réservation d’un vol ou d’un hôtel.

## Visibilité sur les interactions entre agents

Il est important de pouvoir observer les interactions entre les différents agents. Cette visibilité est essentielle pour déboguer et optimiser le système, ainsi que pour garantir son efficacité globale. Pour cela, vous avez besoin d’outils et de techniques permettant de suivre les activités et les interactions des agents. Il peut s’agir d’outils de journalisation et de surveillance, d’outils de visualisation et de mesures de performance.

Par exemple, pour la réservation d’un voyage, vous pourriez disposer d’un tableau de bord indiquant l’état de chaque agent, les préférences et les contraintes de l’utilisateur, ainsi que les interactions entre les agents. Ce tableau de bord pourrait afficher les dates de voyage de l’utilisateur, les vols recommandés par l’agent chargé des vols, les hôtels recommandés par l’agent chargé des hôtels et les voitures de location recommandées par l’agent chargé des locations de voitures. Vous pourriez ainsi voir clairement comment les agents interagissent et si les préférences et les contraintes de l’utilisateur sont prises en compte.

Examinons chacun de ces aspects plus en détail.

- **Outils de journalisation et de surveillance**: Vous devez journaliser chaque action effectuée par un agent. Une entrée de journal peut contenir des informations sur l’agent qui a effectué l’action, la nature de l’action, le moment où elle a été effectuée et son résultat. Ces informations peuvent ensuite servir au débogage, à l’optimisation et à d’autres fins.

- **Outils de visualisation**: Les outils de visualisation peuvent vous aider à comprendre plus intuitivement les interactions entre les agents. Vous pourriez, par exemple, disposer d’un graphe montrant le flux d’informations entre eux. Cela pourrait vous aider à repérer les goulots d’étranglement, les inefficacités et d’autres problèmes du système.

- **Mesures de performance**: Les mesures de performance peuvent vous aider à évaluer l’efficacité du système multi-agents. Vous pourriez, par exemple, suivre le temps nécessaire à l’exécution d’une tâche, le nombre de tâches effectuées par unité de temps et la précision des recommandations formulées par les agents. Ces informations peuvent vous aider à repérer les points à améliorer et à optimiser le système.

## Modèles multi-agents

Examinons quelques modèles concrets que nous pouvons utiliser pour créer des applications multi-agents. Voici quelques modèles intéressants à envisager :

### Discussion de groupe

Ce modèle est utile lorsque vous souhaitez créer une application de discussion de groupe dans laquelle plusieurs agents peuvent communiquer entre eux. Les cas d’utilisation courants comprennent la collaboration en équipe, le service client et les réseaux sociaux.

Dans ce modèle, chaque agent représente un participant à la discussion de groupe et les messages sont échangés entre les agents à l’aide d’un protocole de messagerie. Les agents peuvent envoyer des messages au groupe, recevoir les messages du groupe et répondre aux messages des autres agents.

Ce modèle peut être mis en œuvre à l’aide d’une architecture centralisée, où tous les messages transitent par un serveur central, ou d’une architecture décentralisée, où les messages sont échangés directement.

![Discussion de groupe](../../../translated_images/fr/multi-agent-group-chat.ec10f4cde556babd.webp)

### Transfert

Ce modèle est utile lorsque vous souhaitez créer une application dans laquelle plusieurs agents peuvent se transférer des tâches.

Les cas d’utilisation courants comprennent le service client, la gestion des tâches et l’automatisation des flux de travail.

Dans ce modèle, chaque agent représente une tâche ou une étape d’un flux de travail, et les agents peuvent transférer des tâches à d’autres agents en fonction de règles prédéfinies.

![Transfert](../../../translated_images/fr/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Filtrage collaboratif

Ce modèle est utile lorsque vous souhaitez créer une application dans laquelle plusieurs agents collaborent pour formuler des recommandations aux utilisateurs.

La collaboration entre plusieurs agents est utile, car chacun peut posséder une expertise différente et contribuer de différentes manières au processus de recommandation.

Prenons l’exemple d’un utilisateur qui souhaite savoir quelle est la meilleure action à acheter en bourse.

- **Expert du secteur**:. Un agent pourrait être expert dans un secteur particulier.
- **Analyse technique**: Un autre agent pourrait être spécialisé dans l’analyse technique.
- **Analyse fondamentale**: et un autre pourrait être spécialisé dans l’analyse fondamentale. En collaborant, ces agents peuvent fournir à l’utilisateur une recommandation plus complète.

![Recommandation](../../../translated_images/fr/multi-agent-filtering.d959cb129dc9f608.webp)

## Scénario : processus de remboursement

Imaginons qu’un client cherche à obtenir le remboursement d’un produit. Plusieurs agents pourraient intervenir dans ce processus, mais répartissons-les en agents spécialisés dans ce processus et en agents généraux pouvant être utilisés dans d’autres processus.

**Agents spécialisés dans le processus de remboursement**:

Voici quelques agents qui pourraient intervenir dans le processus de remboursement :

- **Agent du client**: Cet agent représente le client et est chargé de lancer le processus de remboursement.
- **Agent du vendeur**: Cet agent représente le vendeur et est chargé de traiter le remboursement.
- **Agent de paiement**: Cet agent représente le processus de paiement et est chargé de rembourser le paiement du client.
- **Agent de résolution**: Cet agent représente le processus de résolution et est chargé de résoudre les problèmes survenant pendant le processus de remboursement.
- **Agent de conformité**: Cet agent représente le processus de conformité et est chargé de veiller à ce que le processus de remboursement respecte les réglementations et les politiques.

**Agents généraux**:

Ces agents peuvent être utilisés par d’autres services de votre entreprise.

- **Agent d’expédition**: Cet agent représente le processus d’expédition et est chargé de renvoyer le produit au vendeur. Il peut être utilisé aussi bien pour le processus de remboursement que pour l’expédition générale d’un produit acheté, par exemple.
- **Agent de retour d’expérience**: Cet agent représente le processus de collecte des commentaires et est chargé de recueillir les avis du client. Les commentaires peuvent être recueillis à tout moment, et pas seulement pendant le processus de remboursement.
- **Agent d’escalade**: Cet agent représente le processus d’escalade et est chargé de transmettre les problèmes à un niveau d’assistance supérieur. Vous pouvez utiliser ce type d’agent dans tout processus où un problème doit être transmis à un niveau supérieur.
- **Agent de notification**: Cet agent représente le processus de notification et est chargé d’envoyer des notifications au client aux différentes étapes du processus de remboursement.
- **Agent d’analyse**: Cet agent représente le processus d’analyse et est chargé d’analyser les données relatives au processus de remboursement.
- **Agent d’audit**: Cet agent représente le processus d’audit et est chargé d’auditer le processus de remboursement pour s’assurer qu’il est correctement exécuté.
- **Agent de reporting**: Cet agent représente le processus de reporting et est chargé de produire des rapports sur le processus de remboursement.
- **Agent de gestion des connaissances**: Cet agent représente le processus de gestion des connaissances et est chargé de tenir à jour une base de connaissances sur le processus de remboursement. Il peut connaître aussi bien les remboursements que d’autres activités de votre entreprise.
- **Agent de sécurité**: Cet agent représente le processus de sécurité et est chargé de garantir la sécurité du processus de remboursement.
- **Agent qualité**: Cet agent représente le processus qualité et est chargé de garantir la qualité du processus de remboursement.

La liste précédente comprend un bon nombre d’agents, à la fois des agents spécialisés dans le processus de remboursement et des agents généraux qui peuvent être utilisés dans d’autres services de votre entreprise. J’espère que cela vous donne une idée de la manière de choisir les agents à utiliser dans votre système multi-agents.

## Exercice

Concevez un système multi-agents pour un processus de support client. Identifiez les agents impliqués dans le processus, leurs rôles et responsabilités, ainsi que leurs interactions. Tenez compte à la fois des agents propres au processus de support client et des agents généraux pouvant être utilisés dans d’autres domaines de votre entreprise.

> Réfléchissez avant de lire la solution suivante : vous pourriez avoir besoin de plus d’agents que vous ne le pensez.

> CONSEIL : réfléchissez aux différentes étapes du processus de support client et prenez également en compte les agents nécessaires à tout système.

## Solution

[Solution](./solution/solution.md)

## Vérifications des connaissances

### Question 1

Quel scénario se prête le mieux à un système multi-agents ?

- [ ] A1 : Un robot de support répond aux questions courantes à l’aide d’une base de connaissances et d’un petit ensemble d’outils.
- [ ] A2 : Un processus de remboursement nécessite des rôles distincts pour la détection des fraudes, les paiements et la conformité, chacun disposant de ses propres outils, et leurs résultats doivent être coordonnés.
- [ ] A3 : La même demande simple de classification arrive des milliers de fois par heure.

### Question 2

Dans quel cas un agent unique est-il généralement préférable ?

- [ ] A1 : La tâche peut être accomplie avec un seul ensemble d’instructions et d’outils, sans transfert vers des spécialistes.
- [ ] A2 : L’agent a accès à plusieurs outils.
- [ ] A3 : Le processus nécessite des rôles distincts avec des autorisations différentes et des pistes d’audit indépendantes.

[Solution du quiz](./solution/solution-quiz.md)

## Résumé

Dans cette leçon, nous avons examiné le modèle de conception multi-agents, notamment les scénarios dans lesquels les systèmes multi-agents sont pertinents, les avantages qu’ils offrent par rapport à un agent unique, les éléments constitutifs de la mise en œuvre de ce modèle de conception et la manière de suivre les interactions entre les différents agents.

### Vous avez d’autres questions sur le modèle de conception multi-agents ?

Rejoignez le [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) pour rencontrer d’autres apprenants, participer aux heures de permanence et obtenir des réponses à vos questions sur les agents d’IA.

## Ressources supplémentaires

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Documentation de Microsoft Agent Framework</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Modèles de conception agentique</a>


## Leçon précédente

[Conception de la planification](../07-planning-design/README.md)

## Leçon suivante

[Métacognition dans les agents d’IA](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->