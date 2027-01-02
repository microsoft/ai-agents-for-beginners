# Utiliser des protocoles agentiques (MCP, A2A et NLWeb)

[![Protocoles agentiques](../../../translated_images/fr/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Cliquez sur l’image ci-dessus pour visionner la vidéo de cette leçon)_

À mesure que l’utilisation des agents d’IA se développe, le besoin de protocoles garantissant la standardisation, la sécurité et le soutien à l’innovation ouverte augmente également. Dans cette leçon, nous aborderons trois protocoles conçus pour répondre à ce besoin : le protocole de contexte de modèle (MCP), d’agent à agent (A2A) et le Web en langage naturel (NLWeb).

## Introduction

Dans cette leçon, nous aborderons :

• Comment **MCP** permet aux agents d’IA d’accéder à des outils et à des données externes pour accomplir les tâches des utilisateurs.

• Comment **A2A** permet la communication et la collaboration entre différents agents d’IA.

• Comment **NLWeb** apporte des interfaces en langage naturel à n’importe quel site Web, permettant aux agents d’IA d’en découvrir le contenu et d’interagir avec celui-ci.

## Objectifs d’apprentissage

• **Identifier** l’objectif fondamental et les avantages de MCP, A2A et NLWeb dans le contexte des agents d’IA.

• **Expliquer** comment chaque protocole facilite la communication et les interactions entre les LLM, les outils et les autres agents.

• **Reconnaître** les rôles distincts que joue chaque protocole dans la création de systèmes agentiques complexes.

## Protocole de contexte de modèle

Le **protocole de contexte de modèle (MCP)** est une norme ouverte qui fournit un moyen standardisé aux applications de transmettre du contexte et des outils aux LLM. Il constitue ainsi un « adaptateur universel » pour différentes sources de données et différents outils auxquels les agents d’IA peuvent se connecter de manière cohérente.

Examinons les composants de MCP, ses avantages par rapport à l’utilisation directe d’API et un exemple de la façon dont les agents d’IA pourraient utiliser un serveur MCP.

### Composants essentiels de MCP

MCP repose sur une **architecture client-serveur** et ses principaux composants sont les suivants :

• **Hôtes** Il s’agit d’applications LLM (par exemple, un éditeur de code comme VSCode) qui établissent les connexions à un serveur MCP.

• **Clients** Il s’agit de composants de l’application hôte qui maintiennent des connexions individuelles avec les serveurs.

• **Serveurs** Il s’agit de programmes légers qui exposent des fonctionnalités spécifiques.

Le protocole comprend trois primitives essentielles, qui correspondent aux fonctionnalités d’un serveur MCP :

• **Outils**: Il s’agit d’actions ou de fonctions distinctes qu’un agent d’IA peut appeler pour effectuer une opération. Par exemple, un service météo peut proposer un outil « obtenir la météo », ou un serveur de commerce électronique, un outil « acheter un produit ». Les serveurs MCP annoncent le nom, la description et le schéma d’entrée/et de sortie de chaque outil dans la liste de leurs fonctionnalités.

• **Ressources**: Il s’agit de données ou de documents en lecture seule qu’un serveur MCP peut fournir et que les clients peuvent récupérer à la demande. Il peut s’agir, par exemple, du contenu de fichiers, d’enregistrements de bases de données ou de fichiers journaux. Les ressources peuvent être du texte (comme du code ou du JSON) ou des données binaires (comme des images ou des PDF).

• **Invites**: Il s’agit de modèles prédéfinis qui proposent des invites et permettent de créer des flux de travail plus complexes.

### Avantages de MCP

MCP offre des avantages importants aux agents d’IA :

• **Découverte dynamique des outils**: Les agents peuvent recevoir dynamiquement d’un serveur la liste des outils disponibles, accompagnée de leur description. Contrairement aux API traditionnelles, qui nécessitent souvent un codage statique pour les intégrations et dont les modifications imposent donc des mises à jour du code, MCP propose une approche « intégrer une seule fois » qui améliore l’adaptabilité.

• **Interopérabilité entre les LLM**: MCP fonctionne avec différents LLM, ce qui permet de changer de modèle de base pour en évaluer les performances.

• **Sécurité standardisée**: MCP inclut une méthode d’authentification standard, ce qui facilite la mise à l’échelle lors de l’ajout d’accès à d’autres serveurs MCP. Cette méthode est plus simple que la gestion de différentes clés et méthodes d’authentification pour plusieurs API traditionnelles.

### Exemple de MCP

![Diagramme MCP](../../../translated_images/fr/mcp-diagram.e4ca1cbd551444a1.webp)

Imaginez qu’un utilisateur souhaite réserver un vol à l’aide d’un assistant d’IA reposant sur MCP.

1. **Connexion**: L’assistant d’IA (le client MCP) se connecte à un serveur MCP fourni par une compagnie aérienne.

2. **Découverte des outils**: Le client demande au serveur MCP de la compagnie aérienne : « Quels outils sont disponibles ? » Le serveur répond en indiquant des outils comme « rechercher des vols » et « réserver des vols ».

3. **Appel d’un outil**: Vous demandez ensuite à l’assistant d’IA : « Veuillez rechercher un vol de Portland à Honolulu. » À l’aide de son LLM, l’assistant d’IA détermine qu’il doit appeler l’outil « rechercher des vols » et transmet les paramètres pertinents (origine, destination) au serveur MCP.

4. **Exécution et réponse**: Le serveur MCP, qui joue le rôle de passerelle, effectue l’appel réel à l’API de réservation interne de la compagnie aérienne. Il reçoit ensuite les informations sur le vol (par exemple, des données JSON) et les renvoie à l’assistant d’IA.

5. **Interaction ultérieure**: L’assistant d’IA présente les options de vol. Une fois que vous en avez sélectionné un, l’assistant peut appeler l’outil « réserver un vol » sur le même serveur MCP pour finaliser la réservation.

## Protocole d’agent à agent (A2A)

Alors que MCP se concentre sur la connexion des LLM aux outils, le protocole **d’agent à agent (A2A) va** plus loin en permettant la communication et la collaboration entre différents agents d’IA. A2A relie des agents d’IA issus de différentes organisations, de différents environnements et de différentes piles technologiques afin d’accomplir une tâche commune.

Nous examinerons les composants et les avantages d’A2A, ainsi qu’un exemple de son application dans notre application de voyage.

Le [notebook travel-agent](./code_samples/11-a2a-agent-framework.ipynb) transmet des messages entre agents au sein d’un même processus Python. Il utilise la [configuration standard du cours](../00-course-setup/README.md), et non un client ou un serveur A2A.

Pour vous connecter à un agent A2A distant, installez plutôt les [dépendances A2A facultatives](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) dans le même environnement. Depuis la racine du dépôt, exécutez `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`. Cela installe l’adaptateur de préversion de Microsoft `agent-framework-a2a` et la bibliothèque de protocole compatible. Consultez `a2a-sdk` la page [Se connecter à un agent A2A](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) pour voir un exemple de client.

### Composants essentiels d’A2A

A2A vise à permettre la communication entre agents et leur collaboration afin de réaliser une sous-tâche confiée par l’utilisateur. Chaque composant du protocole y contribue :

#### Fiche de l’agent

Comme un serveur MCP qui partage une liste d’outils, une fiche d’agent contient :
- Le nom de l’agent.
- Une **description des tâches générales** qu’il accomplit.
- Une **liste de compétences spécifiques** accompagnées de descriptions pour aider les autres agents (ou même les utilisateurs humains) à comprendre quand et pourquoi ils pourraient vouloir faire appel à cet agent.
- L’URL du **point de terminaison actuel** de l’agent
- La **version** et les **fonctionnalités** de l’agent, comme les réponses en continu et les notifications push.

#### Exécuteur d’agent

L’exécuteur d’agent est chargé de **transmettre le contexte de la conversation de l’utilisateur à l’agent distant**, , dont il a besoin pour comprendre la tâche à accomplir. Dans un serveur A2A, un agent utilise son propre grand modèle de langage (LLM) pour analyser les demandes entrantes et exécuter les tâches à l’aide de ses propres outils internes.

#### Artefact

Une fois que l’agent distant a terminé la tâche demandée, son résultat prend la forme d’un artefact. Un artefact **contient le résultat du travail de l’agent**, une **description de ce qui a été réalisé**, et le **contexte textuel** transmis par le protocole. Une fois l’artefact envoyé, la connexion avec l’agent distant est fermée jusqu’à ce qu’il soit à nouveau nécessaire.

#### File d’événements

Ce composant sert à **gérer les mises à jour et à transmettre les messages**. Il est particulièrement important en production, dans les systèmes agentiques, pour éviter que la connexion entre les agents ne soit fermée avant la fin d’une tâche, surtout lorsque celle-ci peut prendre beaucoup de temps.

### Avantages d’A2A

• **Collaboration renforcée**: Ce protocole permet aux agents de différents fournisseurs et plateformes d’interagir, de partager du contexte et de travailler ensemble, facilitant ainsi l’automatisation fluide de systèmes traditionnellement déconnectés.

• **Flexibilité dans le choix du modèle**: Chaque agent A2A peut choisir le LLM utilisé pour traiter ses demandes, ce qui permet d’optimiser ou d’ajuster finement les modèles pour chaque agent, contrairement à certains scénarios MCP où un seul LLM est connecté.

• **Authentification intégrée**: L’authentification est directement intégrée au protocole A2A, qui fournit ainsi un cadre de sécurité robuste pour les interactions entre agents.

### Exemple d’A2A

![Diagramme A2A](../../../translated_images/fr/A2A-Diagram.8666928d648acc26.webp)

Reprenons notre scénario de réservation de voyage, mais utilisons cette fois A2A.

1. **Demande de l’utilisateur à plusieurs agents**: Un utilisateur interagit avec un client A2A « Agent de voyage »,/peut-être en disant : « Veuillez réserver un voyage complet à Honolulu pour la semaine prochaine, avec les vols, un hôtel et une voiture de location. »

2. **Orchestration par l’agent de voyage**: L’agent de voyage reçoit cette demande complexe. Il utilise son LLM pour analyser la tâche et déterminer qu’il doit interagir avec d’autres agents spécialisés.

3. **Communication entre agents**: L’agent de voyage utilise ensuite le protocole A2A pour se connecter aux agents en aval, tels qu’un « Agent aérien », un « Agent hôtelier » et un « Agent de location de voitures », créés par différentes entreprises.

4. **Exécution des tâches déléguées**: L’agent de voyage transmet des tâches spécifiques à ces agents spécialisés, (par exemple : « Trouver des vols pour Honolulu », « Réserver un hôtel », « Louer une voiture »). Chacun de ces agents spécialisés, qui exécutent leurs propres LLM et utilisent leurs propres outils (qui peuvent eux-mêmes être des serveurs MCP), effectue sa partie de la réservation.

5. **Réponse consolidée**: Une fois que tous les agents en aval ont terminé leurs tâches, l’agent de voyage rassemble les résultats (détails des vols, confirmation de l’hôtel, réservation de la voiture) et envoie à l’utilisateur une réponse complète, sous forme de conversation.

## Web en langage naturel (NLWeb)

Depuis longtemps, les sites Web sont le principal moyen pour les utilisateurs d’accéder aux informations et aux données sur Internet.

Examinons les différents composants de NLWeb, ses avantages et un exemple de son fonctionnement dans notre application de voyage.

### Composants de NLWeb

- **Application NLWeb (Code du service principal)**: Le système qui traite les questions en langage naturel. Il relie les différentes parties de la plateforme pour générer des réponses. On peut le considérer comme le **moteur qui alimente les fonctionnalités en langage naturel** d’un site Web.

- **Protocole NLWeb**: Il s’agit d’un **ensemble de règles de base pour les interactions en langage naturel** avec un site Web. Il renvoie des réponses au format JSON, (souvent avec Schema.org). Son objectif est de poser des bases simples pour le « Web de l’IA », tout comme HTML a permis le partage de documents en ligne.

- **Serveur MCP (Point de terminaison du protocole de contexte de modèle)**: Chaque configuration NLWeb fonctionne également comme un **serveur MCP**. Cela signifie qu’elle peut **partager des outils (comme une méthode « ask ») et des données** avec d’autres systèmes d’IA. En pratique, le contenu et les fonctionnalités du site deviennent utilisables par les agents d’IA, ce qui permet au site de rejoindre le vaste « écosystème agentique ».

- **Modèles d’intégration**: Ces modèles servent à **convertir le contenu d’un site Web en représentations numériques appelées vecteurs** (intégrations). Ces vecteurs capturent le sens d’une manière que les ordinateurs peuvent comparer et rechercher. Ils sont stockés dans une base de données spéciale, et les utilisateurs peuvent choisir le modèle d’intégration qu’ils souhaitent utiliser.

- **Base de données vectorielle (Mécanisme de récupération)**: Cette base de données **stocke les intégrations du contenu du site Web**. Lorsqu’une personne pose une question, NLWeb consulte la base de données vectorielle pour trouver rapidement les informations les plus pertinentes. Il fournit rapidement une liste de réponses possibles, classées par similarité. NLWeb fonctionne avec différents systèmes de stockage vectoriel, comme Qdrant, Snowflake, Milvus, Azure AI Search et Elasticsearch.

### NLWeb en pratique

![NLWeb](../../../translated_images/fr/nlweb-diagram.c1e2390b310e5fe4.webp)

Reprenons notre site Web de réservation de voyages, mais cette fois, il est optimisé par NLWeb.

1. **Ingestion des données**: Les catalogues de produits existants du site Web de voyage, (par exemple, les listes de vols, les descriptions d’hôtels et les forfaits touristiques,) sont formatés avec Schema.org ou chargés via des flux RSS. Les outils de NLWeb ingèrent ces données structurées, créent des intégrations et les stockent dans une base de données vectorielle locale ou distante.

2. **Requête en langage naturel (Humain)**: Un utilisateur se rend sur le site Web et, au lieu de parcourir les menus, saisit dans une interface de clavardage : « Trouve-moi un hôtel familial à Honolulu avec une piscine pour la semaine prochaine. »

3. **Traitement par NLWeb**: L’application NLWeb reçoit cette requête. Elle l’envoie à un LLM pour en comprendre le sens et recherche simultanément dans sa base de données vectorielle les offres d’hôtels pertinentes.

4. **Résultats précis**: Le LLM aide à interpréter les résultats de recherche de la base de données, à repérer les meilleures correspondances selon les critères « familial », « piscine » et « Honolulu », puis à formuler une réponse en langage naturel. Il est essentiel que la réponse mentionne de véritables hôtels du catalogue du site Web, afin d’éviter toute information inventée.

5. **Interaction avec un agent d’IA**: Comme NLWeb sert de serveur MCP, un agent de voyage externe doté d’IA peut également se connecter à cette instance NLWeb du site Web. L’agent d’IA peut alors utiliser la `ask` méthode MCP pour interroger directement le site Web : `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. L’instance NLWeb traite la demande en s’appuyant sur sa base de données d’informations sur les restaurants, (si celle-ci a été chargée)et renvoie une réponse JSON structurée.

### Vous avez d’autres questions sur MCP,/A2A/ou NLWeb ?

Rejoignez le [serveur Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) pour rencontrer d’autres apprenants, participer aux permanences et obtenir des réponses à vos questions sur les agents d’IA.

## Ressources

- [MCP pour les débutants](https://aka.ms/mcp-for-beginners)  
- [Outils MCP d’Agent Framework](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Migrer vers MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [Dépôt NLWeb](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## Leçon précédente

[Agents IA en production](../10-ai-agents-production/README.md)

## Leçon suivante

[Ingénierie du contexte pour les agents IA](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->