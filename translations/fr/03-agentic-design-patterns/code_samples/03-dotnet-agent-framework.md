# 🎨 Modèles de conception agentique avec Microsoft Foundry (Responses API) (.NET)

## 📋 Objectifs d'apprentissage

Cet exemple présente des modèles de conception de niveau entreprise pour créer des agents intelligents à l’aide de Microsoft Agent Framework en .NET, avec l’intégration de Microsoft Foundry (Responses API). Vous découvrirez des pratiques professionnelles et des approches architecturales qui rendent les agents prêts pour la production, faciles à maintenir et évolutifs.

### Modèles de conception d'entreprise

- 🏭 **Modèle Factory** : Création standardisée d'agents avec injection de dépendances
- 🔧 **Modèle Builder** : Configuration et préparation fluide des agents
- 🧵 **Modèles threadsafe** : Gestion concurrente des conversations
- 📋 **Modèle Repository** : Gestion organisée des outils et capacités

## 🎯 Avantages architecturaux spécifiques à .NET

### Fonctionnalités d'entreprise

- **Typage fort** : Validation à la compilation et support IntelliSense
- **Injection de dépendances** : Intégration native du conteneur DI
- **Gestion de configuration** : IConfiguration et modèles Options
- **Async/Await** : Support natif de la programmation asynchrone

### Modèles prêts pour la production

- **Intégration de journalisation** : ILogger et journalisation structurée
- **Contrôles de santé** : Surveillance et diagnostics intégrés
- **Validation de configuration** : Typage fort avec annotations de données
- **Gestion des erreurs** : Gestion structurée des exceptions

## 🔧 Architecture technique

### Composants .NET principaux

- **Microsoft.Extensions.AI** : abstractions unifiées de services d’IA
- **Microsoft.Agents.AI** : infrastructure d’orchestration d’agents pour les entreprises
- **Microsoft Foundry (Responses API)** : modèles de clients API haute performance
- **Configuration System** : intégration avec appsettings.json et l’environnement

### Implémentation des modèles de conception

```mermaid
graph LR
    A[IServiceCollection] --> B[Constructeur d'agent]
    B --> C[Configuration]
    C --> D[Registre d'outils]
    D --> E[Agent IA]
```

## 🏗️ Modèles d'entreprise démontrés

### 1. **Modèles de création**

- **Factory d’agents** : Création centralisée d’agents avec configuration cohérente
- **Modèle Builder** : API fluide pour la configuration complexe d’agents
- **Modèle Singleton** : Gestion partagée des ressources et configurations
- **Injection de dépendances** : Couplage faible et facilité de test

### 2. **Modèles comportementaux**

- **Modèle Strategy** : Stratégies interchangeables d’exécution des outils
- **Modèle Command** : Opérations d’agents encapsulées avec annulation/répétition
- **Modèle Observer** : Gestion du cycle de vie agent basée sur les événements
- **Méthode Template** : Flux d’exécution standardisés pour agents

### 3. **Modèles structurels**

- **Modèle d’adaptateur** : couche d’intégration Microsoft Foundry (Responses API)
- **Modèle de décorateur** : amélioration des capacités de l’agent
- **Modèle de façade** : interfaces simplifiées d’interaction avec l’agent
- **Modèle de proxy** : chargement différé et mise en cache pour de meilleures performances

## 📚 Principes de conception .NET

### Principes SOLID

- **Responsabilité unique** : Chaque composant a un but clair
- **Ouvert/Fermé** : Extensible sans modification
- **Substitution de Liskov** : Implémentations d’outils basées sur interfaces
- **Ségrégation d’interface** : Interfaces ciblées et cohésives
- **Inversion de dépendance** : Dépendre des abstractions, pas des concrétions

### Architecture propre

- **Couche Domaine** : abstractions fondamentales des agents et des outils
- **Couche Application** : orchestration des agents et flux de travail
- **Couche Infrastructure** : intégration de Microsoft Foundry (Responses API) et services externes
- **Couche Présentation** : interaction avec l’utilisateur et formatage des réponses

## 🔒 Considérations d’entreprise

### Sécurité

- **Gestion des identifiants** : Gestion sécurisée des clés API avec IConfiguration
- **Validation des entrées** : Typage fort et validation par annotation de données
- **Assainissement des sorties** : Traitement sécurisé et filtrage des réponses
- **Journalisation d’audit** : Suivi complet des opérations

### Performance

- **Modèles asynchrones** : Opérations d’I/O non bloquantes
- **Pooling de connexion** : Gestion efficace du client HTTP
- **Mise en cache** : Mise en cache des réponses pour performance améliorée
- **Gestion des ressources** : Schémas corrects de nettoyage et disposition

### Scalabilité

- **Sécurité des threads** : Support de l’exécution concurrente d’agents
- **Pooling de ressources** : Utilisation efficace des ressources
- **Gestion de charge** : Limitation de débit et gestion de pression inversée
- **Surveillance** : Métriques de performance et contrôles de santé

## 🚀 Déploiement en production

- **Gestion de configuration** : Paramètres spécifiques à l’environnement
- **Stratégie de journalisation** : Journalisation structurée avec IDs de corrélation
- **Gestion des erreurs** : Gestion globale des exceptions avec récupération appropriée
- **Surveillance** : Application Insights et compteurs de performance
- **Tests** : Tests unitaires, d’intégration et de charge

Prêt à construire des agents intelligents de niveau entreprise avec .NET ? Architecturons quelque chose de robuste ! 🏢✨

## 🚀 Commencer

Les agents de cet exemple s’exécutent dans le processus. Ils appellent l’API Responses du projet pour l’inférence du modèle ; ils ne sont pas des versions d’agent enregistrées dans Foundry. Les packages SDK épinglés marquent certains types Responses et d’outils comme expérimentaux ; les exemples activent explicitement ces diagnostics.

### Prérequis

- [SDK .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0) ou version ultérieure
- Un [abonnement Azure](https://azure.microsoft.com/free/) avec un projet Microsoft Foundry et un déploiement de modèle compatible avec Responses
- L’[Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — connectez-vous avec `az login`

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

Pour exécuter l'exemple de code,

```bash
# zsh/bash
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

Ou en utilisant la CLI dotnet :

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

Voir [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs) pour le code complet.



---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->