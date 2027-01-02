[![RAG agentique](../../../translated_images/fr/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Cliquez sur l’image ci-dessus pour regarder la vidéo de cette leçon)_

# RAG agentique

Cette leçon présente une vue d’ensemble complète de la génération augmentée par récupération agentique (RAG agentique), un paradigme émergent de l’IA dans lequel les grands modèles de langage (LLM) planifient de manière autonome les étapes suivantes tout en extrayant des informations de sources externes. Contrairement aux approches statiques qui consistent à récupérer puis à lire, le RAG agentique fait appel de manière itérative au LLM, en alternant avec des appels à des outils ou à des fonctions et des sorties structurées. Le système évalue les résultats, affine les requêtes, fait appel à d’autres outils si nécessaire et poursuit ce cycle jusqu’à obtenir une solution satisfaisante.

## Introduction

Pour le [notebook Python](./code_samples/05-python-agent-framework.ipynb), terminez la [configuration du notebook Foundry](../00-course-setup/README.md#verify-your-setup). Sa base de connaissances est en mémoire : aucun service Azure AI Search, index ni clé n’est nécessaire.

Cette leçon abordera les sujets suivants

- **Comprendre le RAG agentique:**  Découvrir le paradigme émergent de l’IA dans lequel les grands modèles de langage (LLM) planifient de manière autonome les étapes suivantes tout en extrayant des informations de sources de données externes.
- **Comprendre l’approche itérative de type créateur-vérificateur:** Comprendre la boucle d’appels itératifs au LLM, alternant avec des appels à des outils ou à des fonctions et des sorties structurées, conçue pour améliorer l’exactitude et gérer les requêtes mal formées.
- **Explorer les applications pratiques:** Repérer les situations où le RAG agentique excelle, comme les environnements privilégiant l’exactitude, les interactions complexes avec les bases de données et les flux de travail étendus.

## Objectifs d’apprentissage

À la fin de cette leçon, vous saurez/comprendre :

- **Comprendre le RAG agentique:** Découvrir le paradigme émergent de l’IA dans lequel les grands modèles de langage (LLM) planifient de manière autonome les étapes suivantes tout en extrayant des informations de sources de données externes.
- **Approche itérative de type créateur-vérificateur:** Comprendre le concept d’une boucle d’appels itératifs au LLM, alternant avec des appels à des outils ou à des fonctions et des sorties structurées, conçue pour améliorer l’exactitude et gérer les requêtes mal formées.
- **Maîtriser le processus de raisonnement:** Comprendre la capacité du système à maîtriser son propre processus de raisonnement et à décider comment aborder les problèmes sans s’appuyer sur des parcours prédéfinis.
- **Flux de travail:** Comprendre comment un modèle agentique décide de manière autonome de récupérer des rapports sur les tendances du marché, de repérer des données sur les concurrents, de mettre en corrélation les indicateurs de ventes internes, de synthétiser les résultats et d’évaluer la stratégie.
- **Boucles itératives, intégration d’outils et mémoire:** Découvrir comment le système s’appuie sur un modèle d’interaction en boucle, en conservant son état et sa mémoire d’une étape à l’autre afin d’éviter les boucles répétitives et de prendre des décisions éclairées.
- **Gestion des modes d’échec et autocorrection:** Explorer les mécanismes robustes d’autocorrection du système, notamment l’itération et les nouvelles requêtes, l’utilisation d’outils de diagnostic et le recours à la supervision humaine.
- **Limites de l’agentivité:** Comprendre les limites du RAG agentique, en mettant l’accent sur l’autonomie propre à un domaine, la dépendance à l’infrastructure et le respect des garde-fous.
- **Cas d’usage pratiques et valeur ajoutée:** Repérer les situations où le RAG agentique excelle, comme les environnements privilégiant l’exactitude, les interactions complexes avec les bases de données et les flux de travail étendus.
- **Gouvernance, transparence et confiance:** Découvrir l’importance de la gouvernance et de la transparence, notamment du raisonnement explicable, de la maîtrise des biais et de la supervision humaine.

## Qu’est-ce que le RAG agentique ?

Génération augmentée par récupération agentique (RAG agentique) est un paradigme émergent de l’IA dans lequel les grands modèles de langage (LLM) planifient de manière autonome les étapes suivantes tout en extrayant des informations de sources externes. Contrairement aux approches statiques qui consistent à récupérer puis à lire, le RAG agentique fait appel de manière itérative au LLM, en alternant avec des appels à des outils ou à des fonctions et des sorties structurées. Le système évalue les résultats, affine les requêtes, fait appel à d’autres outils si nécessaire et poursuit ce cycle jusqu’à obtenir une solution satisfaisante. Cette approche itérative de type « créateur-vérificateur » améliore l’exactitude, gère les requêtes mal formées et garantit des résultats de grande qualité.

Le système maîtrise activement son processus de raisonnement : il reformule les requêtes qui échouent, choisit d’autres méthodes de récupération et combine plusieurs outils — comme la recherche vectorielle dans Azure AI Search, les bases de données SQL ou les API personnalisées — avant de finaliser sa réponse. La capacité à maîtriser son propre processus de raisonnement est ce qui distingue un système agentique. Les implémentations traditionnelles du RAG s’appuient sur des parcours prédéfinis, tandis qu’un système agentique détermine de manière autonome la séquence d’étapes en fonction de la qualité des informations qu’il trouve.

## Définition de la génération augmentée par récupération agentique (RAG agentique)

Génération augmentée par récupération agentique (RAG agentique) est un paradigme émergent du développement de l’IA dans lequel les LLM ne se contentent pas d’extraire des informations de sources de données externes : ils planifient aussi de manière autonome les étapes suivantes. Contrairement aux approches statiques qui consistent à récupérer puis à lire, ou aux séquences d’instructions soigneusement écrites, le RAG agentique repose sur une boucle d’appels itératifs au LLM, alternant avec des appels à des outils ou à des fonctions et des sorties structurées. À chaque tour, le système évalue les résultats obtenus, décide s’il doit affiner ses requêtes, fait appel à d’autres outils si nécessaire et poursuit ce cycle jusqu’à obtenir une solution satisfaisante.

Cette approche itérative de type « créateur-vérificateur » vise à améliorer l’exactitude et à gérer les requêtes mal formées adressées aux bases de données structurées (par exemple NL2SQL), tout en garantissant des résultats équilibrés et de grande qualité. Au lieu de s’appuyer uniquement sur des chaînes d’instructions soigneusement conçues, le système maîtrise activement son processus de raisonnement. Il peut reformuler les requêtes qui échouent, choisir d’autres méthodes de récupération et combiner plusieurs outils — comme la recherche vectorielle dans Azure AI Search, les bases de données SQL ou les API personnalisées — avant de finaliser sa réponse. Cela évite d’avoir recours à des cadres d’orchestration trop complexes. Une boucle relativement simple du type « appel au LLM → utilisation d’un outil → appel au LLM → … » peut au contraire produire des résultats sophistiqués et bien étayés.

![Boucle centrale du RAG agentique](../../../translated_images/fr/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Maîtriser le processus de raisonnement

La capacité à maîtriser son propre processus de raisonnement est ce qui distingue un système « agentique ». Les implémentations traditionnelles du RAG dépendent souvent d’un parcours défini à l’avance par des humains : une chaîne de raisonnement qui précise quoi récupérer et à quel moment.
Mais un système véritablement agentique décide en interne de la manière d’aborder le problème. Il ne se contente pas d’exécuter un script : il détermine de manière autonome la séquence d’étapes en fonction de la qualité des informations qu’il trouve.
Par exemple, si on lui demande de créer une stratégie de lancement de produit, il ne s’appuie pas uniquement sur une instruction qui détaille l’ensemble du processus de recherche et de prise de décision. Le modèle agentique décide plutôt de manière autonome de :

1. Récupérer les rapports actuels sur les tendances du marché à l’aide de Bing Web Grounding
2. Repérer les données pertinentes sur les concurrents à l’aide d’Azure AI Search.
3.	Mettre en corrélation les indicateurs historiques des ventes internes à l’aide d’Azure SQL Database.
4. Synthétiser les résultats dans une stratégie cohérente orchestrée par Azure OpenAI Service.
5.	Évaluer la stratégie pour repérer les lacunes ou les incohérences et, si nécessaire, lancer une nouvelle recherche.
Toutes ces étapes — affiner les requêtes, choisir les sources, itérer jusqu’à ce que la réponse soit « satisfaisante » — sont décidées par le modèle et non prédéfinies par un humain.

## Boucles itératives, intégration d’outils et mémoire

![Architecture d’intégration des outils](../../../translated_images/fr/tool-integration.0f569710b5c17c10.webp)

Un système agentique repose sur un modèle d’interaction en boucle :

- **Appel initial:** L’objectif de l’utilisateur (c’est-à-dire son invite) est transmis au LLM.
- **Appel d’outil:** Si le modèle repère des informations manquantes ou des instructions ambiguës, il sélectionne un outil ou une méthode de récupération — par exemple une requête dans une base de données vectorielle (par exemple une recherche hybride dans Azure AI Search sur des données privées) ou un appel SQL structuré — pour recueillir davantage de contexte.
- **Évaluation et affinage:** Après avoir examiné les données renvoyées, le modèle décide si elles sont suffisantes. Dans le cas contraire, il affine la requête, essaie un autre outil ou ajuste son approche.
- **Répéter jusqu’à satisfaction:** Ce cycle se poursuit jusqu’à ce que le modèle estime disposer de suffisamment d’éléments et de preuves pour fournir une réponse finale bien argumentée.
- **Mémoire et état:** Comme le système conserve son état et sa mémoire d’une étape à l’autre, il peut se rappeler ses tentatives précédentes et leurs résultats, éviter les boucles répétitives et prendre des décisions plus éclairées au fil du processus.

Au fil du temps, cela crée une impression de compréhension évolutive, qui permet au modèle de gérer des tâches complexes en plusieurs étapes sans qu’un humain ait constamment besoin d’intervenir ou de modifier l’invite.

## Gestion des modes d’échec et autocorrection

L’autonomie du RAG agentique repose également sur des mécanismes robustes d’autocorrection. Lorsque le système se retrouve dans une impasse — par exemple s’il récupère des documents non pertinents ou rencontre des requêtes mal formées — il peut :

- **Itérer et lancer une nouvelle requête:** Au lieu de renvoyer des réponses de faible valeur, le modèle essaie de nouvelles stratégies de recherche, reformule les requêtes de base de données ou examine d’autres ensembles de données.
- **Utiliser des outils de diagnostic:** Le système peut appeler des fonctions supplémentaires conçues pour l’aider à déboguer ses étapes de raisonnement ou à confirmer l’exactitude des données récupérées. Des outils comme Azure AI Tracing seront essentiels pour assurer une observabilité et une surveillance robustes.
- **Recourir à la supervision humaine:** Dans les situations à haut risque ou en cas d’échecs répétés, le modèle peut signaler son incertitude et demander l’aide d’un humain. Une fois que celui-ci a fourni des commentaires correctifs, le modèle peut en tenir compte par la suite.

Cette approche itérative et dynamique permet au modèle de s’améliorer continuellement : il ne s’agit pas d’un système qui ne fonctionne qu’en un seul passage, mais d’un système qui tire les leçons de ses erreurs au cours d’une session.

![Mécanisme d’autocorrection](../../../translated_images/fr/self-correction.da87f3783b7f174b.webp)

## Limites de l’agentivité

Malgré son autonomie dans le cadre d’une tâche, le RAG agentique n’est pas comparable à l’intelligence artificielle générale. Ses capacités « agentiques » se limitent aux outils, aux sources de données et aux politiques définis par les développeurs humains. Il ne peut ni inventer ses propres outils ni sortir des limites du domaine établies. Il excelle plutôt à orchestrer de manière dynamique les ressources disponibles.
Voici quelques différences clés par rapport à des formes d’IA plus avancées :

1. **Autonomie propre à un domaine:** Les systèmes de RAG agentique visent à atteindre des objectifs définis par l’utilisateur dans un domaine connu. Ils emploient des stratégies comme la reformulation des requêtes ou la sélection d’outils pour améliorer les résultats.
2. **Dépendance à l’infrastructure:** Les capacités du système dépendent des outils et des données intégrés par les développeurs. Il ne peut dépasser ces limites sans intervention humaine.
3. **Respect des garde-fous:** Les directives éthiques, les règles de conformité et les politiques d’entreprise restent très importantes. La liberté de l’agent est toujours limitée par des mesures de sécurité et des mécanismes de supervision (du moins, espérons-le ?)

## Cas d’usage pratiques et valeur ajoutée

Le RAG agentique excelle dans les situations nécessitant un affinage itératif et de la précision :

1. **Environnements privilégiant l’exactitude:** Dans le cadre de contrôles de conformité, d’analyses réglementaires ou de recherches juridiques, le modèle agentique peut vérifier les faits à plusieurs reprises, consulter plusieurs sources et reformuler ses requêtes jusqu’à produire une réponse minutieusement vérifiée.
2. **Interactions complexes avec les bases de données:** Lorsqu’il traite des données structurées pour lesquelles les requêtes échouent souvent ou doivent être ajustées, le système peut affiner ses requêtes de manière autonome à l’aide d’Azure SQL ou de Microsoft Fabric OneLake, afin que les données finalement récupérées correspondent à l’intention de l’utilisateur.
3. **Flux de travail étendus:** Les sessions prolongées peuvent évoluer à mesure que de nouvelles informations apparaissent. Le RAG agentique peut intégrer continuellement de nouvelles données et adapter ses stratégies à mesure qu’il en apprend davantage sur le domaine du problème.

## Gouvernance, transparence et confiance

À mesure que ces systèmes gagnent en autonomie dans leur raisonnement, la gouvernance et la transparence deviennent essentielles :

- **Raisonnement explicable:** Le modèle peut fournir une piste d’audit des requêtes effectuées, des sources consultées et des étapes de raisonnement suivies pour parvenir à sa conclusion. Des outils comme Azure AI Content Safety et Azure AI Tracing / GenAIOps peuvent contribuer à préserver la transparence et à atténuer les risques.
- **Maîtrise des biais et récupération équilibrée:** Les développeurs peuvent ajuster les stratégies de récupération pour s’assurer que des sources de données équilibrées et représentatives sont prises en compte, et auditer régulièrement les résultats afin de détecter les biais ou les tendances déséquilibrées, à l’aide de modèles personnalisés destinés aux organisations spécialisées en science des données et utilisant Azure Machine Learning.
- **Supervision humaine et conformité:** Pour les tâches sensibles, l’examen humain reste essentiel. Le RAG agentique ne remplace pas le jugement humain dans les décisions à haut risque : il le complète en proposant des options vérifiées de manière plus approfondie.

Il est essentiel de disposer d’outils qui consignent clairement les actions effectuées. Sans eux, le débogage d’un processus en plusieurs étapes peut être très difficile. Voici l’exemple suivant d’un Agent run de Literal AI (l’entreprise à l’origine de Chainlit) :

![Exemple d’exécution d’agent](../../../translated_images/fr/AgentRunExample.471a94bc40cbdc0c.webp)

## Conclusion

Le RAG agentique représente une évolution naturelle de la manière dont les systèmes d’IA gèrent les tâches complexes et gourmandes en données. En adoptant un modèle d’interaction en boucle, en sélectionnant des outils de manière autonome et en affinant les requêtes jusqu’à obtenir un résultat de grande qualité, le système dépasse le simple suivi d’instructions statiques pour devenir un décideur plus adaptable et sensible au contexte. Bien que ses capacités restent limitées par les infrastructures définies par les humains et les directives éthiques, elles permettent des interactions avec l’IA plus riches, plus dynamiques et, en définitive, plus utiles aux entreprises comme aux utilisateurs finaux.

### Vous avez d’autres questions sur le RAG agentique ?

Rejoignez le [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) pour rencontrer d’autres apprenants, participer aux heures de permanence et obtenir des réponses à vos questions sur les agents d’IA.

## Ressources complémentaires

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Mettre en œuvre la génération augmentée par récupération (RAG) avec Azure OpenAI Service : découvrez comment utiliser vos propres données avec Azure OpenAI Service. Ce module Microsoft Learn propose un guide complet sur la mise en œuvre du RAG</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Évaluation et observabilité dans Microsoft Foundry</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Qu’est-ce que le RAG agentique | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">RAG agentique : guide complet de la génération augmentée par récupération basée sur des agents – Actualités sur la génération RAG</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">RAG agentique : décuplez les capacités de votre RAG grâce à la reformulation des requêtes et aux requêtes autoformulées! Recueil de recettes d’IA open source de Hugging Face</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Ajouter des couches agentiques au RAG</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">L’avenir des assistants de connaissances : Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Comment créer des systèmes de RAG agentique</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Utiliser Microsoft Foundry Agent Service pour faire évoluer vos agents d’IA</a>

### Articles universitaires

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine : amélioration itérative par rétroaction autonome</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion : agents linguistiques avec apprentissage par renforcement verbal</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC : les grands modèles de langage peuvent s’autocorriger grâce à la critique interactive avec des outils</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Génération augmentée par récupération agentique : étude sur le RAG agentique</a>

## Tester rapidement cet agent (Facultatif)

Après avoir appris à déployer des agents dans [la leçon 16](../16-deploying-scalable-agents/README.md), vous pouvez tester rapidement l’agent de cette leçon `TravelRAGAgent` — en vérifiant que ses réponses restent ancrées dans la base de connaissances — avec [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Consultez [`tests/README.md`](../tests/README.md) pour savoir comment l’exécuter.

## Leçon précédente

[Modèle de conception de l’utilisation des outils](../04-tool-use/README.md)

## Leçon suivante

[Créer des agents d’IA dignes de confiance](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->