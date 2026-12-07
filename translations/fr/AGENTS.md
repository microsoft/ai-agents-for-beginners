# AGENTS.md

## Présentation du projet

Ce dépôt contient « AI Agents for Beginners », un cours pédagogique complet qui enseigne tout ce qu’il faut savoir pour créer des agents IA. Le cours comprend 18 leçons (numérotées de 00 à 18) qui couvrent les fondamentaux, les modèles de conception, les frameworks, le déploiement en production, les agents locaux/sur l’appareil et la sécurité des agents IA.

**Technologies clés:**
- Python 3.12+
- Notebooks Jupyter pour un apprentissage interactif
- Frameworks d’IA : Microsoft Agent Framework (MAF)
- Plateforme cloud : Microsoft Foundry et Microsoft Foundry Agent Service

**Architecture:**
- Structure par leçons (Répertoires 00-18)
- Chaque leçon comprend : documentation README, exemples de code (notebooks Jupyter), ainsi que des images
- Prise en charge de plusieurs langues grâce à un système de traduction automatisé
- Notebooks Python répartis dans les leçons, utilisant principalement Microsoft Agent Framework pour les exemples cloud, avec des exceptions propres à certains fournisseurs et aux environnements d’exécution locaux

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

Pour **Microsoft Foundry** (Requis):
- `AZURE_AI_PROJECT_ENDPOINT` - Point de terminaison du projet Microsoft Foundry
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - Nom du déploiement du modèle (par exemple, gpt-5-mini)

Pour l’intégration de recherche **facultative de la leçon 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) - Point de terminaison du service
- `AZURE_SEARCH_API_KEY` - Clé de requête pour un index existant. Le notebook Python de la leçon 05 utilise des données en mémoire.

Authentification : exécutez `az login` avant de lancer les notebooks (utilise `AzureCliCredential`).

## Flux de travail de développement

### Exécution des notebooks Jupyter

Chaque leçon comprend plusieurs notebooks Jupyter pour différents frameworks :

1. **Démarrer Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Accéder au répertoire d’une leçon** (par exemple, `01-intro-to-ai-agents/code_samples/`)

