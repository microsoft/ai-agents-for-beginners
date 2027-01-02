# 🛠️ Utilisation avancée des outils avec Microsoft Foundry (Responses API) (.NET)

## 📋 Objectifs d’apprentissage

Ce notebook présente des modèles d’intégration d’outils de niveau entreprise à l’aide du Microsoft Agent Framework en .NET avec Microsoft Foundry (Responses API). Vous apprendrez à créer des agents sophistiqués dotés de plusieurs outils spécialisés, en tirant parti de C#pour son typage fort et des fonctionnalités d’entreprise de .NET.

### Fonctionnalités avancées des outils que vous maîtriserez

- 🔧 **Architecture multi-outils**: Créer des agents dotés de plusieurs fonctionnalités spécialisées
- 🎯 **Exécution d’outils avec sécurité des types**: Exploiter C#pour sa validation à la compilation
- 📊 **Modèles d’outils pour l’entreprise**: Conception d’outils et gestion des erreurs prêts pour la production
- 🔗 **Composition d’outils**: Combiner des outils pour des processus métier complexes

## 🎯 Avantages de l’architecture des outils .NET

### Fonctionnalités des outils pour l’entreprise

- **Validation à la compilation**: Le typage fort garantit la validité des paramètres des outils
- **Injection de dépendances**: Intégration au conteneur IoC pour la gestion des outils
- **Async/Await**: Exécution non bloquante des outils avec une gestion appropriée des ressources
- **Journalisation structurée**: Intégration de la journalisation pour surveiller l’exécution des outils

### Modèles prêts pour la production

- **Gestion des exceptions**: Gestion complète des erreurs avec des exceptions typées
- **Gestion des ressources**: Modèles de libération appropriés et gestion de la mémoire
- **Surveillance des performances**: Métriques et compteurs de performance intégrés
- **Gestion de la configuration**: Configuration avec sécurité des types et validation

## 🔧 Architecture technique

### Composants principaux des outils .NET

- **Microsoft.Extensions.AI**: Couche d’abstraction unifiée des outils
- **Microsoft.Agents.AI**: Orchestration des outils de niveau entreprise
- **Microsoft Foundry (Responses API)**: Client API hautes performances avec regroupement des connexions

### Pipeline d’exécution des outils

```mermaid
graph LR
    A[User Request] --> B[Agent Analysis]
    B --> C[Tool Selection]
    C --> D[Type Validation]
    B --> E[Parameter Binding]
    E --> F[Tool Execution]
    C --> F
    F --> G[Result Processing]
    D --> G
    G --> H[Response]
```

## 🛠️ Catégories et modèles d’outils

### 1. **Outils de traitement des données**

- **Validation des entrées**: Typage fort avec des annotations de données
- **Opérations de transformation**: Conversion et mise en forme des données avec sécurité des types
- **Logique métier**: Outils de calcul et d’analyse propres au domaine
- **Mise en forme des sorties**: Génération de réponses structurées

### 2. **Outils d’intégration** 

- **Connecteurs d’API**: Intégration de services RESTful avec HttpClient
- **Outils de base de données**: Intégration d’Entity Framework pour l’accès aux données
- **Opérations sur les fichiers**: Opérations sécurisées sur le système de fichiers avec validation
- **Services externes**: Modèles d’intégration de services tiers

### 3. **Outils utilitaires**

- **Traitement de texte**: Utilitaires de manipulation et de mise en forme des chaînes
- **Opérations sur les dates/et les heures**: calculs de date adaptés à la culture/et d’heure
- **Outils mathématiques**: Calculs de précision et opérations statistiques
- **Outils de validation**: Validation des règles métier et vérification des données

Prêt à créer des agents de niveau entreprise dotés de puissantes fonctionnalités d’outils à sécurité des types en .NET ? Concevons des solutions professionnelles! 🏢⚡

## 🚀 Pour commencer

Les agents de cet exemple s’exécutent en processus. Ils appellent le projet Responses API pour l’inférence du modèle ; ils ne sont pas des versions d’agents enregistrées dans Foundry. Les packages SDK épinglés marquent certains types Responses et d’outils comme expérimentaux ; les exemples activent explicitement les diagnostics correspondants.

### Prérequis

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ou version ultérieure
- Un [abonnement Azure](https://azure.microsoft.com/free/) avec un projet Microsoft Foundry et un déploiement de modèle compatible avec Responses
- L’ [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — connectez-vous avec `az login`

### Variables d’environnement requises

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

### Exemple de code

Pour exécuter l’exemple de code,

```bash
# zsh/bash
chmod +x ./04-dotnet-agent-framework.cs
./04-dotnet-agent-framework.cs
```

Ou avec la CLI dotnet :

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

Consultez [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs) pour obtenir le code complet.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->