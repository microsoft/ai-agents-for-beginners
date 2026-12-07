# Journal des modifications

Toutes les modifications importantes apportées au cours **AI Agents for Beginners** sont documentées dans ce fichier.

## [Publié] — 2026-12-07

### Ajouté

- **Instructions de connexion Azure avec un compte personnel** dans [Configuration du cours](./00-course-setup/README.md), y compris la sélection du locataire, l’épinglage facultatif du locataire, l’accès au projet Foundry, la vérification de la configuration et le dépannage de l’authentification.
- **Exemples exécutables d’agent de prompt Foundry et de harnais Copilot** dans la leçon 02, ainsi que des instructions comparant les types d’agents de prompt, hébergés et autres de Microsoft.
- **Dépendances A2A distantes facultatives** dans [la leçon 11](./11-agentic-protocols/README.md), séparées de l’installation par défaut du cours, car le bloc-notes de workflow correspondant présente une collaboration en processus.
- **Correction de l’exemple de voyage concurrent de la leçon 08** afin que le planificateur fonctionne de manière indépendante, que chaque réponse diffusée soit étiquetée avec l’ID de son exécuteur et que le guide corresponde au graphe de diffusion en éventail du bloc-notes et explique quand utiliser une dépendance séquentielle.

### Modifié

- **Actualisation de la présentation du cours et des conseils d’apprentissage** dans le README principal et le [Guide d’étude](./STUDY_GUIDE.md), en clarifiant les parcours Foundry, Azure OpenAI direct et fournisseur local, et en ajoutant des liens vers les prérequis des leçons.
- **Normalisation de l’authentification pour les blocs-notes Python Agent Framework utilisant Foundry** avec les informations d’identification Azure CLI, le ciblage facultatif du locataire et des vérifications préalables exploitables. Aucun paramètre ni identifiant Azure actif n’est inclus.
- **Mise à jour des versions épinglées des dépendances SDK par défaut** et documentation séparée de l’adaptateur et du SDK A2A facultatifs dans `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Migration du serveur MCP de la leçon 11 vers l’API `MCPServer` du SDK MCP 2.x**, actualisation de son client direct pour `streamable_http_client` et isolement de l’ensemble des dépendances MCP 1.x de la démo Chainlit. L’exemple de protocole présente la progression et la sollicitation sans utiliser les notifications obsolètes d’échantillonnage ou de journalisation initiées par le serveur.
- **Correction des instructions d’autorisation des tests de fumée** afin d’utiliser le rôle Foundry Agent Consumer pour l’identité de charge de travail plutôt que le rôle Foundry User du développeur.

### Validation et limites

- Les ensembles de dépendances actuels à la racine et isolé de Chainlit ont été résolus avec succès avec `pip install --dry-run` ; les index de paquets publiés ont confirmé que les versions épinglées d’Agent Framework, d’Azure et de MCP sont à jour.
- Six tests du magasin d’événements MCP ont réussi. Une exécution d’intégration en boucle locale avec le SDK MCP 2.3.0 a répertorié les outils, accepté une sollicitation, exécuté les trois outils du serveur et reçu des rappels de progression ; le graphe de voyage concurrent a également réussi avec Agent Framework Core 1.26.0 à l’aide d’agents de test locaux.
- Une validation en direct antérieure a couvert dix blocs-notes Python Agent Framework principaux ainsi que les exemples d’agent de prompt et de harnais de la leçon 02, avec cinq tests d’authentification ciblés réussis. Elle précède l’actualisation actuelle des dépendances et ne permet pas d’établir que tous les blocs-notes fonctionnent avec les versions épinglées actuelles.
- La paire de paquets A2A facultatifs a réussi les vérifications de dépendances et la construction du client local. L’interopérabilité A2A distante n’a pas été testée.
- La connexion avec un compte personnel, l’exécution de Foundry hébergée, les exécutions de blocs-notes reposant sur Azure, le workflow de connexion Bing de la leçon 08 et le déploiement d’agents hébergés n’ont pas été testés en direct ; le workflow de la leçon 08 a été exécuté avec des agents de test locaux.
- Aucun paramètre de projet ni identifiant actif n’a été ajouté, et les fichiers de traduction n’ont pas été modifiés.

## [Publié] — 2026-12-02

### Ajouté

- **Présentation des types d’agents Microsoft** dans [la leçon 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) : tableaux comparatifs des agents déclaratifs et à moteur personnalisé Microsoft 365 Copilot, des agents de prompt, vocaux basés sur un prompt et hébergés de Microsoft Foundry ; instructions sur l’environnement d’exécution de Microsoft Copilot harness (préversion) ; guide de sélection et trois questions de vérification des connaissances.
- **Liens croisés** depuis [la leçon 01](./01-intro-to-ai-agents/README.md), [la leçon 14](./14-microsoft-agent-framework/README.md) et [la leçon 16](./16-deploying-scalable-agents/README.md), ainsi que des liens vers l’ingénierie du contexte et la mémoire dans les leçons 12 et 13.

### Modifié

- **Les instructions sur les services de la leçon 02** utilisent désormais Microsoft Foundry Agent Service (anciennement Azure AI Agent Service), suppriment l’affirmation générale concernant la préversion publique, distinguent la pile V2 du cours des exemples hérités du SDK thread/run et renvoient vers la documentation actuelle.
- **Les instructions d’hébergement de la leçon 16** distinguent désormais la gestion de l’orchestration dans un agent hébergé de l’orchestration gérée par Foundry dans un agent de prompt. La préversion de Microsoft Copilot harness n’est pas recommandée pour les charges de travail en production.
- **Les corrections fondées sur les sources actuelles** incluent Work IQ Dev Tools comme parcours recommandé en pro-code pour les scénarios d’agents déclaratifs Microsoft 365 pris en charge, ainsi que la possibilité, dans Copilot Studio, de créer un agent reposant sur un harnais à partir d’un agent à harnais standard.

### Notes et limites connues

- Les workflows déclaratifs Foundry (préversion) ont été retirés le **1 décembre 2026** ; la présentation renvoie vers l’orchestration basée sur le code de Microsoft Agent Framework et les instructions de migration.
- Sources vérifiées le **2 décembre 2026**. Les exemples de code, les blocs-notes, les dépendances et l’intégration continue n’ont pas changé. Les traductions et les images traduites seront confiées à Co-op Translator après la fusion.

## [Publié] — 2026-07-14

Cette version fait passer le cours de deux modèles récemment déclarés obsolètes, migre les blocs-notes restants des leçons vers l’API stable de Microsoft Agent Framework et valide les blocs-notes Python par rapport à un déploiement Microsoft Foundry actif.

### Modifié

- **Abandon des modèles obsolètes (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** `gpt-4.1` et `gpt-4.1-mini` sont désormais obsolètes (date de retrait annoncée : **14 octobre 2026**). Toutes les références du cours (documents, `.env.example`, blocs-notes et exemples Python/.NET) ont été remplacées par `gpt-5-mini`, qui n’est pas obsolète. L’exemple de routage des modèles de la leçon 16 conserve un contraste entre petit et grand modèle avec `gpt-5-nano` (petit) et `gpt-5-mini` (grand). Les fichiers tiers intégrés ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), le texte historique de GitHub Models et les notes sur les capacités de la compétence `azure-openai-to-responses` ont été volontairement laissés inchangés.
- **Migration du bloc-notes de transfert de la leçon 14 vers l’API stable.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) utilise désormais `agent_framework.orchestrations.HandoffBuilder` avec `.with_start_agent(...)`, la diffusion en continu basée sur `HandoffAgentUserRequest.create_response(...)` et `event.type`, ainsi que `FoundryChatClient` (en remplacement des symboles `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` supprimés avant la version 1.0).
- **Migration du bloc-notes avec intervention humaine de la leçon 14 vers l’API stable.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) met désormais en pause via `ctx.request_info(...)` + `@response_handler` (en remplacement des éléments `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse` supprimés), construit avec `WorkflowBuilder(start_executor=..., output_executors=[...])`, gère la sortie structurée via `default_options={"response_format": ...}` et utilise une réponse scriptée pour exécuter le bloc-notes sans surveillance (sans `input()` bloquant).
- **Configuration de l’environnement** ([.env.example](../../.env.example)) : les noms des déploiements de modèles ont été remplacés par `gpt-5-mini` ; ajout de `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (routage de la leçon 16) et de `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, qui manquait auparavant (browser-use de la leçon 15).
- **Dépendances** ([requirements.txt](../../requirements.txt)) : épinglage de `agent-framework`, `agent-framework-foundry` et `agent-framework-openai` sur `~=1.10.0` pour obtenir un ensemble cohérent et validé (la version 1.11.0 introduit des modifications expérimentales non rétrocompatibles des interfaces utilisées dans ces leçons).

### Notes et limites connues

- **Validation effectuée avec Microsoft Foundry en direct.** Les blocs-notes Python ont été exécutés sans interface avec `nbconvert` sur un projet Microsoft Foundry utilisant `gpt-5-mini` (et `gpt-5-nano` pour le routage de la leçon 16). Déployez des modèles équivalents non obsolètes dans votre propre projet ; les blocs-notes lisent le nom du déploiement depuis `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Certaines leçons nécessitent toujours des ressources supplémentaires.** La leçon 05 nécessite Azure AI Search ; le workflow de mise à la terre Bing de la leçon 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) nécessite une connexion Bing et les outils hébergés de Microsoft Foundry Agent Service ; la leçon 13 (Cognee) et la leçon 17 (Foundry Local) nécessitent leurs propres environnements d’exécution.

