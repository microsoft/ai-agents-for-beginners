[![Comment concevoir de bons agents d’IA](../../../translated_images/fr/lesson-3-thumbnail.1092dd7a8f1074a5.webp)](https://youtu.be/m9lM8qqoOEA?si=4KimounNKvArQQ0K)

> _(Cliquez sur l’image ci-dessus pour voir la vidéo de cette leçon)_
# Principes de conception agentique de l’IA

## Introduction

Il existe de nombreuses façons d’aborder la création de systèmes agentiques d’IA. Étant donné que, dans la conception de l’IA générative, l’ambiguïté est une caractéristique et non un défaut, les ingénieurs ont parfois du mal à savoir par où commencer. Nous avons créé un ensemble de principes de conception UX centrés sur l’humain afin de permettre aux développeurs de créer des systèmes agentiques centrés sur le client et répondant à ses besoins métier. Ces principes de conception ne constituent pas une architecture prescriptive, mais plutôt un point de départ pour les équipes qui définissent et développent des expériences agentiques.

En général, les agents devraient :

- Élargir et amplifier les capacités humaines (réflexion collective, résolution de problèmes, automatisation, etc.)
- Combler les lacunes en matière de connaissances (me permettre de me familiariser avec des domaines de connaissance, de traduire, etc.)
- Faciliter et soutenir la collaboration selon nos préférences individuelles de travail avec les autres
- Faire de nous de meilleures versions de nous-mêmes (par exemple, coach de vie/maître des tâches, qui nous aide à apprendre la régulation émotionnelle et les compétences de pleine conscience, à développer notre résilience, etc.)

## Cette leçon abordera

- Quels sont les principes de conception agentique ?
- Quelles consignes suivre lors de la mise en œuvre de ces principes de conception ?
- Quels sont quelques exemples d’utilisation de ces principes de conception ?

## Objectifs d’apprentissage

À l’issue de cette leçon, vous serez en mesure de :

1. Expliquer les principes de conception agentique
2. Expliquer les consignes d’utilisation des principes de conception agentique
3. Comprendre comment créer un agent en appliquant les principes de conception agentique

## Les principes de conception agentique

![Principes de conception agentique](../../../translated_images/fr/agentic-design-principles.1cfdf8b6d3cc73c2.webp)

### Agent (Espace)

Il s’agit de l’environnement dans lequel l’agent fonctionne. Ces principes orientent la façon dont nous concevons les agents qui évoluent dans les mondes physiques et numériques.

- **Relier, sans fusionner** – aider à mettre les gens en relation avec d’autres personnes, des événements et des connaissances exploitables, afin de favoriser la collaboration et les échanges.
- Les agents contribuent à mettre en relation les événements, les connaissances et les personnes.
- Les agents rapprochent les gens. Ils ne sont pas conçus pour remplacer ou dévaloriser les personnes.
- **Facilement accessible, mais parfois invisible** – l’agent fonctionne principalement en arrière-plan et ne nous sollicite que lorsque cela est pertinent et approprié.
  - L’agent est facile à trouver et accessible aux utilisateurs autorisés, sur tout appareil ou toute plateforme.
  - L’agent prend en charge les entrées et sorties multimodales (son, voix, texte, etc.).
  - L’agent peut passer de manière fluide du premier plan à l’arrière-plan, et d’un mode proactif à un mode réactif, selon sa perception des besoins de l’utilisateur.
  - L’agent peut fonctionner de manière invisible, mais le cheminement de ses processus en arrière-plan et sa collaboration avec d’autres agents sont transparents pour l’utilisateur et restent sous son contrôle.

### Agent (Temps)

Il s’agit de la façon dont l’agent fonctionne au fil du temps. Ces principes orientent la façon dont nous concevons des agents qui interagissent avec le passé, le présent et l’avenir.

- **Passé**: Tirer des enseignements de l’historique, qui comprend à la fois l’état et le contexte.
  - L’agent fournit des résultats plus pertinents en s’appuyant sur l’analyse de données historiques plus riches, au-delà des seuls événements, personnes ou états.
  - L’agent établit des liens à partir d’événements passés et s’appuie activement sur ses souvenirs pour interagir avec les situations actuelles.
- **Présent**: Inciter plutôt que notifier.
  - L’agent adopte une approche globale des interactions avec les personnes. Lorsqu’un événement se produit, il ne se limite pas à une notification statique ou à une autre formalité figée. Il peut simplifier les flux de travail ou générer dynamiquement des indications pour attirer l’attention de l’utilisateur au bon moment.
  - L’agent fournit des informations en fonction du contexte environnemental, des changements sociaux et culturels, et des intentions de l’utilisateur.
  - L’interaction avec l’agent peut être progressive et évoluer/en gagnant en complexité pour permettre aux utilisateurs de se perfectionner à long terme.
- **Futur**: S’adapter et évoluer.
  - L’agent s’adapte à différents appareils, plateformes et modalités.
  - L’agent s’adapte au comportement de l’utilisateur et à ses besoins en matière d’accessibilité, et peut être entièrement personnalisé.
  - L’agent est façonné par les interactions continues avec l’utilisateur et évolue grâce à elles.

### Agent (Principes fondamentaux)

Voici les éléments clés au cœur de la conception d’un agent.

- **Accepter l’incertitude tout en établissant la confiance**.
  - Un certain degré d’incertitude de l’agent est attendu. L’incertitude est un élément clé de la conception agentique.
  - La confiance et la transparence sont des fondements essentiels de la conception agentique.
  - Les personnes contrôlent le moment où l’agent est activé/ou désactivé, et son état est clairement visible à tout moment.

## Consignes de mise en œuvre de ces principes

Lorsque vous appliquez les principes de conception précédents, suivez les consignes ci-dessous :

1. **Transparence**: Informer l’utilisateur de l’intervention de l’IA et de son fonctionnement (y compris ses actions passées), et lui expliquer comment donner son avis et modifier le système.
2. **Contrôle**: Permettre à l’utilisateur de personnaliser le système, de définir ses préférences et de contrôler le système et ses attributs (y compris la possibilité d’oublier).
3. **Cohérence**: Viser des expériences multimodales cohérentes sur tous les appareils et points de terminaison. Utiliser des éléments d’interface utilisateur familiers/et d’expérience utilisateur lorsque c’est possible (par exemple, une icône de microphone pour l’interaction vocale) et réduire autant que possible la charge cognitive du client (par exemple, privilégier des réponses concises, des supports visuels et du contenu « En savoir plus »).

## Comment concevoir un agent de voyage en appliquant ces principes et consignes

Imaginez que vous concevez un agent de voyage. Voici comment vous pourriez envisager d’appliquer les principes et consignes de conception :

1. **Transparence** – Indiquer à l’utilisateur que l’agent de voyage est un agent doté d’IA. Fournir quelques instructions de base pour commencer (par exemple, un message « Bonjour » et des exemples de requêtes). Documenter clairement ces éléments sur la page du produit. Afficher la liste des requêtes que l’utilisateur a formulées par le passé. Expliquer clairement comment donner son avis (pouces vers le haut ou vers le bas, bouton Envoyer des commentaires, etc.). Indiquer clairement si l’agent est soumis à des restrictions d’utilisation ou de sujet.
2. **Contrôle** – Veiller à ce que l’utilisateur sache clairement comment modifier l’agent après sa création, notamment à l’aide de l’invite système. Lui permettre de choisir le niveau de détail de l’agent, son style rédactionnel et les sujets dont il ne doit pas parler. Permettre à l’utilisateur de consulter et de supprimer les fichiers ou données associés, les requêtes et les conversations passées.
3. **Cohérence** – Veiller à ce que les icônes Partager la requête, Ajouter un fichier ou une photo et Identifier une personne ou un élément soient standardisées et facilement reconnaissables. Utiliser l’icône de trombone pour indiquer le téléversement d’un fichier/à partager avec l’agent, et une icône d’image pour indiquer le téléversement de graphiques.

## Exemples de code

Utilisez la même connexion CLI, le même projet Foundry et le même déploiement de modèle que dans les leçons 01 et 02. En cas d’erreur d’identifiants, vérifiez le [locataire, l’abonnement et le rôle associé au projet](../00-course-setup/README.md#verify-your-setup) avant de changer de compte.

- Python : [Agent Framework](./code_samples/03-python-agent-framework.ipynb)
- .NET : [Agent Framework](./code_samples/03-dotnet-agent-framework.md)


## Vous avez d’autres questions sur les modèles de conception agentique de l’IA ?

Rejoignez le [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) pour rencontrer d’autres apprenants, participer aux heures de permanence et obtenir des réponses à vos questions sur les agents d’IA.

## Ressources supplémentaires

- <a href="https://openai.com" target="_blank">Pratiques pour gouverner les systèmes d’IA agentique | OpenAI</a>
- <a href="https://microsoft.com" target="_blank">Le projet HAX Toolkit - Microsoft Research</a>
- <a href="https://responsibleaitoolbox.ai" target="_blank">Boîte à outils d’IA responsable</a>

## Leçon précédente

[Découverte des frameworks agentiques](../02-explore-agentic-frameworks/README.md)

## Leçon suivante

[Modèle de conception d’utilisation des outils](../04-tool-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->