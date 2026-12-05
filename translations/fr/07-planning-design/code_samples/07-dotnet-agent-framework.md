# 🎯 Planification & Modèles de Conception avec Azure OpenAI (API Réponses) (.NET)

## 📋 Objectifs d'Apprentissage

Ce carnet de notes montre des modèles de planification et de conception de qualité entreprise pour construire des agents intelligents en utilisant le Microsoft Agent Framework en .NET avec Azure OpenAI (API Réponses). Vous apprendrez à créer des agents capables de décomposer des problèmes complexes, planifier des solutions en plusieurs étapes et exécuter des workflows sophistiqués avec les fonctionnalités entreprise de .NET.

## ⚙️ Prérequis & Configuration

**Environnement de Développement :**
- SDK .NET 9.0 ou supérieur
- Visual Studio 2022 ou VS Code avec l'extension C#
- Un abonnement Azure avec une ressource Azure OpenAI et un déploiement de modèle
- L'interface en ligne de commande Azure — connectez-vous avec `az login`

**Dépendances Requises :**
```xml
<PackageReference Include="Microsoft.Extensions.AI" Version="10.*" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.*-*" />
<PackageReference Include="Microsoft.Agents.AI.OpenAI" Version="1.*-*" />
<PackageReference Include="Azure.AI.OpenAI" Version="2.1.0" />
<PackageReference Include="Azure.Identity" Version="1.13.1" />
<PackageReference Include="DotNetEnv" Version="3.1.1" />
```

**Configuration de l'Environnement (fichier .env) :**
```env
AZURE_OPENAI_ENDPOINT=https://<your-resource>.openai.azure.com
AZURE_OPENAI_DEPLOYMENT=gpt-5-mini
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

- Chargement de la configuration de l'environnement avec DotNetEnv
- Configuration du client Azure OpenAI et création d'un agent IA utilisant `GetChatClient().AsAIAgent()`
- Définition de modèles de données structurées (Plan et TravelPlan) avec sérialisation JSON
- Création d'un agent IA avec sortie structurée via un schéma JSON
- Exécution des requêtes de planification avec réponses typées sécurisées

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
            schema: AIJsonUtilities.CreateJsonSchema(typeof(TravelPlan)),
            schemaName: "TravelPlan",
            schemaDescription: "Travel Plan with main_task and subtasks")
    }
};
```

### Instructions de l'Agent de Planification

Le planificateur reçoit ses instructions de routage via `ChatOptions.Instructions` et les utilise pour attribuer des sous-tâches aux agents listés ci-dessous.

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