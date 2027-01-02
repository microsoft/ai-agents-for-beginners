# 🔍 RAG d’entreprise avec Microsoft Foundry (.NET)

## 📋 Objectifs d’apprentissage

Utilisez Microsoft Agent Framework et un agent Microsoft Foundry versionné pour répondre à une question sur l’assurance voyage à partir du document fourni `document.md`.

- Téléversez le document et attendez la fin de son indexation dans un magasin vectoriel.
- Attribuez à l’agent un outil File Search limité à ce magasin.
- Demandez une réponse avec des citations. Essayez une question sans rapport pour voir si l’agent suit son instruction de refuser d’y répondre.
- Supprimez le fichier téléversé, le magasin et la version de l’agent après l’exercice.

## 🎯 Architecture RAG d’entreprise

### Composants fondamentaux de l’entreprise
- **Microsoft Foundry**: Plateforme d’IA d’entreprise gérée, avec sécurité et conformité
- **Agents versionnés**: Une définition déclarative d’agent Foundry lie File Search au magasin vectoriel de cette exécution
- **Gestion des magasins vectoriels**: Indexation et récupération de documents de niveau entreprise
- **Intégration de l’identité**: Authentification Microsoft Entra ID et contrôle d’accès basé sur les rôles

### Avantages de .NET en entreprise
- **Sécurité des types**: Validation à la compilation des opérations RAG et des structures de données
- **Performances asynchrones**: Traitement des documents et opérations de recherche non bloquants
- **Gestion de la mémoire**: Utilisation efficace des ressources pour les grandes collections de documents
- **Modèles d’intégration**: Intégration native des services Azure avec l’injection de dépendances

## 🏗️ Architecture technique

### Pipeline RAG d’entreprise
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Composants .NET fondamentaux
- **Azure.AI.Projects**: Créez un agent versionné et obtenez les clients Fichiers, Magasin vectoriel et Responses associés au projet.
- **Azure.Identity**: Utilisez `AzureCliCredential` après `az login`.
- **Microsoft Agent Framework**: Adaptez le client Responses lié à la version à un `AIAgent` et posez la question dans un `AgentSession`.

## 🔧 Fonctionnalités et avantages pour l’entreprise

Les sections sur la sécurité, la mise à l’échelle et le déploiement décrivent des considérations pour étendre cet exemple, et non des contrôles mis en œuvre par la démonstration.

### Sécurité et conformité
- **Intégration de Microsoft Entra ID**: Gestion des identités et authentification d’entreprise
- **Accès basé sur les rôles**: Autorisations précises pour l’accès aux documents et les opérations
- **Protection des données**: Chiffrement au repos et en transit des documents sensibles
- **Journalisation des audits**: Suivi complet des activités pour répondre aux exigences de conformité

### Performances et évolutivité
- **Regroupement des connexions**: Gestion efficace des connexions aux services Azure
- **Traitement asynchrone**: Opérations non bloquantes pour les scénarios à haut débit
- **Stratégies de mise en cache**: Mise en cache intelligente des documents fréquemment consultés
- **Équilibrage de charge**: Traitement distribué pour les déploiements à grande échelle

### Gestion et surveillance
- **Vérifications de l’intégrité**: Surveillance intégrée des composants du système RAG
- **Mesures des performances**: Analyses détaillées de la qualité de recherche et des délais de réponse
- **Gestion des erreurs**: Gestion complète des exceptions avec des stratégies de nouvelle tentative
- **Gestion de la configuration**: Paramètres propres à chaque environnement avec validation

## ⚙️ Prérequis et configuration

Exécutez depuis `05-agentic-rag/code_samples` afin que `document.md` se résolve. Utilisez un noyau C# (.NET Interactive) pour le notebook. Les packages SDK épinglés marquent certains types Responses et outils comme expérimentaux ; les exemples acceptent explicitement ces diagnostics.

**Environnement de développement:**
- SDK .NET 10 ou version ultérieure
- Visual Studio avec prise en charge de .NET 10 ou VS Code avec l’extension C# extension
- Abonnement Azure avec accès à Microsoft Foundry

**Packages NuGet requis:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Environnement et autorisations:** Connectez-vous avec `az login`. Votre identité doit disposer du rôle **Foundry User** sur le projet pour créer la version de l’agent et utiliser File Search. Suivez les instructions de [Configuration du cours](../../00-course-setup/README.md) pour vérifier l’accès au projet. Définissez ces variables d’environnement dans le shell ou placez-les dans un fichier non suivi par Git `.env`:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

Le déploiement doit prendre en charge Responses et File Search. L’application téléverse uniquement le document fourni `document.md`, attend son indexation, puis interroge la version qu’elle a créée. Elle tente de supprimer cette version, le magasin vectoriel et le fichier téléversé dans `finally`. Si une exécution est interrompue, vérifiez s’il reste des éléments dans le projet.

## 📊 Modèles RAG d’entreprise

### Modèles de gestion des documents
- **Téléversement en masse**: Traitement efficace de grandes collections de documents
- **Mises à jour incrémentielles**: Ajout et modification de documents en temps réel
- **Contrôle des versions**: Gestion des versions des documents et suivi des modifications
- **Gestion des métadonnées**: Attributs et taxonomie détaillés des documents

