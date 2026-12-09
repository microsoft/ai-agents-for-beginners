# 🔍 Exploration du Microsoft Agent Framework - Agent de base (.NET)

## 📋 Objectifs d'apprentissage

Cet exemple explore les concepts fondamentaux du Microsoft Agent Framework à travers une implémentation simple d'agent en .NET. Vous apprendrez les principaux schémas agentiques et comprendrez comment les agents intelligents fonctionnent en coulisses en utilisant C# et l'écosystème .NET.

### Ce que vous allez découvrir

- 🏗️ **Architecture des agents** : Comprendre la structure de base des agents d’IA dans .NET
- 🛠️ **Intégration des outils** : Comment les agents utilisent des fonctions externes pour étendre leurs capacités  
- 💬 **Flux des conversations** : Gérer les conversations à plusieurs tours et le contexte grâce à la gestion des sessions
- 🔧 **Modèles de configuration** : Bonnes pratiques pour configurer et gérer les agents dans .NET

## 🎯 Concepts clés abordés

### Principes du cadre agentique

- **Autonomie** : comment les agents prennent des décisions indépendantes à l’aide des abstractions d’IA de .NET
- **Réactivité** : réagir aux changements de l’environnement et aux entrées utilisateur
- **Proactivité** : prendre des initiatives en fonction des objectifs et du contexte
- **Aptitude sociale** : interagir en langage naturel avec les sessions des agents

### Composants techniques

- **AIAgent** : orchestration centrale de l’agent et gestion des conversations (.NET)
- **Fonctions d’outil** : extension des capacités de l’agent à l’aide de méthodes et d’attributs C#
- **Intégration à Microsoft Foundry** : exploitation des modèles de langage via l’API Responses de Microsoft Foundry
- **Configuration sécurisée** : gestion des points de terminaison basée sur l’environnement

## 🔧 Pile technique

### Technologies principales

- Microsoft Agent Framework (.NET)
- Intégration de Microsoft Foundry (Responses API)
- Modèles d’utilisation du client Azure.AI.Projects
- Configuration basée sur l’environnement à partir de l’environnement du processus

### Capacités de l'agent

- Compréhension et génération du langage naturel
- Appel de fonctions et utilisation d'outils avec attributs C#
- Réponses contextuelles grâce aux sessions de conversation
- Architecture extensible avec des schémas d'injection de dépendances

## 📚 Comparaison des frameworks

Cet exemple illustre l'approche du Microsoft Agent Framework comparée à d'autres frameworks agentiques :

| Fonctionnalité | Microsoft Agent Framework | Autres Frameworks |
|---------|-------------------------|------------------|
| **Intégration** | Écosystème Microsoft natif | Compatibilité variée |
| **Simplicité** | API propre et intuitive | Mise en place souvent complexe |
| **Extensibilité** | Intégration facile des outils | Dépend du framework |
| **Prêt pour l'entreprise** | Conçu pour la production | Variable selon le framework |

## 🚀 Premiers pas

Les agents de cet exemple s’exécutent au sein du processus. Ils font appel à l’API Responses du projet pour l’inférence du modèle ; ils ne sont pas enregistrés en tant que versions d’agent dans Foundry. Les packages SDK épinglés marquent certains types Responses et d’outils comme expérimentaux ; les exemples activent explicitement les diagnostics correspondants.

### Prérequis

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ou version ultérieure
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
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

Ou en utilisant le CLI dotnet :

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

Consultez [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) pour le code complet.

## 🎓 Points clés à retenir

1. **Architecture des agents** : Microsoft Agent Framework fournit une approche claire et à typage sûr pour créer des agents d’IA dans .NET
2. **Intégration des outils** : Les fonctions décorées avec des attributs `[Description]` deviennent des outils disponibles pour l’agent
3. **Contexte de conversation** : La gestion des sessions permet des conversations à plusieurs tours avec une prise en compte complète du contexte
4. **Gestion de la configuration** : Les variables d’environnement et la gestion sécurisée des identifiants respectent les bonnes pratiques .NET
5. **API Responses de Microsoft Foundry** : L’agent utilise l’API Responses de Microsoft Foundry via le SDK Azure.AI.Projects

## 🔗 Ressources supplémentaires

- [Documentation de Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [Kits SDK Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [Applications .NET à fichier unique](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->