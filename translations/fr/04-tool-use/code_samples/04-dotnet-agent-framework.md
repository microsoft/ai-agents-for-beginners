# 🛠️ Utilisation avancée des outils avec Microsoft Foundry (API Responses) (.NET)

## 📋 Objectifs d'apprentissage

Ce notebook présente des modèles d’intégration d’outils de niveau entreprise à l’aide de Microsoft Agent Framework dans .NET avec Microsoft Foundry (Responses API). Vous apprendrez à créer des agents sophistiqués dotés de plusieurs outils spécialisés, en tirant parti du typage fort de C# et des fonctionnalités d’entreprise de .NET.

### Capacités avancées des outils que vous maîtriserez

- 🔧 **Architecture Multi-Outils** : Construction d’agents avec plusieurs capacités spécialisées
- 🎯 **Exécution d’Outils Typée** : Exploiter la validation à la compilation de C#
- 📊 **Modèles d'Outils Entreprise** : Conception d’outils prêts pour la production et gestion des erreurs
- 🔗 **Composition d’Outils** : Combinaison d’outils pour des flux métier complexes

## 🎯 Avantages de l’Architecture d’Outils .NET

### Fonctionnalités d’Outils Entreprise

- **Validation à la Compilation** : Le typage fort garantit la justesse des paramètres d’outils
- **Injection de Dépendances** : Intégration du conteneur IoC pour la gestion des outils
- **Modèles Async/Await** : Exécution non bloquante des outils avec gestion appropriée des ressources
- **Journalisation Structurée** : Intégration native de la journalisation pour le suivi d’exécution des outils

### Modèles Prêts pour la Production

- **Gestion des Exceptions** : Gestion complète des erreurs avec exceptions typées
- **Gestion des Ressources** : Modèles de disposition correcte et gestion de la mémoire
- **Suivi des Performances** : Métriques intégrées et compteurs de performance
- **Gestion de Configuration** : Configuration typée avec validation

## 🔧 Architecture Technique

### Composants principaux des outils .NET

- **Microsoft.Extensions.AI** : Couche d’abstraction unifiée des outils
- **Microsoft.Agents.AI** : Orchestration des outils de niveau entreprise
- **Microsoft Foundry (Responses API)** : Client API haute performance avec mise en pool des connexions

### Pipeline d’Exécution des Outils

```mermaid
graph LR
    A[Requête Utilisateur] --> B[Analyse de l'Agent]
    B --> C[Sélection de l'Outil]
    C --> D[Validation du Type]
    B --> E[Liaison des Paramètres]
    E --> F[Exécution de l'Outil]
    C --> F
    F --> G[Traitement du Résultat]
    D --> G
    G --> H[Réponse]
```

## 🛠️ Catégories et Modèles d’Outils

### 1. **Outils de Traitement des Données**

- **Validation d’Entrée** : Typage fort avec annotations de données
- **Opérations de Transformation** : Conversion et formatage de données typé
- **Logique Métier** : Outils de calcul et d’analyse spécifiques au domaine
- **Formatage de Sortie** : Génération de réponses structurées

### 2. **Outils d’Intégration**

- **Connecteurs API** : Intégration de services RESTful avec HttpClient
- **Outils de Base de Données** : Intégration Entity Framework pour accès aux données
- **Opérations sur Fichiers** : Opérations sécurisées sur le système de fichiers avec validation
- **Services Externes** : Modèles d’intégration de services tiers

### 3. **Outils Utilitaires**

- **Traitement de Texte** : Utilitaires de manipulation et formatage de chaînes
- **Opérations Date/Heure** : Calculs date/heure sensibles à la culture
- **Outils Mathématiques** : Calculs de précision et opérations statistiques
- **Outils de Validation** : Validation des règles métier et vérification de données

Prêt à créer des agents de qualité entreprise avec des capacités d’outils puissantes et typées en .NET ? Architecturons des solutions professionnelles ! 🏢⚡

## 🚀 Démarrage

Les agents de cet exemple s’exécutent dans le processus. Ils appellent l’API Responses du projet pour l’inférence du modèle ; ils ne sont pas des versions d’agents enregistrées dans Foundry. Les versions verrouillées des packages SDK marquent certains types Responses et d’outils comme expérimentaux ; les exemples activent explicitement ces diagnostics.

### Prérequis

- [SDK .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0) ou version ultérieure
- Un [abonnement Azure](https://azure.microsoft.com/free/) avec un projet Microsoft Foundry et un déploiement de modèle compatible avec Responses
- L’[interface de ligne de commande Azure](https://learn.microsoft.com/cli/azure/install-azure-cli) — connectez-vous avec `az login`

### Variables d’Environnement Requises

```bash
# zsh/bash
export AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
export AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

```powershell
# PowerShell
$env:AZURE_AI_PROJECT_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>"
$env:AZURE_AI_MODEL_DEPLOYMENT_NAME = "<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

### Exemple de Code

Pour exécuter l’exemple de code,

```bash
# zsh/bash
chmod +x ./04-dotnet-agent-framework.cs
./04-dotnet-agent-framework.cs
```

Ou en utilisant la CLI dotnet :

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

Voir [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs) pour le code complet.



---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->