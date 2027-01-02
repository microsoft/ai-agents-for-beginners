# 🔍 Découverte de Microsoft Agent Framework - Agent de base (.NET)

## 📋 Objectifs d’apprentissage

Cet exemple explore les concepts fondamentaux de Microsoft Agent Framework à travers l’implémentation d’un agent de base en .NET. Vous découvrirez les principaux modèles agentiques et comprendrez le fonctionnement interne des agents intelligents à l’aide de C# et de l’écosystème .NET.

### Ce que vous allez découvrir

- 🏗️ **Architecture des agents**: Comprendre la structure de base des agents d’IA en .NET
- 🛠️ **Intégration des outils**: Comment les agents utilisent des fonctions externes pour étendre leurs capacités  
- 💬 **Flux de conversation**: Gérer les conversations à plusieurs tours et le contexte grâce à la gestion des sessions
- 🔧 **Modèles de configuration**: Bonnes pratiques pour la configuration et la gestion des agents en .NET

## 🎯 Concepts clés abordés

### Principes des frameworks agentiques

- **Autonomie**: Comment les agents prennent des décisions de manière autonome à l’aide des abstractions d’IA de .NET
- **Réactivité**: Réagir aux changements de l’environnement et aux entrées des utilisateurs
- **Proactivité**: Prendre des initiatives en fonction des objectifs et du contexte
- **Aptitudes sociales**: Interagir en langage naturel avec les sessions d’agent

### Composants techniques

- **AIAgent**: Orchestration centrale des agents et gestion des conversations (.NET)
- **Fonctions d’outil**: Étendre les capacités des agents à l’aide de C# méthodes et attributs
- **Intégration à Microsoft Foundry**: Exploiter les modèles de langage par l’intermédiaire de l’API Responses de Microsoft Foundry
- **Configuration sécurisée**: Gestion des points de terminaison basée sur l’environnement

## 🔧 Pile technologique

### Technologies principales

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (API Responses) intégration
- Modèles d’utilisation du client Azure.AI.Projects
- Configuration basée sur l’environnement du processus

### Capacités de l’agent

- Compréhension et génération du langage naturel
- Appel de fonctions et utilisation d’outils avec C# attributs
- Réponses tenant compte du contexte grâce aux sessions de conversation
- Architecture extensible avec des modèles d’injection de dépendances

## 📚 Comparaison des frameworks

Cet exemple illustre l’approche de Microsoft Agent Framework par rapport à d’autres frameworks agentiques :

| Fonctionnalité | Microsoft Agent Framework | Autres frameworks |
|---------|-------------------------|------------------|
| **Intégration** | Écosystème Microsoft natif | Compatibilité variable |
| **Simplicité** | API claire et intuitive | Configuration souvent complexe |
| **Extensibilité** | Intégration facile des outils | Dépend du framework |
| **Prêt pour l’entreprise** | Conçu pour la production | Varie selon le framework |

## 🚀 Prise en main

Les agents de cet exemple s’exécutent dans le processus. Ils appellent l’API Responses du projet pour l’inférence du modèle ; ils ne sont pas des versions d’agent enregistrées dans Foundry. Les packages SDK épinglés marquent certains types Responses et outils comme expérimentaux ; les exemples activent explicitement les diagnostics correspondants.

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
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

Ou à l’aide de l’interface CLI dotnet :

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

Consultez [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) pour accéder au code complet.

## 🎓 Points clés à retenir

1. **Architecture des agents**: Microsoft Agent Framework offre une approche claire et fortement typée pour créer des agents d’IA en .NET
2. **Intégration des outils**: Les fonctions décorées avec `[Description]` attributs deviennent des outils accessibles à l’agent
3. **Contexte de conversation**: La gestion des sessions permet des conversations à plusieurs tours avec une prise en compte complète du contexte
4. **Gestion de la configuration**: Les variables d’environnement et la gestion sécurisée des identifiants respectent les bonnes pratiques .NET
5. **API Responses de Microsoft Foundry**: L’agent utilise l’API Responses de Microsoft Foundry par l’intermédiaire du SDK Azure.AI.Projects

## 🔗 Ressources supplémentaires

- [Documentation de Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [SDK Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [Applications .NET à fichier unique](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->