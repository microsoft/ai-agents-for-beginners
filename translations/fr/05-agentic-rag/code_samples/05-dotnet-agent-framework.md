# 🔍 RAG d'entreprise avec Microsoft Foundry (.NET)

## 📋 Objectifs d'apprentissage

Utilisez Microsoft Agent Framework et un agent Microsoft Foundry versionné pour répondre à une question d’assurance voyage à partir de `document.md` fourni.

- Téléversez le document et attendez la fin de son indexation dans un magasin vectoriel.
- Donnez à l’agent un outil File Search associé à ce magasin.
- Demandez une réponse avec des citations. Essayez une question sans rapport pour voir si l’agent suit l’instruction de refuser.
- Supprimez le fichier téléversé, le magasin et la version de l’agent après l’exercice.

## 🎯 Architecture RAG d'entreprise

### Composants centraux d'entreprise
- **Microsoft Foundry** : plateforme d’IA d’entreprise gérée avec sécurité et conformité
- **Agents versionnés** : une définition déclarative d’agent Foundry associe File Search au magasin vectoriel de cette exécution
- **Gestion du magasin vectoriel** : indexation et récupération de documents de niveau entreprise
- **Intégration des identités** : authentification Microsoft Entra ID et contrôle d’accès basé sur les rôles

### Avantages .NET pour l'entreprise
- **Sûreté de Type** : Validation à la compilation pour les opérations RAG et structures de données
- **Performance Asynchrone** : Traitement et recherche dans les documents sans blocage
- **Gestion de la Mémoire** : Utilisation efficace des ressources pour de grandes collections de documents
- **Modèles d’Intégration** : Intégration native des services Azure avec injection de dépendances

## 🏗️ Architecture technique

### Pipeline RAG d'entreprise
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Composants centraux .NET
- **Azure.AI.Projects** : créez un agent versionné et obtenez des clients de fichiers, de magasins vectoriels et de réponses associés au projet.
- **Azure.Identity** : utilisez `AzureCliCredential` après `az login`.
- **Microsoft Agent Framework** : adaptez le client Responses lié à la version à un `AIAgent` et posez la question dans un `AgentSession`.

## 🔧 Fonctionnalités et avantages d'entreprise

Les sections sur la sécurité, la mise à l’échelle et le déploiement décrivent des éléments à prendre en compte pour étendre cet exemple, et non des contrôles mis en œuvre par la démo.

### Sécurité & conformité
- **Intégration de Microsoft Entra ID** : Gestion des identités et authentification d'entreprise
- **Contrôle d'accès basé sur les rôles** : Autorisations précises pour l'accès aux documents et les opérations
- **Protection des données** : Chiffrement au repos et en transit des documents sensibles
- **Journalisation d'audit** : Suivi exhaustif des activités pour répondre aux exigences de conformité

### Performance & Scalabilité
- **Pooling de Connexions** : Gestion efficace des connexions aux services Azure
- **Traitement Asynchrone** : Opérations non-bloquantes pour scénarios à haut débit
- **Stratégies de Cache** : Mise en cache intelligente pour documents fréquemment consultés
- **Répartition de Charge** : Traitement distribué pour déploiements à grande échelle

### Gestion & Surveillance
- **Contrôles de Santé** : Surveillance intégrée des composants du système RAG
- **Métriques de Performance** : Analyses détaillées sur la qualité des recherches et temps de réponse
- **Gestion des Erreurs** : Gestion complète des exceptions avec stratégies de réessai
- **Gestion de la Configuration** : Paramètres spécifiques à l’environnement avec validation

## ⚙️ Prérequis & configuration

Exécutez depuis `05-agentic-rag/code_samples` afin que `document.md` soit résolu. Utilisez un noyau C# (.NET Interactive) pour le notebook. Les packages SDK épinglés marquent certains types Responses et d’outils comme expérimentaux ; les exemples activent explicitement ces diagnostics.

**Environnement de développement :**
- SDK .NET 10 ou version ultérieure
- Visual Studio avec prise en charge de .NET 10 ou VS Code avec l’extension C#
- Abonnement Azure avec accès à Microsoft Foundry

**Packages NuGet requis :**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Environnement et autorisations :** Connectez-vous avec `az login`. Votre identité doit avoir le rôle **Foundry User** sur le projet pour créer la version de l’agent et utiliser File Search. Suivez [Configuration du cours](../../00-course-setup/README.md) pour vérifier l’accès au projet. Définissez ces variables d’environnement ou placez-les dans un fichier `.env` non suivi par Git :

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

Le déploiement doit prendre en charge Responses et File Search. L’application téléverse uniquement le `document.md` fourni, attend la fin de l’indexation, puis interroge la version qu’elle a créée. Elle tente de supprimer cette version, le magasin vectoriel et le fichier téléversé dans `finally`. Si une exécution est interrompue, vérifiez s’il reste des éléments dans le projet.

## 📊 Modèles RAG d'entreprise

### Modèles de gestion documentaire
- **Chargement en masse** : Traitement efficace de grandes collections de documents
- **Mises à jour incrémentielles** : Ajout et modification de documents en temps réel
- **Contrôle de version** : Versionnage des documents et suivi des modifications
- **Gestion des Métadonnées** : Attributs riches et taxonomie des documents