### Modèles de recherche et de récupération
- **Recherche hybride**: Combinaison de la recherche sémantique et par mots-clés pour des résultats optimaux
- **Recherche à facettes**: Filtrage et catégorisation multidimensionnels
- **Ajustement de la pertinence**: Algorithmes de notation personnalisés pour les besoins propres à un domaine
- **Classement des résultats**: Classement avancé intégrant la logique métier

### Modèles de sécurité
- **Sécurité au niveau des documents**: Contrôle d’accès précis pour chaque document
- **Classification des données**: Étiquetage automatique de la sensibilité et protection
- **Pistes d’audit**: Journalisation complète de toutes les opérations RAG
- **Protection de la confidentialité**: Capacités de détection et de masquage des renseignements personnels

## 🔒 Fonctionnalités de sécurité d’entreprise

### Authentification et autorisation
`AIProjectClient` utilise votre identité Azure CLI. Les attributions de rôles au projet, et non les instructions dans l’invite, déterminent qui peut créer des agents ou lire les fichiers téléversés.

### Protection des données
- **Chiffrement**: Chiffrement de bout en bout des documents et des index de recherche
- **Contrôles d’accès**: Intégration à Microsoft Entra ID pour les autorisations des utilisateurs et des groupes
- **Résidence des données**: Contrôles de l’emplacement géographique des données pour la conformité
- **Sauvegarde et récupération**: Fonctionnalités automatisées de sauvegarde et de reprise après sinistre

## 📈 Optimisation des performances

### Modèles de traitement asynchrone
```csharp
// Efficient async document processing
await foreach (var document in documentStream.AsAsyncEnumerable())
{
    await ProcessDocumentAsync(document, cancellationToken);
}
```

### Gestion de la mémoire
- **Traitement en continu**: Gérez les documents volumineux sans problèmes de mémoire
- **Regroupement des ressources**: Réutilisation efficace des ressources coûteuses
- **Ramasse-miettes**: Modèles optimisés d’allocation de mémoire
- **Gestion des connexions**: Cycle de vie adéquat des connexions aux services Azure

### Stratégies de mise en cache
- **Mise en cache des requêtes**: Mettez en cache les recherches fréquemment exécutées
- **Mise en cache des documents**: Mise en cache en mémoire des documents fréquemment utilisés
- **Mise en cache des index**: Mise en cache optimisée des index vectoriels
- **Mise en cache des résultats**: Mise en cache intelligente des réponses générées

## 📊 Cas d’utilisation en entreprise

### Gestion des connaissances
- **Wiki d’entreprise**: Recherche intelligente dans les bases de connaissances de l’entreprise
- **Politiques et procédures**: Conseils automatisés en matière de conformité et de procédures
- **Matériel de formation**: Assistance intelligente à l’apprentissage et au développement
- **Bases de données de recherche**: Systèmes d’analyse d’articles universitaires et de recherche

### Assistance à la clientèle
- **Base de connaissances du support**: Réponses automatisées au service à la clientèle
- **Documentation produit**: Récupération intelligente des informations sur les produits
- **Guides de dépannage**: Aide contextuelle à la résolution de problèmes
- **Systèmes de FAQ**: Génération dynamique de FAQ à partir de collections de documents

### Conformité réglementaire
- **Analyse de documents juridiques**: Analyse intelligente de contrats et de documents juridiques
- **Surveillance de la conformité**: Vérification automatisée de la conformité réglementaire
- **Évaluation des risques**: Analyse et rapports des risques fondés sur les documents
- **Assistance aux audits**: Recherche intelligente de documents pour les audits

## 🚀 Déploiement en production

### Surveillance et observabilité
- **Application Insights**: Télémétrie détaillée et surveillance des performances
- **Mesures personnalisées**: Suivi et alertes des indicateurs clés de performance propres à l’entreprise
- **Traçage distribué**: Suivi des requêtes de bout en bout entre les services
- **Tableaux de bord d’intégrité**: Visualisation en temps réel de l’intégrité et des performances du système

### Évolutivité et fiabilité
- **Mise à l’échelle automatique**: Mise à l’échelle automatique en fonction de la charge et des mesures de performance
- **Haute disponibilité**: Déploiement multirégion avec capacités de basculement
- **Tests de charge**: Validation des performances dans des conditions de charge d’entreprise
- **Reprise après sinistre**: Procédures automatisées de sauvegarde et de récupération

Prêt à créer des systèmes RAG de niveau entreprise capables de traiter des documents sensibles à grande échelle ? Concevons des systèmes intelligents de gestion des connaissances pour l’entreprise! 🏢📖✨

## Implémentation du code

[Version pour notebook](./05-dotnet-agent-framework.ipynb) · [Application basée sur des fichiers](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

Pour exécuter l’exemple :

```bash
# Make the script executable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Run the .NET Single File App
./05-dotnet-agent-framework.cs
```

Ou utilisez `dotnet run` directement :

```bash
dotnet run 05-dotnet-agent-framework.cs
```

Le code illustre :

1. **Installation des packages**: Installation des packages NuGet requis pour Azure AI Agents
2. **Configuration de l’environnement**: Chargement du point de terminaison Microsoft Foundry et des paramètres du modèle
3. **Téléversement du document**: Téléversement d’un document pour le traitement RAG
4. **Création d’un magasin vectoriel**: Création d’un magasin vectoriel pour la recherche sémantique
5. **Configuration de l’agent**: Configuration d’un agent IA doté de capacités de recherche dans les fichiers
6. **Exécution de requêtes**: Exécution de requêtes sur le document téléversé

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->