## [Publié] — 2026-07-13

Cette version ajoute deux nouvelles leçons qui complètent le parcours de déploiement — en passant à l’échelle des agents avec Microsoft Foundry et en les réduisant à un seul poste de travail — ainsi qu’un pipeline de tests de fumée, une navigation de cours actualisée, de nouvelles compétences pour les apprenants et une identité visuelle mise à jour.

### Ajouté

- **Leçon 16 — Déploiement d’agents évolutifs avec Microsoft Foundry.** Nouvelle leçon [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) et nouveau bloc-notes exécutable [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) pour créer un agent de support client de production (outils, RAG, mémoire, routage des modèles, mise en cache des réponses, approbation humaine, étape d’évaluation et traçage OpenTelemetry), avec des diagrammes Mermaid de développement/déploiement/exécution, une vérification des connaissances, un devoir et un défi.
- **Leçon 17 — Création d’agents d’IA locaux avec Foundry Local et Qwen.** Nouvelle leçon [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) et nouveau bloc-notes [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) pour créer un assistant technique entièrement exécuté sur l’appareil (appel de fonctions Qwen via Foundry Local, outils de fichiers isolés, RAG local avec Chroma, MCP local facultatif), avec des diagrammes pour le mode local uniquement / RAG local / appel d’outils, une vérification des connaissances, un devoir et un défi.
- **Pipeline de tests de fumée.** Nouveau workflow [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) et catalogues par leçon sous [tests/](./tests/README.md) pour les agents déployables des leçons 01, 04, 05 et 16, avec un README d’index associant chaque catalogue à sa leçon et au nom de l’agent hébergé. La leçon 16 comporte une nouvelle section « Validation d’un agent déployé avec des tests de fumée » ; les leçons 01/04/05 comportent un lien facultatif vers les tests de fumée.
- **Compétences pour les apprenants.** Nouvelles compétences d’agent sous `.agents/skills/` : [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (regroupant les instructions des leçons 16 et 17) et [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (comment valider les exemples de blocs-notes avec une configuration Microsoft Foundry / Azure OpenAI en direct).
- **Exécuteur de validation des blocs-notes.** Nouveau [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) qui exécute sans interface chaque bloc-notes Python avec `nbconvert` et affiche une matrice de RÉUSSITE/ÉCHEC (ainsi que `results.json`). Il détecte automatiquement la racine du dépôt et Python, exclut par défaut les blocs-notes hors cours (`.venv`, `site-packages`, `translations`, les ressources des modèles de compétence) et les blocs-notes `.NET`, et prend en charge `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet` et `-Python`.
- **Navigation dans le cours.** Ajout de liens vers la leçon précédente/suivante pour les leçons 11 à 15 (qui en étaient dépourvues) afin d’enchaîner l’ensemble du cours de 00 à 18 dans les deux sens.
- **Nouvelles vignettes.** Vignettes des leçons 16 et 17, ainsi qu’une image sociale du dépôt actualisée [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (qui annonce désormais les deux nouvelles leçons et l’URL `aka.ms/ai-agents-beginners`).
- **Dépendances** ([requirements.txt](../../requirements.txt)) : ajout de `foundry-local-sdk` et `chromadb` pour la leçon 17.

### Modifié

- **Tableau des leçons du [README.md](./README.md) principal** : les leçons 16 et 17 renvoient désormais vers leur contenu (auparavant « Bientôt disponible ») ; image du dépôt mise à jour vers `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)** : ajout des leçons 16 et 17 au guide détaillé des leçons et aux parcours d’apprentissage, ainsi que d’une section « Validation des agents déployés avec des tests de fumée ».
- **[AGENTS.md](./AGENTS.md)** : mise à jour du nombre/de la description des leçons (00–18), ajout d’une section de validation par tests de fumée et d’exemples de nommage des exemples des leçons 16 et 17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)** : « Leçon précédente » renvoie désormais à la leçon 17 (auparavant la leçon 15), ce qui complète la chaîne.
- **Références de modèles standardisées sur des modèles non obsolètes.** Remplacement de toutes les références `gpt-4o` / `gpt-4o-mini` dans le cours (documentation, `.env.example`, notebooks et exemples Python/.NET) par `gpt-4.1-mini` — `gpt-4o` (toutes les versions) sera retiré en 2026. L’exemple de routage de modèles de la leçon 16 conserve un contraste petit/grand avec `gpt-4.1-mini` (petit) et `gpt-4.1` (grand). Les notebooks Python sélectionnent désormais le modèle à partir de variables d’environnement (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) au lieu de coder en dur un nom de modèle.

### Remarques et limitations connues

- **Autorisation des tests de fumée.** Configurez les secrets Azure OIDC (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) et attribuez l’identité de charge de travail **Foundry Agent Consumer** à chaque agent cible, ou au niveau du projet si vous testez plusieurs agents. L’identité du workflow n’a pas besoin du rôle **Foundry User** du développeur. Consultez [tests/README.md](./tests/README.md).
- **La leçon 17 est uniquement locale.** Elle ne dispose pas de point de terminaison Foundry Responses ; l’action de test de fumée ne s’applique donc pas. Validez-la en exécutant le notebook sur votre poste de travail.

## [Publié] — 2026-07-06

Cette version migre le cours vers l’**API Azure OpenAI Responses**, standardise les noms de produits sur **Microsoft Foundry** et le **Microsoft Agent Framework (MAF)**, abandonne GitHub Models, met à jour les versions des SDK et ajoute du nouveau contenu sur les modèles locaux et l’hébergement d’autres frameworks sur Foundry.

### Ajouts

- **Compétence de migration** — Installation de l’Agent Skill [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) (depuis [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) dans `.agents/skills/`, avec ses références et son script d’analyse.
- **Foundry Local (exécuter des modèles sur l’appareil)** — Nouvelle section « Fournisseur alternatif : Foundry Local » dans [00-course-setup/README.md](./00-course-setup/README.md), couvrant l’installation (`winget` / `brew`), `foundry model run`, le `foundry-local-sdk` et le raccordement de `FoundryLocalManager` au Microsoft Agent Framework via `OpenAIChatClient`.
- **Hébergement d’agents LangChain / LangGraph sur Microsoft Foundry** — Nouvelle section dans [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md), ainsi qu’un exemple exécutable [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) utilisant `langchain-azure-ai[hosting]` et `ResponsesHostServer` (le protocole `/responses`), fondé sur [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Nouvelle section « Exemple concret : Microsoft Project Opal » dans [15-browser-use/README.md](./15-browser-use/README.md), présentant Opal comme un agent d’utilisation de l’ordinateur en entreprise et faisant le lien avec les concepts du cours (intervention humaine, confiance/sécurité, planification, compétences).
- **Deuxième exemple Python de la leçon 02** — Ajout de [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (voir « Modifications » — migré depuis l’ancien notebook Semantic Kernel) et ajout d’un lien vers celui-ci dans le README de la leçon.
- Ajout de la section **Modèles et fournisseurs** à [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Modifications

- **Chat Completions → API Responses (Python).** Les exemples qui appelaient directement le modèle ont été migrés de Chat Completions vers l’API Responses (`client.responses.create(input=..., store=False)`, `resp.output_text`), en utilisant le client `OpenAI` avec le point de terminaison stable Azure OpenAI `/openai/v1/` (sans `api_version`). Exemples concernés :
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — le guide complet sur l’appel de fonctions (schéma d’outil aplati au format Responses, résultats d’outil renvoyés sous forme de `function_call_output`, `max_output_tokens`, etc.).
- **GitHub Models → Azure OpenAI.** GitHub Models est obsolète (son retrait est prévu en **juillet 2026**) et ne prend pas en charge l’API Responses. Tous les chemins de code GitHub Models ont été convertis vers Azure OpenAI / Microsoft Foundry dans les exemples Python et .NET :
  - Python : notebooks de workflow de la leçon 08 (`01`–`03`), leçon 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET : `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + documentation associée `.md`, et les notebooks de workflow dotNET de la leçon 08/`.md` (`01`–`03`) utilisent désormais `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` avec `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** L’ancien `02-semantic-kernel.ipynb` a été réécrit pour utiliser le Microsoft Agent Framework avec Azure OpenAI (API Responses) et renommé en `02-python-agent-framework-azure-openai.ipynb`.
- **Standardisation sur `FoundryChatClient` + `as_agent`.** Les README et le code des notebooks faisant référence à `AzureAIProjectAgentProvider` ont été harmonisés avec le modèle canonique utilisé dans la leçon 01 et les propres exemples du framework : `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` avec `provider.as_agent(...)`. Mise à jour dans les README et notebooks des leçons 02 à 14 (p. ex., mémoire de la leçon 13, tous les notebooks de la leçon 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Noms des produits.** Renommage dans l’ensemble du contenu anglais :
  - « Azure AI Foundry » / « Azure AI Studio » → **Microsoft Foundry**
  - « Azure AI Agent Service » → **Microsoft Foundry Agent Service**
  - (Inchangés : « Azure OpenAI », « Azure AI Search », « Azure AI Inference » et les noms des variables d’environnement.)
- **Dépendances** ([requirements.txt](../../requirements.txt)) :
  - Versions verrouillées de `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Version verrouillée de `openai>=1.108.1` (version minimale pour l’API Responses).
  - Suppression de `azure-ai-inference` (utilisé uniquement par les exemples GitHub Models migrés).
- **Configuration de l’environnement** ([.env.example](../../.env.example)) : suppression des variables GitHub Models (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`) ; ajout de `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT` et de `AZURE_OPENAI_API_KEY` en option ; mise à jour des noms pour Microsoft Foundry.
- **Documentation** — Mise à jour de [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md) et [STUDY_GUIDE.md](./STUDY_GUIDE.md) concernant les éléments ci-dessus (variables d’environnement de configuration, extrait de vérification, conseils sur les fournisseurs, noms).

### Suppressions

- Suppression des étapes d’intégration à GitHub Models et des variables d’environnement correspondantes de la documentation de configuration (remplacées par Azure OpenAI / Microsoft Foundry).

### Sécurité / Confidentialité (nettoyage avant partage public)

- Effacement des résultats d’exécution des notebooks Jupyter qui exposaient un véritable **ID d’abonnement Azure**, des noms de groupes de ressources / ressources, un ID de connexion Bing, ainsi que des **chemins de fichiers locaux et noms d’utilisateur** de développeurs, dans :
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Vérification qu’aucune clé d’API, aucun jeton, aucun ID d’abonnement ni aucun chemin personnel ne subsiste dans le contenu anglais suivi par le contrôle de version (les références `GITHUB_TOKEN` restantes sont le jeton GitHub Actions dans les workflows et le PAT du serveur GitHub MCP dans la configuration de la leçon 11 — ces deux éléments sont légitimes et sans rapport avec GitHub Models).

### Remarques et limitations connues

- **Non exécuté/compilé.** Il s’agit d’exemples pédagogiques mis à jour pour garantir l’exactitude des API et des noms ; ils n’ont pas été exécutés avec des ressources Azure actives et les exemples .NET n’ont pas été compilés dans cet environnement. Validez-les avec votre propre déploiement Microsoft Foundry / Azure OpenAI.
- **Le déploiement de modèle doit prendre en charge l’API Responses.** Utilisez un déploiement tel que `gpt-4.1-mini`, `gpt-4.1` ou un modèle `gpt-5.x`. Les modèles plus anciens prennent en charge les fonctionnalités de base de Responses, mais pas toutes les fonctionnalités.
- **Version du framework d’agents.** Les exemples ciblent la dernière version de MAF (`>=1.10.0`). L’appel canonique de création d’agent est `client.as_agent(...)` ; les API ont été vérifiées par rapport à la documentation publiée du framework et à une version installée. Si vous verrouillez une autre version, vérifiez la disponibilité des méthodes (`as_agent` ou `create_agent`).
- **Le notebook de workflow 04 de la leçon 08** conserve volontairement `AzureAIAgentClient` (issu de `agent-framework-azure-ai`), car il utilise les outils hébergés de Microsoft Foundry Agent Service (ancrage Bing, interpréteur de code) ; il est déjà basé sur Responses.
- **Déploiement .NET par défaut.** Deux exemples de workflow dotNET de la leçon 08 codés auparavant en dur avec un modèle spécifique utilisent désormais par défaut `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Si un exemple s’appuie sur une entrée multimodale/visuelle, définissez `AZURE_OPENAI_DEPLOYMENT` sur un modèle adapté.
- **Foundry Local** expose un point de terminaison **Chat Completions** compatible avec OpenAI et est destiné au développement local ; utilisez Azure OpenAI / Microsoft Foundry pour bénéficier de l’ensemble des fonctionnalités de l’API Responses.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->