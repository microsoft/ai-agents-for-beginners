# 🎨 Modèles de conception agentique avec Microsoft Foundry (API Responses) (.NET)

## 📋 Objectifs d’apprentissage

Cet exemple présente des modèles de conception de niveau entreprise pour créer des agents intelligents à l’aide de Microsoft Agent Framework en .NET avec Microsoft Foundry (API Responses) . Vous découvrirez des modèles professionnels et des approches architecturales qui rendent les agents prêts pour la production, faciles à maintenir et évolutifs.

### Modèles de conception d’entreprise

- 🏭 **Modèle de fabrique**: Création standardisée d’agents avec injection de dépendances
- 🔧 **Modèle Builder**: Configuration et mise en place fluides des agents
- 🧵 **Modèles sûrs pour les threads**: Gestion simultanée des conversations
- 📋 **Modèle Repository**: Gestion organisée des outils et des fonctionnalités

## 🎯 Avantages architecturaux propres à .NET

### Fonctionnalités d’entreprise

- **Typage fort**: Validation à la compilation et prise en charge d’IntelliSense
- **Injection de dépendances**: Intégration du conteneur DI intégré
- **Gestion de la configuration**: Modèles IConfiguration et Options
- **Asynchrone/Attendre**: Prise en charge native de la programmation asynchrone

### Modèles prêts pour la production

- **Intégration de la journalisation**: Prise en charge d’ILogger et de la journalisation structurée
- **Contrôles d’intégrité**: Surveillance et diagnostics intégrés
- **Validation de la configuration**: Typage fort avec des annotations de données
- **Gestion des erreurs**: Gestion structurée des exceptions

## 🔧 Architecture technique

### Composants .NET principaux

- **Microsoft.Extensions.AI**: Abstractions unifiées des services d’IA
- **Microsoft.Agents.AI**: Infrastructure d’orchestration d’agents pour les entreprises
- **Microsoft Foundry (API Responses)**: Modèles de client API hautes performances
- **Système de configuration**: appsettings.json et intégration de l’environnement

### Mise en œuvre des modèles de conception

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ Modèles d’entreprise présentés

### 1. **Modèles de création**

- **Fabrique d’agents**: Création centralisée d’agents avec une configuration cohérente
- **Modèle Builder**: API fluide pour une configuration complexe des agents
- **Modèle Singleton**: Ressources partagées et gestion de la configuration
- **Injection de dépendances**: Faible couplage et testabilité

### 2. **Modèles comportementaux**

- **Modèle Strategy**: Stratégies interchangeables d’exécution des outils
- **Modèle Command**: Opérations d’agent encapsulées avec annulation/rétablissement
- **Modèle Observer**: Gestion du cycle de vie des agents pilotée par les événements
- **Modèle Template Method**: Flux d’exécution standardisés des agents

### 3. **Modèles structurels**

- **Modèle Adapter**: Microsoft Foundry (API Responses) couche d’intégration
- **Modèle Decorator**: Amélioration des capacités de l’agent
- **Modèle Facade**: Interfaces simplifiées d’interaction avec les agents
- **Modèle Proxy**: Chargement différé et mise en cache pour de meilleures performances

## 📚 Principes de conception .NET

### Principes SOLID

- **Responsabilité unique**: Chaque composant a un objectif clairement défini
- **Ouvert/Fermé**: Extensible sans modification
- **Substitution de Liskov**: Implémentations d’outils fondées sur des interfaces
- **Ségrégation des interfaces**: Interfaces ciblées et cohérentes
- **Inversion des dépendances**: Dépendre des abstractions, et non des implémentations concrètes

### Architecture propre

- **Couche domaine**: Abstractions fondamentales des agents et des outils
- **Couche application**: Orchestration des agents et flux de travail
- **Couche infrastructure**: Microsoft Foundry (API Responses) intégration et services externes
- **Couche présentation**: Interaction avec l’utilisateur et mise en forme des réponses

## 🔒 Considérations pour les entreprises

### Sécurité

- **Gestion des informations d’identification**: Gestion sécurisée des clés API avec IConfiguration
- **Validation des entrées**: Typage fort et validation des annotations de données
- **Assainissement des sorties**: Traitement et filtrage sécurisés des réponses
- **Journalisation d’audit**: Suivi complet des opérations

### Performances

- **Modèles asynchrones**: Opérations d’E/S/non bloquantes
- **Regroupement des connexions**: Gestion efficace du client HTTP
- **Mise en cache**: Mise en cache des réponses pour améliorer les performances
- **Gestion des ressources**: Modèles appropriés de libération et de nettoyage

### Évolutivité

- **Sécurité des threads**: Prise en charge de l’exécution simultanée des agents
- **Regroupement des ressources**: Utilisation efficace des ressources
- **Gestion de la charge**: Limitation du débit et gestion de la contre-pression
- **Surveillance**: Métriques de performance et contrôles d’intégrité

## 🚀 Déploiement en production

- **Gestion de la configuration**: Paramètres propres à chaque environnement
- **Stratégie de journalisation**: Journalisation structurée avec des identifiants de corrélation
- **Gestion des erreurs**: Gestion globale des exceptions avec récupération appropriée
- **Surveillance**: Informations sur les applications et compteurs de performance
- **Tests**: Modèles de tests unitaires, de tests d’intégration et de tests de charge

Prêt à créer des agents intelligents de niveau entreprise avec .NET ? Concevons une architecture robuste! 🏢✨

## 🚀 Prise en main

Les agents de cet exemple s’exécutent en processus. Ils appellent l’API Responses du projet pour l’inférence du modèle ; il ne s’agit pas de versions d’agents enregistrées dans Foundry. Les packages SDK épinglés marquent certains types Responses et outils comme expérimentaux ; les exemples activent explicitement les diagnostics correspondants.

### Prérequis

- [SDK .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0) ou version ultérieure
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
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

Ou avec l’interface CLI dotnet :

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

Consultez [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs) pour obtenir le code complet.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->