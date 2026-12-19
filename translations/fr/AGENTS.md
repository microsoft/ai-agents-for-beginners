# AGENTS.md

## Présentation du projet

Ce dépôt contient « AI Agents for Beginners », un cours pédagogique complet qui enseigne tout ce qu’il faut savoir pour créer des agents IA. Le cours comprend 18 leçons (numérotées de 00 à 18) qui couvrent les principes fondamentaux, les modèles de conception, les frameworks, le déploiement en production, les agents locaux/sur appareil et la sécurité des agents IA.

**Technologies clés:**
- Python 3.12+
- Notebooks Jupyter pour l’apprentissage interactif
- Frameworks d’IA : Microsoft Agent Framework (MAF)
- Plateforme cloud : Microsoft Foundry et Microsoft Foundry Agent Service

**Architecture:**
- Structure basée sur des leçons (Répertoires 00-18)
- Chaque leçon contient : de la documentation README, des exemples de code (des notebooks Jupyter)et des images
- Prise en charge de plusieurs langues via un système de traduction automatisé
- Notebooks Python dans les différentes leçons, utilisant principalement Microsoft Agent Framework pour les exemples cloud, avec des exceptions propres à certains fournisseurs et environnements d’exécution locaux

## Commandes de configuration

### Prérequis
- Python 3.12 ou version ultérieure
- Abonnement Azure (pour Microsoft Foundry)
- Azure CLI installé et authentifié (`az login`)

### Configuration initiale

1. **Cloner ou dupliquer le dépôt:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Créer et activer un environnement virtuel Python:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Installer les dépendances:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configurer les variables d’environnement:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### Variables d’environnement requises

Pour **Microsoft Foundry** (requises):
- `AZURE_AI_PROJECT_ENDPOINT` - Point de terminaison du projet Microsoft Foundry
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - Nom du déploiement du modèle (par ex., gpt-5-mini)

Pour l’intégration de recherche **facultative de la leçon 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) - Point de terminaison du service
- `AZURE_SEARCH_API_KEY` - Clé de requête pour un index existant. Le notebook Python de la leçon 05 utilise des données en mémoire.

Authentification : exécutez `az login` avant de lancer les notebooks (utilise `AzureCliCredential`).

## Flux de développement

### Exécution des notebooks Jupyter

Chaque leçon contient plusieurs notebooks Jupyter pour différents frameworks :

1. **Lancer Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Accéder au répertoire d’une leçon** (par ex., `01-intro-to-ai-agents/code_samples/`)

