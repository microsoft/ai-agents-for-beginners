# 🤝 Systèmes de workflow multi-agents pour les entreprises (.NET)

## 📋 Objectifs d’apprentissage

Ce notebook montre comment créer des systèmes multi-agents sophistiqués de niveau entreprise à l’aide de Microsoft Agent Framework dans .NET avec Microsoft Foundry (Responses API). Vous apprendrez à orchestrer plusieurs agents spécialisés collaborant au sein de workflows structurés, en tirant parti des fonctionnalités d’entreprise de .NET pour créer des solutions prêtes pour la production.

**Fonctionnalités multi-agents d’entreprise que vous allez créer:**
- 👥 **Collaboration entre agents**: Coordination des agents avec vérification des types à la compilation
- 🔄 **Orchestration des workflows**: Définition déclarative des workflows avec les modèles asynchrones de .NET
- 🎭 **Spécialisation des rôles**: Personnalités et domaines d’expertise des agents fortement typés
- 🏢 **Intégration en entreprise**: Modèles prêts pour la production, avec surveillance et gestion des erreurs

## ⚙️ Prérequis et configuration

Les agents de cet exemple s’exécutent en processus. Ils appellent l’API Responses du projet pour l’inférence du modèle ; il ne s’agit pas de versions d’agents enregistrées dans Foundry. Les packages SDK épinglés signalent certains types Responses et d’outils comme expérimentaux ; les exemples activent explicitement la prise en compte de ces diagnostics.

**Environnement de développement:**
- SDK .NET 10 ou version ultérieure
- Visual Studio prenant en charge .NET 10 ou VS Code avec C# extension
- Projet Microsoft Foundry avec un déploiement de modèle compatible avec Responses ; connectez-vous avec `az login`

**Packages NuGet requis:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Configuration de l’environnement** (variables d’environnement du shell ou un fichier non suivi `.env`):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Exemple de code

Le code complet et fonctionnel de cette leçon est disponible dans le fichier C# fichier : [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

Pour exécuter l’exemple :

```bash
# Make the file executable (Linux/macOS)
chmod +x 08-dotnet-agent-framework.cs

# Run the sample
./08-dotnet-agent-framework.cs
```

Ou avec l’interface en ligne de commande .NET :

```bash
dotnet run 08-dotnet-agent-framework.cs
```

## Ce que montre cet exemple

Ce workflow multi-agents crée un service de recommandations de voyage et d’hôtels avec deux agents spécialisés :

1. **Agent FrontDesk**: Un agent de voyage qui propose des activités et des lieux à découvrir
2. **Agent Concierge**: Vérifie les recommandations pour garantir des expériences authentiques et loin des sentiers battus

Les agents collaborent dans un workflow où :
- L’agent FrontDesk reçoit la demande de voyage initiale
- L’agent Concierge examine et affine la recommandation
- Le workflow diffuse les réponses en temps réel

## Concepts clés

### Coordination des agents
Cet exemple montre comment coordonner des agents de manière sûre du point de vue des types avec Microsoft Agent Framework et une vérification à la compilation.

### Orchestration des workflows
Utilise une définition déclarative des workflows et les modèles asynchrones de .NET pour relier plusieurs agents dans un pipeline.

### Réponses en continu
Met en œuvre la diffusion en temps réel des réponses des agents à l’aide d’énumérables asynchrones et d’une architecture pilotée par les événements.

### Intégration en entreprise
Présente des modèles prêts pour la production, notamment :
- Configuration par variables d’environnement
- Gestion sécurisée des identifiants
- Gestion des erreurs
- Traitement asynchrone des événements

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->