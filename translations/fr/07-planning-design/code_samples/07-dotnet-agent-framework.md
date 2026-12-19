# 🎯 Modèles de planification et de conception avec Microsoft Foundry (Responses API) (.NET)

## 📋 Objectifs d’apprentissage

Ce notebook présente des modèles de planification et de conception de niveau entreprise pour créer des agents intelligents à l’aide de Microsoft Agent Framework en .NET avec Microsoft Foundry (Responses API). Vous apprendrez à créer des agents capables de décomposer des problèmes complexes, de planifier des solutions en plusieurs étapes et d’exécuter des flux de travail sophistiqués grâce aux fonctionnalités d’entreprise de .NET.

## ⚙️ Prérequis et configuration

Les agents de cet exemple s’exécutent dans le processus. Ils appellent le projet Responses API pour l’inférence du modèle ; ils ne sont pas enregistrés comme versions d’agent dans Foundry. Les packages du SDK épinglés indiquent comme expérimentaux certains types Responses et d’outils ; les exemples activent explicitement les diagnostics correspondants.

**Environnement de développement:**
- SDK .NET 10 ou version ultérieure
- Visual Studio prenant en charge .NET 10 ou VS Code avec l’extension C# extension
- Un abonnement Azure avec un projet Microsoft Foundry et un déploiement de modèle compatible avec Responses
- Azure CLI — connectez-vous avec `az login`

**Dépendances requises:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Configuration de l’environnement (fichier .env):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Exécution du code

Cette leçon comprend une implémentation .NET Single File App. Pour l’exécuter :

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

Vous pouvez aussi utiliser la commande dotnet run :

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## Implémentation du code

L’implémentation complète est disponible dans `07-dotnet-agent-framework.cs`, où sont présentés :

- Le chargement de la configuration de l’environnement avec DotNetEnv
- La configuration du client Microsoft Foundry et la création d’un agent d’IA à l’aide de `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- La définition de modèles de données structurés (Plan et TravelPlan) avec la sérialisation JSON
- La création d’un agent d’IA avec une sortie structurée utilisant un schéma JSON
- L’exécution de requêtes de planification avec des réponses à typage fort

## Concepts clés

### Planification structurée avec des modèles à typage fort

L’agent utilise des classes C# pour définir la structure des résultats de planification :

```csharp
public class Plan
{
    [JsonPropertyName("assigned_agent")]
    public string? Assigned_agent { get; set; }

    [JsonPropertyName("task_details")]
    public string? Task_details { get; set; }
}

public class TravelPlan
{
    [JsonPropertyName("main_task")]
    public string? Main_task { get; set; }

    [JsonPropertyName("subtasks")]
    public IList<Plan> Subtasks { get; set; }
}
```

### Schéma JSON pour les sorties structurées

L’agent est configuré pour renvoyer des réponses conformes au schéma TravelPlan :

```csharp
ChatClientAgentOptions agentOptions = new()
{
    Name = AGENT_NAME,
    ChatOptions = new()
    {
        Instructions = AGENT_INSTRUCTIONS,
        ResponseFormat = ChatResponseFormatJson.ForJsonSchema(
            schema: AIJsonUtilities.CreateJsonSchema(typeof(TravelPlan), inferenceOptions: new()
            {
                TransformOptions = new() { DisallowAdditionalProperties = true, RequireAllProperties = true }
            }),
            schemaName: "TravelPlan",
            schemaDescription: "Travel Plan with main_task and subtasks")
    }
};
```

### Instructions de l’agent de planification

Le planificateur reçoit ses instructions de routage via `ChatOptions.Instructions` et les utilise pour attribuer des sous-tâches aux agents répertoriés ci-dessous.

- FlightBooking : pour réserver des vols et fournir des informations sur les vols
- HotelBooking : pour réserver des hôtels et fournir des informations sur les hôtels
- CarRental : pour réserver des voitures et fournir des informations sur la location de voitures
- ActivitiesBooking : pour réserver des activités et fournir des informations à leur sujet
- DestinationInfo : pour fournir des informations sur les destinations
- DefaultAgent : pour traiter les demandes générales

## Résultat attendu

Lorsque vous exécutez l’agent avec une demande de planification de voyage, il analyse la demande et génère un plan structuré avec des tâches attribuées aux agents spécialisés appropriés, au format JSON conforme au schéma TravelPlan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->