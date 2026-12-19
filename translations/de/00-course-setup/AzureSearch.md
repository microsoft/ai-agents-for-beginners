# Foundry IQ (Azure AI Search) Einrichtungsleitfaden

In dieser Anleitung wird ein Azure AI Search-Dienst und -Index für die Beispiele zur direkten Suche im Kurs konfiguriert. Der aktuelle Produktname lautet **Foundry IQ (Azure AI Search)**. Das Einbinden eines Index als verwaltetes Foundry-Agent-Tool ist eine separate Integration. Weitere Informationen finden Sie in der [Anleitung zu Foundry IQ-Tools](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Voraussetzungen

Stellen Sie vor dem Beginn sicher, dass Folgendes vorhanden ist:

- Ein Azure-Abonnement. Wenn Sie noch kein Azure-Abonnement haben, können Sie unter [Kostenloses Azure-Konto](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## Schritt 1: Azure Storage-Konto erstellen

1. Befolgen Sie diese Anleitung, [Azure Storage-Konto erstellen](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal), um ein neues Azure Storage-Konto zu erstellen.
   **HINWEIS**: Achten Sie darauf, dass der Typ des Storage-Kontos „Standard General Purpose V2“ ist.

## Schritt 2: Foundry IQ (Azure AI Search) Dienst erstellen

1. Melden Sie sich beim [Azure-Portal](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. Klicken Sie im linken Navigationsbereich auf **Ressource erstellen**.
3. Geben Sie in das Suchfeld „Azure AI Search“ ein und wählen Sie **Azure AI Search** aus der Ergebnisliste aus.
4. Klicken Sie auf die Schaltfläche **Erstellen** .
5. Geben Sie auf der Registerkarte **Grundlagen** die folgenden Informationen ein:
   - **Abonnement**: Wählen Sie Ihr Azure-Abonnement aus.
   - **Ressourcengruppe**: Erstellen Sie eine neue Ressourcengruppe oder wählen Sie eine vorhandene aus.
   - **Ressourcenname**: Geben Sie einen eindeutigen Namen für Ihren Suchdienst ein.
   - **Region**: Wählen Sie die Region aus, die Ihren Benutzern am nächsten liegt.
   - **Tarif**: Wählen Sie einen Tarif aus, der Ihren Anforderungen entspricht. Zum Testen können Sie mit dem kostenlosen Tarif beginnen.
6. Klicken Sie auf **Überprüfen + erstellen**.
7. Überprüfen Sie die Einstellungen und klicken Sie auf **Erstellen** , um den Suchdienst zu erstellen.

## Schritt 3: Einstieg in Foundry IQ (Azure AI Search)

1. Wechseln Sie nach Abschluss der Bereitstellung im Azure-Portal zu Ihrem Suchdienst.
2. Kopieren Sie im Übersichtsbereich des Suchdiensts die URL. Sie sollte etwa so aussehen: `https://<service-name>.search.windows.net`.
3. **(Empfohlen)** Aktivieren Sie den schlüssellosen Zugriff mit Microsoft Entra ID (RBAC) wie in Schritt 4 unten gezeigt – dafür ist kein Schlüssel erforderlich. Die Beispiele in dieser Anleitung erstellen/und aktualisieren Indizes und laden Dokumente hoch; dafür sind die Rollen **Search Service Contributor** und **Search Index Data Contributor** erforderlich (oder bei schlüsselbasierter Authentifizierung der **primäre Administratorschlüssel** – nicht der Abfrageschlüssel). Wenn Sie RBAC nicht verwenden können, öffnen Sie nur dann den Bereich **Einstellungen > Schlüssel** und kopieren Sie den **primären Administratorschlüssel**.
4. Befolgen Sie die Schritte auf der Seite [Schnellstartanleitung](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) , um einen Index zu erstellen, Daten hochzuladen und eine Suche durchzuführen.

## Schritt 4: Azure AI Search-Tools verwenden

Azure AI Search lässt sich in verschiedene Tools integrieren, um Ihre Suchfunktionen zu erweitern. Für erweiterte Konfigurationen und Vorgänge können Sie Azure CLI, das Python SDK, das .NET SDK und weitere Tools verwenden.

### Azure CLI verwenden

1. Installieren Sie Azure CLI gemäß den Anweisungen unter [Azure CLI installieren](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. Melden Sie sich mit folgendem Befehl bei Azure CLI an:

   ```bash
   az login
   ```
3. **(Empfohlen) Aktivieren Sie den schlüssellosen Zugriff mit Microsoft Entra ID (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    Bei aktiviertem RBAC authentifizieren sich die Python- und .NET-SDK-Beispiele unten mit `DefaultAzureCredential`, das Ihre `az login` Sitzung während der lokalen Entwicklung verwendet – ein Administratorschlüssel ist nicht erforderlich. Siehe [Verbindung mit Azure AI Search mithilfe von Rollen herstellen](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Fallback) Schlüsselbasierte Authentifizierung** – nur wenn Sie RBAC nicht verwenden können; speichern Sie dann auch den Administratorschlüssel:

#### Speichern Sie sowohl den Endpunkt als auch den API-Schlüssel für die Azure AI Search-Instanz in Umgebungsvariablen.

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

### Python SDK verwenden

1. Installieren Sie die Azure Cognitive Search-Clientbibliothek und Azure Identity für Python:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. Verwenden Sie den folgenden Python-Code, um einen Index zu erstellen und Dokumente hochzuladen:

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

### .NET SDK verwenden

1. Führen Sie mit dem .NET 10 SDK den folgenden Befehl aus, um einen Index zu erstellen und Dokumente hochzuladen:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    Das .NET-Beispiel verwendet `DefaultAzureCredential`, das Ihre Azure-CLI-Anmeldung über `az login` während der lokalen Entwicklung verwenden kann.

2. Siehe [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) für die festgelegten Pakete, das Indexschema, das Hochladen von Dokumenten und die optionale schlüsselbasierte Authentifizierung.

Weitere Informationen finden Sie in der folgenden Dokumentation:

- [Einen Foundry IQ (Azure AI Search) Dienst erstellen](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Einstieg in Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Foundry IQ (Azure AI Search) Tool für Agenten](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Fazit

Sie haben Azure AI Search erfolgreich über das Azure-Portal eingerichtet und Tools integriert. Nun können Sie weitere erweiterte Funktionen und Möglichkeiten von Azure AI Search erkunden, um Ihre Suchlösungen zu verbessern.

Weitere Unterstützung finden Sie in der [Foundry IQ (Azure AI Search) Dokumentation](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->