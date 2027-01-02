# Foundry IQ (Azure AI Search) Guide de configuration

Ce guide configure un service et un index Azure AI Search pour les exemples de recherche directe du cours. Le nom actuel du produit est **Foundry IQ (Azure AI Search)**. La connexion d’un index en tant qu’outil géré d’agent Foundry est une intégration distincte ; consultez le [guide de l’outil Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Prérequis

Avant de commencer, assurez-vous de disposer des éléments suivants :

- Un abonnement Azure. Si vous n’en avez pas, vous pouvez créer un compte gratuit à l’adresse [Compte Azure gratuit](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## Étape 1 : Créer un compte de stockage Azure

1. Suivez cette instruction, [Créer un compte de stockage Azure](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal), pour créer un nouveau compte de stockage Azure.
   **REMARQUE**: Assurez-vous que le type de compte de stockage est Standard General Purpose V2.

## Étape 2 : Créer un service Foundry IQ (Azure AI Search) de recherche

1. Connectez-vous au [portail Azure](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. Dans le volet de navigation de gauche, cliquez sur **Créer une ressource**.
3. Dans la zone de recherche, saisissez « Azure AI Search » et sélectionnez **Azure AI Search** dans la liste des résultats.
4. Cliquez sur le bouton **Créer** .
5. Dans l’onglet **Principes de base** , indiquez les informations suivantes :
   - **Abonnement**: Sélectionnez votre abonnement Azure.
   - **Groupe de ressources**: Créez un groupe de ressources ou sélectionnez-en un existant.
   - **Nom de la ressource**: Saisissez un nom unique pour votre service de recherche.
   - **Région**: Sélectionnez la région la plus proche de vos utilisateurs.
   - **Niveau tarifaire**: Choisissez un niveau tarifaire adapté à vos besoins. Vous pouvez commencer avec le niveau Gratuit pour effectuer des tests.
6. Cliquez sur **Vérifier + créer**.
7. Vérifiez les paramètres, puis cliquez sur **Créer** pour créer le service de recherche.

## Étape 3 : Prise en main de Foundry IQ (Azure AI Search)

1. Une fois le déploiement terminé, accédez à votre service de recherche dans le portail Azure.
2. Dans le volet de présentation du service de recherche, copiez l’URL. Elle devrait ressembler à `https://<service-name>.search.windows.net`.
3. **(Recommandé)** Activez l’accès sans clé avec Microsoft Entra ID (RBAC) comme indiqué à l’étape 4 ci-dessous — aucune clé n’est nécessaire. Les exemples de ce guide créent/mettent à jour les index et chargent des documents, ce qui nécessite les rôles **Search Service Contributor** et **Search Index Data Contributor** ou, pour l’authentification par clé, le rôle (clé d’administration principale **— et non la clé de requête** . Si vous ne pouvez pas utiliser RBAC, ouvrez uniquement le volet)Paramètres **Clés > et copiez la** clé d’administration principale **.**.
4. Suivez les étapes de la [documentation de démarrage rapide](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) pour créer un index, charger des données et effectuer une recherche.

## Étape 4 : Utiliser les outils Azure AI Search

Azure AI Search s’intègre à divers outils pour améliorer vos capacités de recherche. Vous pouvez utiliser Azure CLI, le SDK Python, le SDK .NET et d’autres outils pour effectuer des configurations et des opérations avancées.

### Utilisation d’Azure CLI

1. Installez Azure CLI en suivant les instructions à l’adresse [Installer Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. Connectez-vous à Azure CLI à l’aide de la commande :

   ```bash
   az login
   ```
3. **(Recommandé) Activez l’accès sans clé avec Microsoft Entra ID (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    Lorsque RBAC est activé, les exemples du SDK Python et .NET ci-dessous s’authentifient avec `DefaultAzureCredential`, qui utilise votre `az login` session pendant le développement local — aucune clé d’administration n’est nécessaire. Consultez [Se connecter à Azure AI Search à l’aide de rôles](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Solution de secours) Authentification par clé** — à utiliser uniquement si vous ne pouvez pas utiliser RBAC ; dans ce cas, stockez également la clé d’administration :

#### Stockez le point de terminaison et la clé API de l’instance Azure AI Search dans des variables d’environnement.

   * **zsh / bash**
     ```bash
     # az search service show has no "endpoint" field; build the URL from the service name.
     export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
     export AZURE_SEARCH_API_KEY=$(az search admin-key show -g <resource-group> --service-name <service-name> --query "primaryKey" -o tsv)
     ```

   * **PowerShell**
     ```powershell
     # az search service show has no "endpoint" field; build the URL from the service name.
     $env:AZURE_SEARCH_SERVICE_ENDPOINT = "https://<service-name>.search.windows.net"
     $env:AZURE_SEARCH_API_KEY = $(az search admin-key show -g <resource-group> --service-name <service-name> --query "primaryKey" -o tsv)
     ```

### Utilisation du SDK Python

1. Installez la bibliothèque cliente Azure Cognitive Search et Azure Identity pour Python :

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. Utilisez le code Python suivant pour créer un index et charger des documents :

    ```python
    import os
    from azure.identity import DefaultAzureCredential
    from azure.search.documents import SearchClient
    from azure.search.documents.indexes import SearchIndexClient
    from azure.search.documents.indexes.models import SearchIndex, SimpleField, edm

    service_endpoint = os.getenv("AZURE_SEARCH_SERVICE_ENDPOINT")
    index_name = "sample-index"

    # Keyless (recommended): uses your `az login` identity via Entra ID RBAC.
    # Requires the "Search Service Contributor" and "Search Index Data Contributor" roles.
    credential = DefaultAzureCredential()
    # Fallback (key-based auth):
    # from azure.core.credentials import AzureKeyCredential
    # credential = AzureKeyCredential(os.getenv("AZURE_SEARCH_API_KEY"))
    index_client = SearchIndexClient(service_endpoint, credential)

    fields = [
        SimpleField(name="id", type=edm.String, key=True),
        SimpleField(name="content", type=edm.String, searchable=True),
    ]

    index = SearchIndex(name=index_name, fields=fields)

    index_client.create_index(index)

    search_client = SearchClient(service_endpoint, index_name, credential)

    documents = [
        {"id": "1", "content": "Hello world"},
        {"id": "2", "content": "Azure Cognitive Search"}
    ]

    search_client.upload_documents(documents)
    ```

### Utilisation du SDK .NET

1. Avec le SDK .NET 10, exécutez la commande suivante pour créer un index et charger des documents :

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    L’exemple .NET utilise `DefaultAzureCredential`, qui peut utiliser votre connexion Azure CLI depuis `az login` pendant le développement local.

2. Consultez [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) pour connaître les packages épinglés, le schéma d’index, le chargement de documents et l’authentification facultative par clé.

Pour obtenir des informations plus détaillées, consultez la documentation suivante :

- [Créer un service Foundry IQ (Azure AI Search) de recherche](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Prise en main de Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Outil Foundry IQ (Azure AI Search) pour les agents](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Conclusion

Vous avez correctement configuré Azure AI Search à l’aide du portail Azure et intégré des outils. Vous pouvez maintenant explorer des fonctionnalités plus avancées d’Azure AI Search afin d’améliorer vos solutions de recherche.

Pour obtenir de l’aide supplémentaire, consultez la [documentation Foundry IQ (Azure AI Search) .](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->