3. **Ouvrir et exécuter les notebooks:**
   - `*-python-agent-framework.ipynb` - Utilisation de Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` - Utilisation de Microsoft Agent Framework (.NET)

### Utilisation de Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- Nécessite un abonnement Azure
- Utilise `FoundryChatClient` pour l’API Responses du projet ; `as_agent()` crée un agent en processus, et non une ressource dans le portail.
- Prêt pour la production, avec observabilité intégrée
- Modèle de fichier : `*-python-agent-framework.ipynb`

## Instructions de test

Il s’agit d’un dépôt pédagogique contenant des exemples de code plutôt que du code de production assorti de tests automatisés. Pour vérifier votre configuration et vos modifications :

### Tests manuels

1. **Tester l’environnement Python:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **Tester l’exécution des notebooks:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **Vérifier les variables d’environnement:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Exécution de notebooks individuels

Ouvrez les notebooks dans Jupyter et exécutez les cellules séquentiellement. Chaque notebook est autonome et comprend :
- Instructions d’importation
- Chargement de la configuration
- Exemples d’implémentations d’agents
- Résultats attendus dans les cellules Markdown

### Tests rapides des agents déployés

Pour les leçons où un agent est déployé en tant qu’agent hébergé sur Microsoft Foundry (01, 04, 05, 16), le dépôt fournit des catalogues de tests rapides dans `tests/` qui sont exécutés par le `.github/workflows/smoke-test.yml` workflow via l’ [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) . Il s’agit d’un contrôle léger après le déploiement : (l’agent est-il joignable et respecte-t-il les attentes de base des invites ?), en complément du pipeline d’évaluation des leçons 10 et 16. Voir [le/README.md](./tests/README.md) pour connaître la correspondance entre les catalogues, les leçons et les agents. La leçon 17 s’exécute localement avec Foundry Local et ne dispose pas de point de terminaison hébergé ; elle est donc validée en exécutant directement son notebook.

## Style de code

### Conventions Python

- **Version de Python**: 3.12+
- **Style de code**: Respecter les conventions standard de Python PEP 8
- **Notebooks**: Utiliser des cellules Markdown claires pour expliquer les concepts
- **Imports**: Regrouper les imports de la bibliothèque standard, des bibliothèques tierces et des modules locaux

### Conventions relatives aux notebooks Jupyter

- Inclure des cellules Markdown descriptives avant les cellules de code
- Ajouter des exemples de sortie dans les notebooks à titre de référence
- Utiliser des noms de variables explicites correspondant aux concepts des leçons
- Conserver un ordre d’exécution linéaire pour les notebooks (cellule 1 → 2 → 3...)

### Organisation des fichiers

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## Génération et déploiement

### Génération de la documentation

Ce dépôt utilise Markdown pour la documentation :
- Fichiers README.md dans le répertoire de chaque leçon
- README.md principal à la racine du dépôt
- Système de traduction automatisé via GitHub Actions

### CI/pipeline de CD

Situé dans `.github/workflows/`:

1. **co-op-translator.yml** - Traduction automatique dans plus de 50 langues
2. **welcome-issue.yml** - Accueille les personnes qui créent de nouvelles issues
3. **welcome-pr.yml** - Accueille les personnes qui contribuent à de nouvelles pull requests

### Déploiement

Il s’agit d’un dépôt pédagogique : aucun processus de déploiement n’est prévu. Les utilisateurs peuvent :
1. Dupliquer ou cloner le dépôt
2. Exécuter les notebooks localement ou dans GitHub Codespaces
3. Apprendre en modifiant les exemples et en faisant des essais

## Directives relatives aux pull requests

### Avant de soumettre

1. **Tester vos modifications:**
   - Exécuter intégralement les notebooks concernés
   - Vérifier que toutes les cellules s’exécutent sans erreur
   - Vérifier que les résultats sont appropriés

2. **Mises à jour de la documentation:**
   - Mettre à jour README.md si vous ajoutez de nouveaux concepts
   - Ajouter des commentaires dans les notebooks pour le code complexe
   - Veiller à ce que les cellules Markdown expliquent leur objectif

3. **Modifications de fichiers:**
   - Éviter de valider les fichiers `.env` de (Utiliser `.env.example`)
   - Ne pas valider les `venv/` ni les `__pycache__/` répertoires
   - Conserver les sorties des notebooks lorsqu’elles illustrent des concepts
   - Supprimer les fichiers temporaires et les notebooks de sauvegarde (`*-backup.ipynb`)

### Format du titre de la PR

Utiliser des titres explicites :
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Vérifications requises

- Les notebooks doivent s’exécuter sans erreur
- Les fichiers README doivent être clairs et exacts
- Respecter les modèles de code existants dans le dépôt
- Assurer la cohérence avec les autres leçons

## Remarques supplémentaires

### Problèmes fréquents

1. **Incompatibilité de version de Python:**
   - Veiller à utiliser Python 3.12 ou une version ultérieure
   - Certains packages peuvent ne pas fonctionner avec des versions plus anciennes
   - Utiliser `python3 -m venv` pour spécifier explicitement la version de Python

2. **Variables d’environnement:**
   - Toujours créer `.env` à partir de `.env.example`
   - Ne pas valider le fichier `.env` dans le dépôt (il se trouve dans `.gitignore`)
   - Se connecter avec `az login` pour l’authentification Entra ID sans clé

3. **Conflits entre packages:**
   - Utiliser un nouvel environnement virtuel
   - Installer à partir de `requirements.txt` plutôt que d’installer les packages individuellement
   - Certains notebooks peuvent nécessiter des packages supplémentaires mentionnés dans leurs cellules Markdown

4. **Services Azure:**
   - Les services Azure AI nécessitent un abonnement actif
   - Certaines fonctionnalités sont propres à certaines régions
   - Vérifier que le déploiement de votre modèle Azure OpenAI prend en charge l’API Responses

### Parcours d’apprentissage

Progression recommandée dans les leçons :
1. **00-course-setup** - Commencer ici pour configurer l’environnement
2. **01-intro-to-ai-agents** - Comprendre les principes fondamentaux des agents IA
3. **02-explore-agentic-frameworks** - Découvrir différents frameworks
4. **03-agentic-design-patterns** - Modèles de conception fondamentaux
5. Poursuivre séquentiellement les leçons numérotées

### Choix du framework

Choisir le framework et l’environnement d’exécution en fonction de vos objectifs :
- **La plupart des exemples Python dans le cloud**: Microsoft Agent Framework (MAF) avec `FoundryChatClient`; `as_agent()` crée un agent en processus.
- **Exceptions**: Certains exemples appellent directement Azure OpenAI, et la leçon 17 utilise Foundry Local. Consultez le README de la leçon pour connaître ses prérequis.
- **Les agents d’invite côté serveur** nécessitent un appel explicite de création de version d’agent. L’hébergement du code du framework constitue une étape de déploiement distincte ; voir les leçons 02 et 16.

### Obtenir de l’aide

- Rejoindre le [Discord de la communauté Microsoft Foundry](https://aka.ms/ai-agents/discord)
- Consulter les fichiers README des leçons pour obtenir des conseils spécifiques
- Consulter le [README.md](./README.md) principal pour une présentation du cours
- Consulter [Configuration du cours](./00-course-setup/README.md) pour obtenir des instructions de configuration détaillées

### Contribuer

Il s’agit d’un projet pédagogique ouvert. Les contributions sont les bienvenues :
- Améliorer les exemples de code
- Corriger les fautes de frappe ou les erreurs
- Ajouter des commentaires explicatifs
- Proposer de nouveaux sujets de leçon
- Traduire dans d’autres langues

Voir les [issues GitHub](https://github.com/microsoft/ai-agents-for-beginners/issues) pour connaître les besoins actuels.

## Contexte propre au projet

### Prise en charge de plusieurs langues

Ce dépôt utilise un système de traduction automatisé :
- Plus de 50 langues prises en charge
- Traductions dans les répertoires `/translations/<lang-code>/` dédiés
- Le workflow GitHub Actions gère les mises à jour des traductions
- Les fichiers sources sont en anglais à la racine du dépôt

### Structure des leçons

Chaque leçon suit une structure cohérente :
1. Vignette vidéo avec lien
2. Contenu écrit de la leçon (README.md)
3. Exemples de code dans plusieurs frameworks
4. Objectifs d’apprentissage et prérequis
5. Liens vers des ressources d’apprentissage supplémentaires

### Nommage des exemples de code

Format : `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - Leçon 1, MAF Python
- `14-sequential.ipynb` - Leçon 14, modèles avancés de MAF
- `16-python-agent-framework.ipynb` - Leçon 16, agent de support client en production
- `17-local-agent-foundry-local.ipynb` - Leçon 17, agent local avec Foundry Local + Qwen

### Répertoires spéciaux

- `translated_images/` - Images localisées pour les traductions
- `images/` - Images originales du contenu anglais
- `.devcontainer/` - Configuration du conteneur de développement VS Code
- `.github/` - Workflows et modèles GitHub Actions

### Dépendances

Packages clés de `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework et intégrations du cours
- `azure-ai-projects` - Projets Microsoft Foundry et versions d’agents
- `azure-identity` - Authentification Azure (AzureCliCredential)
- `azure-search-documents` - Intégration Azure AI Search
- `mcp[cli]` - Prise en charge du Model Context Protocol

Les clients A2A distants facultatifs utilisent `agent-framework-a2a` et `a2a-sdk`, épinglés séparément dans `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->