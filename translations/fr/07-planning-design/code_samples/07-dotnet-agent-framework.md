# 🎯 Planification et modèles de conception avec Microsoft Foundry (Responses API) (.NET)

## 📋 Objectifs d'Apprentissage

Ce notebook présente des modèles de planification et de conception de niveau entreprise pour créer des agents intelligents avec Microsoft Agent Framework en .NET et Microsoft Foundry (Responses API). Vous apprendrez à créer des agents capables de décomposer des problèmes complexes, de planifier des solutions en plusieurs étapes et d’exécuter des flux de travail sophistiqués grâce aux fonctionnalités d’entreprise de .NET.

## ⚙️ Prérequis & Configuration

Les agents de cet exemple s’exécutent dans le processus. Ils appellent l’API Responses du projet pour l’inférence du modèle ; ce ne sont pas des versions d’agents enregistrées dans Foundry. Les packages SDK épinglés marquent certains types Responses et d’outils comme expérimentaux ; les exemples activent explicitement ces diagnostics.

**Environnement de Développement :**
- SDK .NET 10 ou version ultérieure
- Visual Studio avec prise en charge de .NET 10 ou VS Code avec l’extension C#
- Un abonnement Azure avec un projet Microsoft Foundry et un déploiement de modèle compatible avec Responses
- Azure CLI — connectez-vous avec `az login`

**Dépendances Requises :**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Configuration de l'Environnement (fichier .env) :**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Exécution du Code

Cette leçon inclut une application .NET Single File. Pour l'exécuter :

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

Ou utilisez la commande dotnet run :

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## Implémentation du Code

L'implémentation complète est disponible dans `07-dotnet-agent-framework.cs`, qui démontre :

- Chargement de la configuration d’environnement avec DotNetEnv
- Configuration du client Microsoft Foundry et création d’un agent IA à l’aide de `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- Définition de modèles de données structurés (Plan et TravelPlan) avec sérialisation JSON
- Création d’un agent IA avec une sortie structurée à l’aide d’un schéma JSON
- Exécution de demandes de planification avec des réponses à typage sûr

## Concepts Clés

### Planification Structurée avec Modèles Type-Sûrs

L'agent utilise des classes C# pour définir la structure des sorties de planification :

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

### Schéma JSON pour Sorties Structurées

L'agent est configuré pour retourner des réponses correspondant au schéma TravelPlan :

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

### Instructions de l'Agent de Planification

Le planificateur reçoit ses instructions de routage via `ChatOptions.Instructions` et les utilise pour attribuer des sous-tâches aux agents répertoriés ci-dessous.

- FlightBooking : Pour la réservation de vols et la fourniture d'informations sur les vols
- HotelBooking : Pour la réservation d'hôtels et la fourniture d'informations sur les hôtels
- CarRental : Pour la location de voitures et la fourniture d'informations sur la location de voitures
- ActivitiesBooking : Pour la réservation d'activités et la fourniture d'informations sur les activités
- DestinationInfo : Pour fournir des informations sur les destinations
- DefaultAgent : Pour gérer les demandes générales

## Résultat Attendu

Lorsque vous exécutez l'agent avec une requête de planification de voyage, il analysera la demande et générera un plan structuré avec l'affectation appropriée des tâches aux agents spécialisés, formaté en JSON conforme au schéma TravelPlan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->