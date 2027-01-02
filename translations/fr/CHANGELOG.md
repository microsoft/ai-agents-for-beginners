# Journal des modifications

Toutes les modifications notables apportées au cours **AI Agents for Beginners** sont consignées dans ce fichier.

## [Released] — 2026-12-07

### Ajouté

- **Instructions de connexion Azure avec un compte personnel** dans [Configuration du cours](./00-course-setup/README.md), notamment la sélection du locataire, son épinglage facultatif, l’accès au projet Foundry, la vérification de la configuration et le dépannage de l’authentification.
- **Exemples exécutables d’agent de prompt Foundry et de harnais Copilot** dans la leçon 02, accompagnés d’instructions comparant les types d’agents de prompt, hébergés et autres de Microsoft.
- **Dépendances A2A distantes facultatives** dans [la leçon 11](./11-agentic-protocols/README.md), séparées de l’installation par défaut, car le notebook de workflow correspondant montre une collaboration en processus.
- **Correction de l’exemple de voyage concurrent de la leçon 08** afin que le planificateur fonctionne de manière indépendante, que chaque réponse en flux soit étiquetée avec l’ID de son exécuteur, et que le guide corresponde au graphe de répartition du notebook et explique quand utiliser une dépendance séquentielle.

### Modifié

- **Actualisation de la présentation du cours et des conseils d’apprentissage** dans le README principal et le [Guide d’étude](./STUDY_GUIDE.md), précisant les parcours Foundry, Azure OpenAI direct et fournisseur local, et ajoutant des liens vers les prérequis des leçons.
- **Authentification standardisée pour les notebooks Python Agent Framework utilisant Foundry** avec les informations d’identification Azure CLI, le ciblage facultatif d’un locataire et des vérifications préalables exploitables. Aucun paramètre ni identifiant Azure actif n’est inclus.
- **Mise à jour des versions épinglées par défaut des dépendances du SDK** et documentation séparée de l’adaptateur A2A et du SDK facultatifs dans `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Migration du serveur MCP de la leçon 11 vers le SDK MCP 2.x `MCPServer` API**, et actualisation de son client direct pour `streamable_http_client`, avec isolation de l’ensemble de dépendances MCP 1.x de la démonstration Chainlit. L’exemple de protocole montre la progression et la sollicitation d’informations sans échantillonnage obsolète initié par le serveur ni notifications de journalisation.
- **Correction des instructions d’autorisation des tests de fumée** pour utiliser Foundry Agent Consumer pour l’identité de charge de travail, plutôt que le rôle Foundry User du développeur.

### Validation et limitations

- Les ensembles de dépendances actuels à la racine et isolés pour Chainlit ont été résolus avec succès avec `pip install --dry-run`; les index de packages publiés ont confirmé que les versions épinglées d’Agent Framework, d’Azure et de MCP sont à jour.
- Six tests du magasin d’événements MCP ont réussi. Un test d’intégration en boucle locale avec le SDK MCP 2.3.0 a répertorié les outils, accepté la sollicitation d’informations, exécuté les trois outils du serveur et reçu les rappels de progression ; le graphe de voyage concurrent a également réussi avec Agent Framework Core 1.26.0 et des agents de test locaux.
- Une validation en direct antérieure a couvert dix notebooks Python principaux d’Agent Framework ainsi que les exemples d’agent de prompt et de harnais de la leçon 02, avec cinq tests d’authentification ciblés réussis. Elle précède l’actualisation actuelle des dépendances et ne prouve pas que tous les notebooks fonctionnent avec les versions épinglées actuelles.
- La paire de packages A2A facultative a passé les vérifications de dépendances et la construction du client local. L’interopérabilité A2A distante n’a pas été testée.
- La connexion avec un compte personnel, l’exécution Foundry hébergée, l’exécution des notebooks adossés à Azure, le workflow de connexion Bing de la leçon 08 et le déploiement d’agents hébergés n’ont pas été testés en direct ; le workflow de la leçon 08 a été exercé avec des agents de test locaux.
- Aucun paramètre de projet ni identifiant actif n’a été ajouté, et les fichiers de traduction n’ont pas été modifiés.

## [Released] — 2026-12-02

### Ajouté

- **Présentation des types d’agents Microsoft** dans [la leçon 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): tableaux comparatifs des agents déclaratifs Microsoft 365 Copilot/à moteur personnalisé et des agents de prompt, de prompt vocal et hébergés de Microsoft Foundry ; aperçu du runtime du harnais Microsoft Copilot (préliminaire) ; guide de sélection et trois questions de vérification des connaissances.
- **Liens croisés** depuis [la leçon 01](./01-intro-to-ai-agents/README.md), [la leçon 14](./14-microsoft-agent-framework/README.md), et [la leçon 16](./16-deploying-scalable-agents/README.md), ainsi que des liens vers l’ingénierie du contexte et la mémoire dans les leçons 12 et 13.

### Modifié

- **Les conseils sur les services de la leçon 02** utilisent désormais Microsoft Foundry Agent Service (anciennement Azure AI Agent Service), suppriment l’affirmation générale selon laquelle il s’agit d’une préversion publique, distinguent la pile V2 du cours des exemples du SDK thread/run hérité et renvoient vers la documentation actuelle.
- **Les conseils d’hébergement de la leçon 16** distinguent désormais la prise en charge de l’orchestration par un agent hébergé de l’orchestration gérée par Foundry dans un agent de prompt. La préversion du harnais Microsoft Copilot n’est pas recommandée pour les charges de travail de production.
- **Les corrections fondées sur les sources actuelles** recommandent Work IQ Dev Tools comme parcours pro-code pour les scénarios d’agents déclaratifs Microsoft 365 pris en charge, et mentionnent l’option de Copilot Studio permettant de créer un agent propulsé par un harnais à partir d’un agent utilisant un harnais standard.

### Remarques et limitations connues

- Les workflows déclaratifs Foundry en préversion (préliminaire) ont été retirés le **1er décembre 2026**; ; la présentation renvoie vers l’orchestration basée sur du code avec Microsoft Agent Framework et les instructions de migration.
- Sources vérifiées le **2 décembre 2026**. Les exemples de code, les notebooks, les dépendances et la CI n’ont pas changé. Les traductions et les images traduites sont laissées à Co-op Translator après la fusion.

## [Released] — 2026-07-14

Cette version fait passer le cours au-delà de deux modèles récemment déclarés obsolètes, migre les notebooks de leçon restants vers l’API stable Microsoft Agent Framework et valide les notebooks Python avec un déploiement Microsoft Foundry actif.

### Modifié

- **Abandon des modèles obsolètes (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Les deux modèles `gpt-4.1` et `gpt-4.1-mini` sont désormais obsolètes (date de retrait annoncée **14 octobre 2026**). Remplacement de toutes les références du cours (documentation, `.env.example`, Python/notebooks et exemples .NET) par les modèles non obsolètes `gpt-5-mini`. L’exemple de routage de modèles de la leçon 16 conserve un contraste entre/petit et grand avec `gpt-5-nano` (petit) et `gpt-5-mini` (grand). Les fichiers tiers intégrés ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), le texte historique de GitHub Models et les `azure-openai-to-responses` notes sur les capacités de la compétence ont volontairement été laissés inchangés.
- **Migration du notebook de transfert de la leçon 14 vers l’API stable.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) utilise désormais `agent_framework.orchestrations.HandoffBuilder` avec un flux basé sur `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`, et `FoundryChatClient` (en remplaçant les symboles supprimés antérieurs à la version 1.0 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` symboles).
- **Migration du notebook de la leçon 14 avec intervention humaine vers l’API stable.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) met désormais en pause via `ctx.request_info(...)` + `@response_handler` (en remplaçant `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), se construit avec `WorkflowBuilder(start_executor=..., output_executors=[...])`, gère la sortie structurée via `default_options={"response_format": ...}`et utilise une réponse scriptée afin que le notebook s’exécute sans surveillance (sans blocage `input()`).
- **Configuration de l’environnement** ([.env.example](../../.env.example)): remplacement des noms de déploiement de modèle par `gpt-5-mini`; ajout de `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (pour le routage de la leçon 16) et du paramètre auparavant manquant de `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (la leçon 15 sur l’utilisation du navigateur).
- **Dépendances** ([requirements.txt](../../requirements.txt)): versions épinglées de `agent-framework`, `agent-framework-foundry`, et `agent-framework-openai` à `~=1.10.0` pour obtenir un ensemble cohérent et validé (La version 1.11.0 introduit des changements incompatibles expérimentaux dans les interfaces utilisées par ces leçons).

### Remarques et limitations connues

- **Validation avec Microsoft Foundry actif.** Les notebooks Python ont été exécutés sans interface graphique avec `nbconvert` dans un projet Microsoft Foundry utilisant `gpt-5-mini` (et `gpt-5-nano` pour le routage de la leçon 16). Déployez des modèles équivalents non obsolètes dans votre propre projet ; les notebooks lisent le nom du déploiement depuis `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Certaines leçons nécessitent toujours des ressources supplémentaires.** La leçon 05 nécessite Azure AI Search ; le workflow d’ancrage Bing de la leçon 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) nécessite une connexion Bing et les outils hébergés de Microsoft Foundry Agent Service ; la leçon 13 (Cognee) et la leçon 17 (Foundry Local) nécessitent leurs propres runtimes.

