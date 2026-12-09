# Einrichtungsleitfaden für Foundry IQ (Azure AI Search)

Dieser Leitfaden konfiguriert einen Azure AI Search-Dienst und -Index für die Beispiele zur direkten Suche im Kurs. Der aktuelle Produktname lautet **Foundry IQ (Azure AI Search)**. Das Verbinden eines Index als verwaltetes Foundry-Agententool ist eine separate Integration. Weitere Informationen finden Sie im [Leitfaden zum Foundry IQ-Tool](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Voraussetzungen

Stellen Sie vor dem Start sicher, dass Folgendes vorhanden ist:

- Ein Azure-Abonnement. Wenn Sie noch kein Azure-Abonnement haben, können Sie unter [Kostenloses Azure-Konto](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691) ein kostenloses Konto erstellen.

## Schritt 1: Azure Storage-Konto erstellen

1. Befolgen Sie diese Anleitung: [Ein Azure-Speicherkonto erstellen](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal), um ein neues Azure Storage-Konto zu erstellen.
   **HINWEIS**: Stellen Sie sicher, dass es sich beim Storage-Konto um ein Konto des Typs „Standard General Purpose V2“ handelt.

## Schritt 2: Foundry IQ-Dienst (Azure AI Search) erstellen

1. Melden Sie sich beim [Azure-Portal](https://portal.azure.com/?wt.mc_id=studentamb_258691) an.
2. Klicken Sie im linken Navigationsbereich auf **Ressource erstellen**.
3. Geben Sie in das Suchfeld „Azure AI Search“ ein und wählen Sie in der Ergebnisliste **Azure AI Search** aus.
4. Klicken Sie auf die Schaltfläche **Erstellen**.
5. Geben Sie auf der Registerkarte **Grundlagen** die folgenden Informationen an:
   - **Abonnement**: Wählen Sie Ihr Azure-Abonnement aus.
   - **Ressourcengruppe**: Erstellen Sie eine neue Ressourcengruppe oder wählen Sie eine vorhandene aus.
   - **Ressourcenname**: Geben Sie einen eindeutigen Namen für Ihren Suchdienst ein.
   - **Region**: Wählen Sie die Region aus, die Ihren Benutzern am nächsten liegt.
   - **Tarif**: Wählen Sie einen Tarif aus, der Ihren Anforderungen entspricht. Zum Testen können Sie mit dem kostenlosen Tarif beginnen.
6. Klicken Sie auf **Überprüfen + erstellen**.
7. Überprüfen Sie die Einstellungen und klicken Sie auf **Erstellen**, um den Suchdienst zu erstellen.

## Schritt 3: Erste Schritte mit Foundry IQ (Azure AI Search)

1. Wechseln Sie nach Abschluss der Bereitstellung im Azure-Portal zu Ihrem Suchdienst.
2. Kopieren Sie im Übersichtsbereich des Suchdiensts die URL. Sie sollte etwa so aussehen: `https://<service-name>.search.windows.net`.
3. **(Empfohlen)** Aktivieren Sie wie unten in Schritt 4 gezeigt den schlüssellosen Zugriff mit Microsoft Entra ID (RBAC) – dafür wird kein Schlüssel benötigt. Mit den Beispielen in diesem Leitfaden werden Indizes erstellt/aktualisiert und Dokumente hochgeladen. Dafür sind die Rollen **Search Service Contributor** und **Search Index Data Contributor** erforderlich (oder bei schlüsselbasierter Authentifizierung der **primäre Administratorschlüssel** – nicht der Abfrageschlüssel). Nur wenn Sie RBAC nicht verwenden können, öffnen Sie den Bereich **Einstellungen > Schlüssel** und kopieren Sie den **primären Administratorschlüssel**.
4. Befolgen Sie die Schritte auf der Seite [Schnellstartanleitung](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new), um einen Index zu erstellen, Daten hochzuladen und eine Suche durchzuführen.

## Schritt 4: Azure AI Search-Tools verwenden

Azure AI Search lässt sich mit verschiedenen Tools integrieren, um Ihre Suchfunktionen zu erweitern. Für erweiterte Konfigurationen und Vorgänge können Sie Azure CLI, das Python SDK, das .NET SDK und weitere Tools verwenden.

### Azure CLI verwenden

1. Installieren Sie Azure CLI gemäß den Anweisungen unter [Azure CLI installieren](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. Melden Sie sich mit folgendem Befehl bei Azure CLI an:

   ```bash
   az login
   ```
3. **(Empfohlen) Schlüssellosen Zugriff mit Microsoft Entra ID (RBAC) aktivieren:**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    Wenn RBAC aktiviert ist, authentifizieren sich die Python- und .NET-SDK-Beispiele unten mit `DefaultAzureCredential`, das während der lokalen Entwicklung Ihre `az login`-Sitzung verwendet – ein Administratorschlüssel ist nicht erforderlich. Weitere Informationen finden Sie unter [Verbindung mit Azure AI Search mithilfe von Rollen herstellen](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Fallback) Schlüsselbasierte Authentifizierung** – nur wenn Sie RBAC nicht verwenden können, speichern Sie auch den Administratorschlüssel:

#### Endpunkt und API-Schlüssel für die Azure AI Search-Instanz als Umgebungsvariablen speichern.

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

    Das .NET-Beispiel verwendet `DefaultAzureCredential`, das während der lokalen Entwicklung Ihre Azure CLI-Anmeldung aus `az login` nutzen kann.

2. Unter [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) finden Sie die festgelegten Pakete, das Indexschema, den Dokumentupload und die optionale schlüsselbasierte Authentifizierung.

Ausführlichere Informationen finden Sie in der folgenden Dokumentation:

- [Foundry IQ-Dienst (Azure AI Search) erstellen](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Erste Schritte mit Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Foundry IQ-Tool (Azure AI Search) für Agents](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Fazit

Sie haben Azure AI Search erfolgreich über das Azure-Portal eingerichtet und Tools integriert. Sie können jetzt weitere erweiterte Funktionen und Möglichkeiten von Azure AI Search erkunden, um Ihre Suchlösungen zu verbessern.

Weitere Unterstützung finden Sie in der [Dokumentation zu Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->