3. **Ouvrir et exécuter les notebooks:**
   - `*-python-agent-framework.ipynb` - Avec Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` - Avec Microsoft Agent Framework (.NET)

### Utiliser Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- Nécessite un abonnement Azure
- Utilise `FoundryChatClient` pour l’API Responses du projet ; `as_agent()` crée un agent dans le processus, et non une ressource du portail.
- Prêt pour la production, avec observabilité intégrée
- Modèle de fichier : `*-python-agent-framework.ipynb`

## Instructions de test

Il s’agit d’un dépôt pédagogique contenant des exemples de code, et non d’un projet de production doté de tests automatisés. Pour vérifier votre configuration et vos modifications :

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

### Exécuter des notebooks individuels

Ouvrez les notebooks dans Jupyter et exécutez les cellules dans l’ordre. Chaque notebook est autonome et comprend :
- Instructions d’importation
- Chargement de la configuration
- Exemples d’implémentations d’agents
- Résultats attendus dans les cellules Markdown

### Tester rapidement les agents déployés

Pour les leçons où un agent est déployé en tant qu’agent hébergé par Microsoft Foundry (01, 04, 05, 16), le dépôt inclut des catalogues de tests rapides dans `tests/` qui sont exécutés par le `.github/workflows/smoke-test.yml` workflow via l’action [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) . Il s’agit d’un contrôle léger après le déploiement (pour vérifier si l’agent est accessible et respecte les attentes de base des prompts ?), en complément du pipeline d’évaluation des leçons 10 et 16. Voir [tests/README.md](./tests/README.md) pour découvrir la correspondance entre les catalogues, les leçons et les agents. La leçon 17 s’exécute localement avec Foundry Local et n’a pas de point de terminaison hébergé ; elle est donc validée en exécutant directement son notebook.

## Style de code

### Conventions Python

- **Version de Python**: 3.12+
- **Style de code**: Respecter les conventions Python PEP 8 standard
- **Notebooks**: Utiliser des cellules Markdown claires pour expliquer les concepts
- **Imports**: Regrouper les imports de la bibliothèque standard, des bibliothèques tierces et des bibliothèques locales

### Conventions des notebooks Jupyter

- Inclure des cellules Markdown descriptives avant les cellules de code
- Ajouter des exemples de résultats dans les notebooks comme référence
- Utiliser des noms de variables clairs, correspondant aux concepts de la leçon
- Conserver un ordre d’exécution linéaire dans les notebooks (cellule 1 → 2 → 3...)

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

## Compilation et déploiement

### Création de la documentation

Ce dépôt utilise Markdown pour sa documentation :
- Fichiers README.md dans chaque dossier de leçon
- README.md principal à la racine du dépôt
- Système de traduction automatisé via GitHub Actions

### Pipeline/CI/CD

Situé dans `.github/workflows/`:

1. **co-op-translator.yml** - Traduction automatique dans plus de 50 langues
2. **welcome-issue.yml** - Accueille les personnes qui créent de nouvelles issues
3. **welcome-pr.yml** - Accueille les personnes qui contribuent à de nouvelles pull requests

### Déploiement

Il s’agit d’un dépôt pédagogique : aucun processus de déploiement n’est prévu. Les utilisateurs peuvent :
1. Dupliquer ou cloner le dépôt
2. Exécuter les notebooks localement ou dans GitHub Codespaces
3. Apprendre en modifiant les exemples et en faisant des essais

## Consignes pour les pull requests

### Avant de soumettre

1. **Tester vos modifications:**
   - Exécuter entièrement les notebooks concernés
   - Vérifier que toutes les cellules s’exécutent sans erreur
   - Vérifier que les résultats sont appropriés

2. **Mises à jour de la documentation:**
   - Mettre à jour README.md si vous ajoutez de nouveaux concepts
   - Ajouter des commentaires dans les notebooks pour le code complexe
   - Veiller à ce que les cellules Markdown expliquent leur objectif

3. **Modifications des fichiers:**
   - Évitez de valider dans le dépôt les fichiers `.env` fichiers (utilisez `.env.example`)
   - Ne validez pas dans le dépôt les répertoires `venv/` ni `__pycache__/` répertoires
   - Conservez les résultats des notebooks lorsqu’ils illustrent des concepts
   - Supprimez les fichiers temporaires et les notebooks de sauvegarde (`*-backup.ipynb`)

### Format du titre de la PR

Utilisez des titres descriptifs :
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Vérifications requises

- Les notebooks doivent s’exécuter sans erreur
- Les fichiers README doivent être clairs et exacts
- Respectez les modèles de code existants dans le dépôt
- Assurez la cohérence avec les autres leçons

## Remarques supplémentaires

### Problèmes courants

1. **Incompatibilité de version Python:**
   - Assurez-vous d’utiliser Python 3.12+
   - Certains paquets peuvent ne pas fonctionner avec des versions antérieures
   - Utilisez `python3 -m venv` pour spécifier explicitement la version de Python

2. **Variables d’environnement:**
   - Créez toujours `.env` à partir de `.env.example`
   - Ne validez pas dans le dépôt le fichier `.env` fichier (il se trouve dans `.gitignore`)
   - Connectez-vous avec `az login` pour l’authentification Entra ID sans clé

3. **Conflits entre paquets:**
   - Utilisez un nouvel environnement virtuel
   - Installez les dépendances à partir de `requirements.txt` plutôt que d’installer des paquets individuellement
   - Certains notebooks peuvent nécessiter des paquets supplémentaires mentionnés dans leurs cellules Markdown

4. **Services Azure:**
   - Les services Azure AI nécessitent un abonnement actif
   - Certaines fonctionnalités dépendent de la région
   - Assurez-vous que le déploiement de votre modèle Azure OpenAI prend en charge l’API Responses

### Parcours d’apprentissage

Progression recommandée dans les leçons :
1. **00-course-setup** - Commencez ici pour configurer l’environnement
2. **01-intro-to-ai-agents** - Comprendre les fondamentaux des agents IA
3. **02-explore-agentic-frameworks** - Découvrir différents frameworks
4. **03-agentic-design-patterns** - Modèles de conception fondamentaux
5. Continuez à suivre les leçons numérotées dans l’ordre

### Choix du framework

Choisissez le framework et l’environnement d’exécution en fonction de vos objectifs :
- **La plupart des exemples Python dans le cloud**: Microsoft Agent Framework (MAF) avec `FoundryChatClient`; `as_agent()` crée un agent dans le processus.
- **Exceptions**: Certains exemples appellent directement Azure OpenAI, et la leçon 17 utilise Foundry Local. Consultez le README de la leçon pour connaître ses prérequis.
- **Les agents de prompts côté serveur** nécessitent un appel explicite pour créer une version d’agent. L’hébergement du code du framework constitue une étape de déploiement distincte ; consultez les leçons 02 et 16.

### Obtenir de l’aide

- Rejoignez le [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- Consultez les fichiers README des leçons pour obtenir des conseils spécifiques
- Consultez le fichier [README.md](./README.md) principal pour une présentation du cours
- Consultez [Course Setup](./00-course-setup/README.md) pour obtenir des instructions détaillées de configuration

### Contribuer

Il s’agit d’un projet pédagogique ouvert. Les contributions sont les bienvenues :
- Améliorer les exemples de code
- Corriger les fautes de frappe et les erreurs
- Ajouter des commentaires explicatifs
- Suggérer de nouveaux sujets de leçon
- Traduire dans d’autres langues

Consultez [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) pour connaître les besoins actuels.

## Contexte propre au projet

### Prise en charge de plusieurs langues

Ce dépôt utilise un système de traduction automatisé :
- Plus de 50 langues prises en charge
- Traductions dans les répertoires `/translations/<lang-code>/` répertoires
- Le workflow GitHub Actions gère les mises à jour des traductions
- Les fichiers source en anglais se trouvent à la racine du dépôt

### Structure des leçons

Chaque leçon suit une structure cohérente :
1. Miniature vidéo avec lien
2. Contenu écrit de la leçon (README.md)
3. Exemples de code dans plusieurs frameworks
4. Objectifs d’apprentissage et prérequis
5. Liens vers des ressources pédagogiques supplémentaires

### Nommage des exemples de code

Format : `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - Leçon 1, MAF Python
- `14-sequential.ipynb` - Leçon 14, modèles avancés MAF
- `16-python-agent-framework.ipynb` - Leçon 16, agent de service client en production
- `17-local-agent-foundry-local.ipynb` - Leçon 17, agent local avec Foundry Local + Qwen

### Répertoires spéciaux

- `translated_images/` - Images localisées pour les traductions
- `images/` - Images d’origine pour le contenu en anglais
- `.devcontainer/` - Configuration du conteneur de développement VS Code
- `.github/` - Workflows et modèles GitHub Actions

### Dépendances

Paquets clés de `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework et intégrations du cours
- `azure-ai-projects` - Projets Microsoft Foundry et versions d’agents
- `azure-identity` - Authentification Azure (AzureCliCredential)
- `azure-search-documents` - Intégration d’Azure AI Search
- `mcp[cli]` - Prise en charge du protocole Model Context Protocol

Les clients A2A distants facultatifs utilisent `agent-framework-a2a` et `a2a-sdk`, épinglés séparément dans `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->