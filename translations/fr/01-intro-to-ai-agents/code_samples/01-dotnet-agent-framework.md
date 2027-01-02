# 🌍 Agent de voyage IA avec Microsoft Agent Framework (.NET)

## 📋 Présentation du scénario

Cet exemple montre comment créer un agent intelligent de planification de voyages à l’aide de Microsoft Agent Framework pour .NET. L’agent peut générer automatiquement des itinéraires personnalisés d’excursions à la journée vers des destinations aléatoires dans le monde entier.

### Fonctionnalités clés :

- 🎲 **Sélection aléatoire de destinations**: Utilise un outil personnalisé pour choisir des lieux de vacances
- 🗺️ **Planification intelligente de voyages**: Crée des itinéraires détaillés jour par jour
- 🔄 **Diffusion en temps réel**: Prend en charge les réponses immédiates et en continu
- 🛠️ **Intégration d’outils personnalisés**: Montre comment étendre les capacités de l’agent

## 🔧 Architecture technique

### Technologies principales

- **Microsoft Agent Framework**: Dernière implémentation .NET pour le développement d’agents IA
- **Microsoft Foundry (API Responses)**: Utilise l’API Responses de Microsoft Foundry pour l’inférence du modèle
- **Azure Identity**: Connexion sécurisée via `AzureCliCredential` (`az login`)
- **Configuration sécurisée**: Gestion des points de terminaison basée sur l’environnement

### Composants clés

1. **AIAgent**: L’orchestrateur principal de l’agent, qui gère le déroulement de la conversation
2. **Outils personnalisés**: `GetRandomDestination()` fonction disponible pour l’agent
3. **Client Responses**: Interface de conversation basée sur Microsoft Foundry Responses
4. **Prise en charge de la diffusion en continu**: Capacités de génération de réponses en temps réel

### Modèle d’intégration

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 Premiers pas

Les agents de cet exemple s’exécutent en processus. Ils appellent l’API Responses du projet pour l’inférence du modèle ; ils ne sont pas des versions d’agent inscrites dans Foundry. Les packages SDK épinglés signalent certains types Responses et d’outils comme expérimentaux ; les exemples activent explicitement ces diagnostics.

### Prérequis

- [Kit SDK .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0) ou version ultérieure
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
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

Ou à l’aide de l’interface CLI dotnet :

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

Consultez [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) pour obtenir le code complet.

## 🎓 Points clés à retenir

1. **Architecture de l’agent**: Microsoft Agent Framework offre une approche claire et fortement typée pour créer des agents IA dans .NET
2. **Intégration des outils**: Les fonctions décorées avec les attributs `[Description]` deviennent des outils disponibles pour l’agent
3. **Gestion de la configuration**: Les variables d’environnement et la gestion sécurisée des informations d’identification respectent les bonnes pratiques .NET
4. **API Responses de Microsoft Foundry**: L’agent utilise l’API Responses de Microsoft Foundry par l’intermédiaire du SDK Azure.AI.Projects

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