### Modèles de recherche et récupération
- **Recherche Hybride** : Combinaison de recherche sémantique et par mots-clés pour résultats optimaux
- **Recherche Facettée** : Filtrage multidimensionnel et catégorisation
- **Affinage de la Pertinence** : Algorithmes de scoring personnalisés pour besoins spécifiques au domaine
- **Classement des Résultats** : Classement avancé avec intégration de logique métier

### Modèles de sécurité
- **Sécurité au niveau du document** : Contrôle d’accès précis par document
- **Classification des Données** : Étiquetage automatique de la sensibilité et protection
- **Pistes d’Audit** : Journalisation complète de toutes les opérations RAG
- **Protection de la Vie Privée** : Détection et anonymisation des informations personnelles (PII)

## 🔒 Fonctionnalités de sécurité d’entreprise

### Authentification & Autorisation
`AIProjectClient` utilise votre identité Azure CLI. Les attributions de rôles du projet, et non les instructions de l’invite, déterminent qui peut créer des agents ou lire les fichiers téléversés.

### Protection des données
- **Chiffrement**: Chiffrement de bout en bout des documents et des index de recherche
- **Contrôles d’accès**: Intégration à Microsoft Entra ID pour les autorisations des utilisateurs et des groupes
- **Résidence des données**: Contrôles de l’emplacement géographique des données pour la conformité
- **Sauvegarde et récupération**: Fonctionnalités automatisées de sauvegarde et de reprise après sinistre

## 📈 Optimisation de la performance

### Modèles de traitement asynchrone
```csharp
// Efficient async document processing
await foreach (var document in documentStream.AsAsyncEnumerable())
{
    await ProcessDocumentAsync(document, cancellationToken);
}
```

### Gestion de la mémoire
- **Traitement en streaming** : Gestion des gros documents sans problème de mémoire
- **Pooling de ressources** : Réutilisation efficace des ressources coûteuses
- **Collecte des déchets** : Modèles optimisés d’allocation mémoire
- **Gestion des connexions** : Cycle de vie adéquat des connexions aux services Azure

### Stratégies de cache
- **Mise en cache des requêtes** : Mise en cache des recherches fréquemment exécutées
- **Mise en cache documentaire** : Cache en mémoire pour documents chauds
- **Mise en cache des index** : Mise en cache optimisée des index vectoriels
- **Mise en cache des résultats** : Caching intelligent des réponses générées

## 📊 Cas d’utilisation d’entreprise

### Gestion des connaissances
- **Wiki d’entreprise** : Recherche intelligente à travers les bases de connaissances de l’entreprise
- **Politiques & Procédures** : Conformité automatisée et orientation des procédures
- **Matériel de formation** : Assistance intelligente en apprentissage et développement
- **Bases de données de recherche** : Systèmes d’analyse de publications académiques et de recherche

### Support client
- **Base de connaissances support** : Réponses automatisées du service client
- **Documentation produit** : Recherche intelligente d’informations produit
- **Guides de dépannage** : Assistance contextuelle à la résolution de problèmes
- **Systèmes FAQ** : Génération dynamique de FAQ à partir de collections documentaires

### Conformité réglementaire
- **Analyse de documents juridiques** : Intelligence des contrats et documents légaux
- **Surveillance de conformité** : Contrôle automatisé de la conformité réglementaire
- **Évaluation des risques** : Analyse et rapport des risques basés sur les documents
- **Support d’audit** : Découverte intelligente documentaire pour audits

## 🚀 Déploiement en production

### Surveillance & observabilité
- **Application Insights** : Télémétrie détaillée et surveillance des performances
- **Métriques personnalisées** : Suivi des KPI métier et alertes
- **Tracing distribué** : Suivi complet des requêtes à travers les services
- **Tableaux de bord de santé** : Visualisation en temps réel de la santé système et des performances

### Scalabilité & fiabilité
- **Mise à l’échelle automatique** : Adaptation automatique basée sur la charge et métriques de performance
- **Haute disponibilité** : Déploiement multi-régions avec capacités de bascule
- **Tests de charge** : Validation de performance sous conditions de charge d’entreprise
- **Reprise après sinistre** : Procédures automatisées de sauvegarde et de restauration

Prêt à construire des systèmes RAG d’entreprise capables de gérer des documents sensibles à grande échelle ? Architecturons ensemble des systèmes de connaissances intelligents pour l’entreprise ! 🏢📖✨

## Implémentation du code

[Édition Notebook](./05-dotnet-agent-framework.ipynb) · [Application basée sur des fichiers](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

Pour exécuter l’exemple :

```bash
# Rendre le script exécutable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Exécuter l'application .NET fichier unique
./05-dotnet-agent-framework.cs
```

Ou utilisez `dotnet run` directement :

```bash
dotnet run 05-dotnet-agent-framework.cs
```

Le code démontre :

1. **Installation des packages** : Installation des packages NuGet requis pour Azure AI Agents
2. **Configuration de l’environnement** : Chargement des paramètres du point de terminaison Microsoft Foundry et modèle
3. **Chargement de documents** : Téléversement d’un document pour traitement RAG
4. **Création du stockage vectoriel** : Création d’un magasin vectoriel pour la recherche sémantique
5. **Configuration de l’agent** : Configuration d’un agent IA avec capacités de recherche fichier
6. **Exécution des requêtes** : Exécution de requêtes sur le document téléversé

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->