## [Released] — 2026-07-13

Cette version ajoute deux nouvelles leçons qui complètent le parcours de déploiement — en faisant évoluer les agents jusqu’à Microsoft Foundry et en les ramenant à un seul poste de travail — ainsi qu’un pipeline de tests de fumée, une navigation actualisée dans le cours, de nouvelles compétences pour les apprenants et une identité visuelle mise à jour.

### Ajouté

- **Leçon 16 — Déploiement d’agents évolutifs avec Microsoft Foundry.** Nouvelle leçon [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) et notebook exécutable [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) création d’un agent de support client de production (outils, RAG, mémoire, routage de modèles, mise en cache des réponses, approbation humaine, étape d’évaluation et traçage OpenTelemetry), avec des diagrammes Mermaid pour le développement/le déploiement/et l’exécution, une vérification des connaissances, un devoir et un défi.
- **Leçon 17 — Création d’agents IA locaux avec Foundry Local et Qwen.** Nouvelle leçon [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) et notebook [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) création d’un assistant d’ingénierie entièrement exécuté sur l’appareil (appel de fonctions Qwen via Foundry Local, outils de fichiers en bac à sable, RAG local avec Chroma, MCP local facultatif), avec uniquement local / RAG local / des diagrammes d’appel d’outils, une vérification des connaissances, un devoir et un défi.
- **Pipeline de tests de fumée.** Nouveau [test de fumée de l’IA](https://github.com/marketplace/actions/ai-smoke-test) workflow [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) et catalogues par leçon sous [tests/](./tests/README.md) pour les agents déployables des leçons 01, 04, 05 et 16, avec un README d’index associant chaque catalogue à sa leçon et au nom de l’agent hébergé. La leçon 16 comporte une section « Validation d’un agent déployé avec des tests de fumée » ; les leçons 01/04/et 05 gagnent un renvoi facultatif aux tests de fumée.
- **Compétences pour les apprenants.** Nouvelles compétences Agent sous `.agents/skills/`: [déploiement d’agents évolutifs](./.agents/skills/deploying-scalable-agents/SKILL.md), [agents IA locaux](./.agents/skills/local-ai-agents/SKILL.md) (regroupant les conseils des leçons 16 et 17), et [tests-des-exemples-du-cours](./.agents/skills/testing-course-samples/SKILL.md) (pour valider les exemples de notebooks avec un Microsoft Foundry actif / configuration Azure OpenAI).
- **Exécuteur de validation des notebooks.** Nouveau [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) qui exécute sans interface graphique chaque notebook Python avec `nbconvert` et affiche une matrice RÉUSSITE/ÉCHEC (ainsi que `results.json`). Il détecte automatiquement la racine du dépôt et Python, exclut les notebooks hors cours (`.venv`, `site-packages`, `translations`, les ressources modèles des compétences) et `.NET` les notebooks par défaut, et prend en charge `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`, et `-Python`.
- **Navigation dans le cours.** Ajout de liens vers la leçon précédente/et la leçon suivante pour les leçons 11 à 15 (qui manquaient auparavant) afin que tout le cours soit relié dans les deux sens, de 00 à 18.
- **Nouvelles vignettes.** Vignettes pour les leçons 16 et 17, ainsi qu’une image sociale du dépôt actualisée [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (qui présente désormais les deux nouvelles leçons et l’URL `aka.ms/ai-agents-beginners` URL).
- **Dépendances** ([requirements.txt](../../requirements.txt)): ajout de `foundry-local-sdk` et `chromadb` pour la leçon 17.

### Modifié

- **README [.md](./README.md)** tableau des leçons : les leçons 16 et 17 renvoient désormais vers leur contenu (auparavant indiquées comme « À venir »); image du dépôt mise à jour vers `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: ajout des leçons 16 et 17 au guide détaillé des leçons et aux parcours d’apprentissage, ainsi que d’une section « Validation des agents déployés avec des tests de fumée ».
- **[AGENTS.md](./AGENTS.md)**: mise à jour du nombre de leçons/description (00–18), ajout d’une section de validation des tests de fumée et d’exemples de nommage des échantillons pour les leçons 16/et 17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "« Leçon précédente » renvoie désormais à la leçon 17 (au lieu de la leçon 15), ce qui complète la chaîne.
- **Références aux modèles standardisées sur des modèles non obsolètes.** Remplacement de toutes les `gpt-4o` / `gpt-4o-mini` références dans le cours (documents, `.env.example`, notebooks Python/et exemples .NET) par `gpt-4.1-mini` — `gpt-4o` (toutes les versions) sera retiré en 2026. L’exemple de routage des modèles de la leçon 16 conserve un contraste entre un modèle/grand à l’aide des modèles `gpt-4.1-mini` (petit) et `gpt-4.1` (grand). Les notebooks Python sélectionnent désormais le modèle à partir de variables d’environnement (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) au lieu de coder en dur le nom d’un modèle.

### Remarques et limitations connues

- **Tester l’autorisation.** Configurez les secrets OIDC Azure (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) et attribuez le rôle d’identité de charge de travail **Foundry Agent Consumer** à chaque agent cible, ou au niveau du projet si vous testez plusieurs agents. L’identité du workflow n’a pas besoin du rôle **Foundry User** . Consultez le [README des/tests](./tests/README.md).
- **La leçon 17 s’exécute uniquement en local.** Elle ne dispose pas de point de terminaison Foundry Responses ; l’action de test d’autorisation ne s’applique donc pas. Vérifiez-la en exécutant le notebook sur votre poste de travail.

## [Released] — 2026-07-06

Cette version fait migrer le cours vers l’ **API Azure OpenAI Responses**, standardise les noms des produits en adoptant **Microsoft Foundry** et le **Microsoft Agent Framework (MAF)**, retire GitHub Models, met à jour les versions des SDK et ajoute du contenu sur les modèles locaux et l’hébergement d’autres frameworks sur Foundry.

### Ajouts

- **Compétence de migration** — Installation de la [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) compétence d’agent (depuis [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) dans le répertoire `.agents/skills/`, avec ses références et son script d’analyse.
- **Foundry Local (exécuter des modèles sur l’appareil)** — Nouvelle section « Fournisseur alternatif : Foundry Local » dans le [00-course-setup/README.md](./00-course-setup/README.md) couvrant l’installation (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`et le raccordement `FoundryLocalManager` à Microsoft Agent Framework via `OpenAIChatClient`.
- **Hébergement d’agents LangChain / et LangGraph sur Microsoft Foundry** — Nouvelle section dans le [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) ainsi qu’un exemple exécutable [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) utilisant `langchain-azure-ai[hosting]` et `ResponsesHostServer` (le protocole `/responses` protocole)basé sur [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Nouvelle section « Exemple concret : Microsoft Project Opal » dans le [15-browser-use/README.md](./15-browser-use/README.md) présentant Opal comme un agent d’utilisation d’ordinateur en entreprise et établissant des liens avec les concepts du cours (intervention humaine, confiance/sécurité, planification, compétences).
- **Deuxième exemple Python pour la leçon 02** — Ajout de [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (voir « Modifications » — migré depuis l’ancien notebook Semantic Kernel) et référencé dans le README de la leçon.
- **Modèles et fournisseurs** section ajoutée à [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Modifications

- **Chat Completions → Responses API (Python).** Les exemples qui appelaient directement le modèle ont été migrés de Chat Completions vers l’API Responses (`client.responses.create(input=..., store=False)`, `resp.output_text`), en utilisant le client `OpenAI` avec le point de terminaison Azure OpenAI stable `/openai/v1/` point de terminaison (non `api_version`). Exemples concernés :
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — le parcours complet d’appel de fonctions (schéma d’outil aplati au format Responses, résultats des outils renvoyés sous forme de `function_call_output`, `max_output_tokens`, etc.).
- **GitHub Models → Azure OpenAI.** GitHub Models est obsolète (et sera retiré en **juillet 2026**) et ne prend pas en charge l’API Responses. Tous les parcours de code utilisant GitHub Models ont été convertis vers Azure OpenAI / et Microsoft Foundry dans les exemples Python et .NET :
  - Python : notebooks de workflow de la leçon 08 (`01`–`03`), leçon 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET : `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + les documents associés `.md` et les notebooks dotNET de workflow de la leçon 08/`.md` (`01`–`03`) utilisent désormais `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` avec `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** L’ancien `02-semantic-kernel.ipynb` a été réécrit pour utiliser Microsoft Agent Framework avec Azure OpenAI (Responses API) et renommé `02-python-agent-framework-azure-openai.ipynb`.
- **Standardisation sur `FoundryChatClient` + `as_agent`.** Les README et le code des notebooks qui faisaient référence à `AzureAIProjectAgentProvider` ont été harmonisés selon le modèle canonique utilisé dans la leçon 01 et dans les exemples du framework lui-même : `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` avec `provider.as_agent(...)`. Mis à jour dans les README et notebooks des leçons 02 à 14 (par exemple, la mémoire de la leçon 13 et tous les notebooks de la leçon 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Noms des produits.** Renommés dans tout le contenu anglais :
  - « Azure AI Foundry » / « Azure AI Studio » → **Microsoft Foundry**
  - « Azure AI Agent Service » → **Microsoft Foundry Agent Service**
  - (Inchangés : « Azure OpenAI », « Azure AI Search », « Azure AI Inference » et les noms des variables d’environnement.)
- **Dépendances** ([requirements.txt](../../requirements.txt)):
  - Version épinglée de `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Version minimale épinglée de `openai>=1.108.1` (requise pour l’API Responses).
  - Suppression de `azure-ai-inference` (qui n’était utilisé que par les exemples GitHub Models migrés).
- **Configuration de l’environnement** ([.env.example](../../.env.example)): suppression des variables GitHub Models (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); ajout de `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`et de `AZURE_OPENAI_API_KEY`facultatif ; mise à jour des noms pour Microsoft Foundry.
- **Documentation** — Mise à jour de [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)et [STUDY_GUIDE.md](./STUDY_GUIDE.md) pour les éléments ci-dessus (variables d’environnement de configuration, extrait de vérification, indications sur les fournisseurs, noms).

### Supprimés

- Les étapes d’intégration et les variables d’environnement de GitHub Models ont été supprimées des documents de configuration (remplacés par Azure OpenAI / et Microsoft Foundry).

### Sécurité / Confidentialité (nettoyage du partage public)

- Suppression des résultats d’exécution des notebooks Jupyter qui révélaient un véritable **ID d’abonnement Azure**, groupe de ressources / noms de ressources et ID de connexion Bing, ainsi que des **chemins de fichiers locaux et noms d’utilisateur des développeurs**, dans :
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Vérification : aucune clé d’API, aucun jeton, aucun ID d’abonnement ni chemin personnel ne subsiste dans le contenu anglais suivi (les `GITHUB_TOKEN` références restantes sont le jeton GitHub Actions dans les workflows et le PAT du serveur GitHub MCP dans la configuration de la leçon 11 — tous deux légitimes et sans rapport avec GitHub Models).

### Remarques et limitations connues

- **Non exécutés/ni compilés.** Il s’agit d’exemples pédagogiques mis à jour pour garantir la cohérence de l’API et des noms ; ils n’ont pas été exécutés avec des ressources Azure actives, et les exemples .NET n’ont pas été compilés dans cet environnement. Vérifiez-les avec votre propre déploiement Microsoft Foundry/Azure OpenAI. / déploiement Azure OpenAI.
- **Le déploiement du modèle doit prendre en charge l’API Responses.** Utilisez un déploiement tel que `gpt-4.1-mini`, `gpt-4.1`, ou un `gpt-5.x` modèle. Les modèles plus anciens prennent en charge les fonctionnalités essentielles de Responses, mais pas toutes les fonctionnalités.
- **Version d’agent-framework.** Les exemples ciblent la dernière version de MAF (`>=1.10.0`). L’appel canonique de création d’agent est `client.as_agent(...)`; les API ont été vérifiées à l’aide de la documentation publiée du framework et d’une version installée. Si vous épinglez une version différente, vérifiez la disponibilité des méthodes (`as_agent` par rapport à `create_agent`).
- **Le notebook de workflow 04 de la leçon 08** conserve volontairement `AzureAIAgentClient` (à partir de `agent-framework-azure-ai`) car il utilise les outils hébergés de Microsoft Foundry Agent Service (ancrage Bing, interpréteur de code); il est déjà basé sur Responses.
- **.Déploiement par défaut .NET.** Deux exemples de workflow dotNET de la leçon 08 utilisaient auparavant un modèle spécifique codé en dur ; ils utilisent désormais par défaut `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Si un exemple repose sur une entrée multimodale/de vision, définissez `AZURE_OPENAI_DEPLOYMENT` sur un modèle approprié.
- **Foundry Local** expose un point de terminaison compatible avec OpenAI **Chat Completions** et est destiné au développement local ; utilisez Azure OpenAI / ou Microsoft Foundry pour bénéficier de l’ensemble des fonctionnalités de l’API Responses.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->