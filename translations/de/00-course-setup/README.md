# Kurseinrichtung

## Einführung

In dieser Lektion erfahren Sie, wie Sie die Codebeispiele dieses Kurses ausführen.

## Mit anderen Lernenden austauschen und Hilfe erhalten

Bevor Sie Ihr Repository klonen, treten Sie dem [Discord-Kanal AI Agents For Beginners](https://aka.ms/ai-agents/discord) bei, um Hilfe bei der Einrichtung zu erhalten, Fragen zum Kurs zu stellen oder sich mit anderen Lernenden auszutauschen.

## Dieses Repository klonen oder forken

Klonen oder forken Sie zunächst das GitHub-Repository. Dadurch erhalten Sie eine eigene Version des Kursmaterials, sodass Sie den Code ausführen, testen und anpassen können!

Klicken Sie dazu auf den Link, um <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">das Repository zu forken</a>

Sie sollten nun unter dem folgenden Link Ihre eigene geforkte Version dieses Kurses finden:

![Geforktes Repository](../../../translated_images/de/forked-repo.33f27ca1901baa6a.webp)

### Shallow Clone (für den Workshop empfohlen / Codespaces)

  >Das vollständige Repository kann groß sein (~3 GB) wenn Sie den gesamten Verlauf und alle Dateien herunterladen. Wenn Sie nur am Workshop teilnehmen oder nur wenige Lektionsordner benötigen, lädt ein Shallow Clone (oder ein Sparse Clone) deutlich weniger Daten herunter.

#### Schneller Shallow Clone – minimaler Verlauf, alle Dateien

Ersetzen Sie `<your-username>` in den folgenden Befehlen durch die URL Ihres Forks (oder auf Wunsch durch die URL des ursprünglichen Repositorys).

Um nur den neuesten Commit zu klonen (geringer Download):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Um einen bestimmten Branch zu klonen:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Partieller (Sparse) Clone – minimale Blobs und nur ausgewählte Ordner

Dies verwendet einen Partial Clone und Sparse Checkout (erfordert Git 2.25+; empfohlen wird eine aktuelle Git-Version mit Unterstützung für Partial Clone):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Wechseln Sie in den Repository-Ordner:

```bash
cd ai-agents-for-beginners
```

Geben Sie dann an, welche Ordner Sie benötigen (das folgende Beispiel zeigt zwei Ordner):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Wenn Sie nach dem Klonen und Prüfen nur die Dateien benötigen und Speicherplatz freigeben möchten (kein Git-Verlauf), löschen Sie die Repository-Metadaten (💀 nicht rückgängig zu machen – Sie verlieren sämtliche Git-Funktionen):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### GitHub Codespaces verwenden (empfohlen, um große lokale Downloads zu vermeiden)

- Erstellen Sie über die [GitHub-Oberfläche](https://github.com/codespaces).  

- Führen Sie im Terminal des neu erstellten Codespace einen der obigen Shallow-/Sparse-Clone-Befehle aus, um nur die benötigten Lektionsordner in den Codespace-Arbeitsbereich zu übernehmen.
- Optional: Entfernen Sie nach dem Klonen in Codespaces .git, um zusätzlichen Speicherplatz freizugeben (siehe Löschbefehle oben).
- Hinweis: Wenn Sie das Repository lieber direkt in Codespaces öffnen (ohne zusätzliches Klonen), beachten Sie, dass Codespaces die Devcontainer-Umgebung erstellt und möglicherweise trotzdem mehr bereitstellt, als Sie benötigen.

#### Tipps

- Ersetzen Sie die Clone-URL immer durch die Ihres Forks, wenn Sie Änderungen vornehmen/committen möchten.
- Wenn Sie später mehr Verlauf oder Dateien benötigen, können Sie diese abrufen oder sparse-checkout anpassen, um weitere Ordner einzubeziehen.

## Den Code ausführen

Dieser Kurs bietet eine Reihe von Jupyter-Notebooks, mit denen Sie praktische Erfahrungen beim Erstellen von KI-Agenten sammeln können.

Die Foundry-Notebooks verwenden das **Microsoft Agent Framework (MAF)**. `FoundryChatClient` sendet Anfragen an die **Responses API Ihres Foundry-Projekts**. Der Agent und seine Python-Tools werden im Kernel ausgeführt; der Aufruf von `as_agent()` veröffentlicht keinen gehosteten Agenten.

Die folgenden Anweisungen gelten für die `*-python-agent-framework.ipynb` Notebooks. Andere Python-Beispiele, einschließlich der separaten Azure OpenAI- und lokalen Modell-Notebooks, haben eigene Voraussetzungen.

## Voraussetzungen

- Python 3.12+
  - **HINWEIS**: Falls Python 3.12 nicht installiert ist, installieren Sie es. Erstellen Sie anschließend Ihre virtuelle Umgebung mit python3.12, damit die richtigen Versionen aus der Datei requirements.txt installiert werden.
  
    >Beispiel

    Verzeichnis für die virtuelle Python-Umgebung erstellen:

    ```bash
    python -m venv venv
    ```

    Aktivieren Sie anschließend die virtuelle Umgebung für:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: Installieren Sie für die Beispielprogramme mit .NET das [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) oder eine neuere Version. Überprüfen Sie anschließend die installierte .NET SDK-Version:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** – Für die Authentifizierung erforderlich. Installieren Sie sie über [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure-Abonnement** – Für den Zugriff auf Microsoft Foundry und Microsoft Foundry Agent Service.
- **Microsoft Foundry-Projekt** – Ein Projekt mit einem bereitgestellten Modell (z. B. `gpt-5-mini`). Siehe [Schritt 1](#step-1-create-a-microsoft-foundry-project) unten.

Im Stammverzeichnis dieses Repositorys befindet sich eine `requirements.txt` Datei, die alle zum Ausführen der Codebeispiele erforderlichen Python-Pakete enthält.

Sie können sie installieren, indem Sie den folgenden Befehl im Terminal im Stammverzeichnis des Repositorys ausführen:

```bash
pip install -r requirements.txt
```

Wir empfehlen, eine virtuelle Python-Umgebung zu erstellen, um Konflikte und Probleme zu vermeiden.

## VSCode einrichten

Stellen Sie sicher, dass Sie in VSCode die richtige Python-Version verwenden.

![Bild](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Microsoft Foundry und Microsoft Foundry Agent Service einrichten

### Schritt 1: Ein Microsoft Foundry-Projekt erstellen

Sie benötigen ein Microsoft Foundry- **Projekt** mit einem bereitgestellten Modell, um die Notebooks auszuführen. Wenn Sie bereits Zugriff auf ein solches Projekt haben, fahren Sie mit Schritt 2 fort. Erstellen Sie andernfalls das Projekt in der aktuellen Microsoft Foundry-Oberfläche; ein Hub ist nicht erforderlich.

1. Rufen Sie [ai.azure.com](https://ai.azure.com) auf und melden Sie sich mit Ihrem Azure-Konto an.
2. Wählen Sie **Create project** und folgen Sie den Anweisungen, um Ihr Projekt zu erstellen.
3. Navigieren Sie im Projekt zu **Build** → **Models**, wählen Sie ein unterstütztes Modell aus und stellen Sie es bereit.

### Schritt 2: Projektendpunkt und Modellbereitstellungsnamen abrufen

In Ihrem Projekt im Microsoft Foundry-Portal:

- **Projektendpunkt** – Rufen Sie die Seite **Overview** auf und kopieren Sie die Endpunkt-URL.

![Projektverbindungszeichenfolge](../../../translated_images/de/project-endpoint.8cf04c9975bbfbf1.webp)

- **Modellbereitstellungsname** – Navigieren Sie zu **Build** → **Models**, wählen Sie Ihr bereitgestelltes Modell aus und notieren Sie dessen Bereitstellungsnamen.

### Schritt 3: Bei Azure anmelden mit `az login`

Führen Sie `az login` in einem Terminal aus, und zwar **auf dem Rechner oder im Codespace, auf dem Ihr Jupyter-Kernel läuft**. Wählen Sie das Abonnement aus, das das Projekt aus Schritt 1 enthält.

#### Persönliche Microsoft-Konten

Ein persönliches Microsoft-Konto (wie `@hotmail.com` oder `@outlook.com`) mit einem kostenlosen Azure-Abonnement oder einem nutzungsbasierten Abonnement kann diese Notebooks verwenden. Sie benötigen **kein** Geschäfts-, Schul- oder Unikonto und keinen neuen Mandanten. Ihr Abonnement ist bereits einem Microsoft Entra-Mandanten zugeordnet, der häufig **Default Directory**. heißt. Sie benötigen weiterhin eine verfügbare Modellbereitstellung und ein Kontingent; Modellaufrufe können Kosten verursachen.

Wechseln Sie im Azure-Portal zu dem Verzeichnis, das Ihr Abonnement enthält, und kopieren Sie **Microsoft Entra ID → Overview → Tenant ID**. Wenn in der CLI bereits das richtige Abonnement ausgewählt ist, liefert `az account show --query tenantId -o tsv` dieselbe ID. Ersetzen Sie die folgenden Platzhalter (einschließlich der spitzen Klammern):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Warum `az login`?** Diese Notebooks verwenden `AzureCliCredential` und damit die von Ihnen gewählte CLI-Identität statt eines anderen, von Ihrem Editor zwischengespeicherten Kontos. Ein Modell-API-Schlüssel ist nicht erforderlich. Normalerweise übergeben Sie **nicht** den Parameter `--scope`: Das SDK fordert ein Token für den Dienst an. Wenn die CLI Sie ausdrücklich auffordert, sich erneut für die Foundry-Zielgruppe anzumelden, verwenden Sie `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Behalten Sie das Präfix `https://` bei.

#### Der lernenden Person Zugriff auf das Projekt gewähren

Verwenden Sie zum Ausführen dieser Notebooks mit einer vorhandenen Bereitstellung die Rolle **Foundry User** (früher **Azure AI User**) für das **Foundry-Projekt**, oder gleichwertige Datenebenenberechtigungen, die von der übergeordneten Ressource geerbt werden. Diese Rolle unterstützt Projektinferenzen und das Erstellen von Agenten. Die Berechtigung zum Anzeigen oder Verwalten der Azure-Ressource allein gewährt keinen Zugriff auf die Datenebene. Das Erstellen eines Projekts und das Bereitstellen eines Modells in Schritt 1 sind separate administrative Aufgaben.

Überprüfen Sie in der **Zugriffssteuerung (IAM)**, des Projekts den Zugriff der lernenden Person, bevor Sie eine Rolle hinzufügen. Bitten Sie bei Bedarf eine Person, die in diesem Bereich Rollen zuweisen darf (beispielsweise einen **Owner** in diesem Bereich) den folgenden Befehl auszuführen. Verwenden Sie die **Benutzerobjekt-ID der lernenden Person im Mandanten des Projekts**, nicht ihre E-Mail-Adresse, Mandanten-ID oder Abonnement-ID. Die lernende Person kann sie nach der Anmeldung mit `az ad signed-in-user show --query id -o tsv`abrufen. Kopieren Sie die vollständige Azure- **Ressourcen-ID** (endet auf `/accounts/<account>/projects/<project>`) aus den Portaleigenschaften des Projekts; sie ist **nicht** der HTTPS-Endpunkt.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Dies ist die stabile Rollen-ID, die in [Microsoft Learn: rollenbasierte Zugriffssteuerung für Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)empfohlen wird. Es kann einige Minuten dauern, bis eine neue Zuweisung wirksam wird.

### Schritt 4: Erstellen Sie Ihre `.env` Datei

Kopieren Sie die Beispieldatei:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

Öffnen Sie `.env` und tragen Sie diese beiden Werte ein:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Variable | Fundort |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry-Portal → Ihr Projekt → Seite **Overview** des Projekts |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry-Portal → **Build** → **Models** → Bereitstellungsname Ihres bereitgestellten Modells |
| `AZURE_TENANT_ID` (optional) | Setzen Sie diesen Wert auf die Mandanten-ID aus Schritt 3, um Tokenanforderungen auf das Verzeichnis des Projekts festzulegen. Lassen Sie ihn leer, um das aktive CLI-Verzeichnis zu verwenden. |

Das genügt für die meisten Lektionen! Die Notebooks authentifizieren sich automatisch über Ihre `az login` Sitzung.

### Schritt 5: Python-Abhängigkeiten installieren

```bash
pip install -r requirements.txt
```

Führen Sie dies in der zuvor erstellten virtuellen Umgebung aus und wählen Sie diese anschließend als Jupyter-Kernel des Notebooks aus.

### Einrichtung überprüfen

- [ ] Führen Sie `az account show` in der Umgebung des Kernels aus. Vergleichen Sie `tenantId` und das Abonnement `id` mit dem Verzeichnis und dem Abonnement, die im Azure-Portal für das Foundry-Projekt angezeigt werden.
- [ ] Führen Sie `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`aus. Ein Zeitstempel bedeutet, dass Entra ein Foundry-Token ausgestellt hat; die Abfrage vermeidet die Ausgabe des Tokens selbst. Dadurch werden die Projektberechtigungen **nicht** geprüft.
- [ ] Öffnen Sie die Foundry-Ressource und das Projekt dieses Abonnements. Vergleichen Sie dort **Overview → Project endpoint** mit `AZURE_AI_PROJECT_ENDPOINT` in Ihrer Datei `.env`, einschließlich des Konto-Hostnamens und `/api/projects/<project-name>`. Prüfen Sie den Bereitstellungsnamen im selben Projekt. Die URL allein identifiziert weder das Abonnement noch den Mandanten.
- [ ] Starten Sie nach `az login`, `az account set` oder einer Änderung an `.env` den Jupyter-Kernel neu und führen Sie das Notebook ab der ersten Zelle aus. Die Vorabprüfung kontrolliert die Konfiguration und den Tokenabruf; die erste Ausführung des Agenten prüft den Dienstzugriff. Geben Sie keine Tokens oder ungeschwärzten Kontoausgaben weiter, wenn Sie um Hilfe bitten.

## Optionale Einrichtung: Foundry IQ (Azure AI Search; Lektionen 5 und 16)

Die Lektionen 5 und 16 verwenden standardmäßig eine **In-Memory-Wissensdatenbank** . Lektion 5 kontaktiert niemals einen Search-Dienst. Lektion 16 wechselt nur dann zu einem vorhandenen Index, wenn **sowohl** `AZURE_SEARCH_SERVICE_ENDPOINT` als auch `AZURE_SEARCH_API_KEY` gesetzt sind. Da nur Abfragen an den Index erfolgen, verwenden Sie einen **Abfrageschlüssel**, keinen Administratorschlüssel. Die Indexfelder finden Sie in den [Voraussetzungen für Lektion 16](../16-deploying-scalable-agents/README.md#prerequisites) .

Die folgenden RBAC-Schritte gelten für die separate Anleitung zur Indexerstellung und Ihren eigenen Code. Überspringen Sie sie für die Lektions-Notebooks; sie aktivieren keine schlüssellose Search-Nutzung in Lektion 16.

1. **Aktivieren Sie die rollenbasierte Zugriffssteuerung** für Ihren Suchdienst:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Weisen Sie sich die erforderlichen Rollen zu** (Indizes erstellen/laden und abfragen):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Fügen Sie den Endpunkt** zu Ihrer `.env` Datei hinzu:

| Variable | Fundort |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure-Portal → Ihre **Azure AI Search** -Ressource → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | Für die optionale Integration in Lektion 16: Azure-Portal → Ihr Suchdienst → **Settings** → **Keys** → **Manage query keys** |

> **Warum schlüssellos?** Administratorschlüssel gewähren vollständigen Schreibzugriff auf Ihren Suchdienst und können über `.env` Dateien offengelegt werden. Mit RBAC wird stattdessen Ihre `az login` Identität verwendet – dasselbe schlüssellose Entra ID-Muster, das die Kurs-Notebooks verwenden (über `AzureCliCredential` / `DefaultAzureCredential`). Siehe [Mit Rollen eine Verbindung zu Azure AI Search herstellen](https://learn.microsoft.com/azure/search/search-security-rbac).

In der [Einrichtungsanleitung für Azure AI Search](./AzureSearch.md) finden Sie vollständige Beispiele zur Indexerstellung in Python und .NET.

## Zusätzliche Einrichtung für Notebooks, die Azure OpenAI direkt aufrufen

Die Azure OpenAI-Variante in Lektion 2 und das Notebook zu Systemnachrichten in Lektion 6 rufen **Azure OpenAI** direkt auf, anstatt über ein Foundry-Projekt zu gehen. Legen Sie die folgenden Variablen nur für Beispiele fest, die sie verwenden; für `*-python-agent-framework.ipynb` sind sie nicht erforderlich.

| Variable | Wo zu finden |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure-Portal → Ihre **Azure OpenAI**-Ressource → **Schlüssel und Endpunkt** → Endpunkt (z. B. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Der Name Ihres bereitgestellten Modells (z. B. `gpt-5-mini`), das die Responses API unterstützt |
| `AZURE_OPENAI_API_KEY` | Optional — nur wenn Sie schlüsselbasierte Authentifizierung statt `az login` / Entra ID verwenden |

> Die Responses API verwendet den stabilen Endpunkt `/openai/v1/`, daher ist kein `api-version` erforderlich. Melden Sie sich mit `az login` an, um die kennwortlose Entra-ID-Authentifizierung zu verwenden.

## Alternativer Anbieter: MiniMax (OpenAI-kompatibel)

[MiniMax](https://platform.minimaxi.com/) bietet Modelle mit großem Kontext (bis zu 204K Token) über eine OpenAI-kompatible API. Da das `OpenAIChatClient` des Microsoft Agent Frameworks mit jedem OpenAI-kompatiblen Endpunkt funktioniert, können Sie MiniMax als direkten Ersatz für Lektionen verwenden, die `OpenAIChatClient` nutzen.

Fügen Sie diese Variablen zu Ihrer Datei `.env` hinzu:

| Variable | Wo zu finden |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax-Plattform](https://platform.minimaxi.com/) → API-Schlüssel |
| `MINIMAX_BASE_URL` | Verwenden Sie `https://api.minimax.io/v1` (Standardwert) |
| `MINIMAX_MODEL_ID` | Zu verwendender Modellname (z. B. `MiniMax-M3`) |

**Beispielmodelle**: `MiniMax-M3` (empfohlen), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (schnellere Antworten). Modellnamen und Verfügbarkeit können sich im Laufe der Zeit ändern, und der Zugriff auf ein bestimmtes Modell kann von Ihrem Konto abhängen.

Die Codebeispiele, die `OpenAIChatClient` verwenden (z. B. der Hotelbuchungsworkflow in Lektion 14), erkennen Ihre MiniMax-Konfiguration automatisch und verwenden sie, wenn `MINIMAX_API_KEY` festgelegt ist.

## Alternativer Anbieter: Novita AI (OpenAI-kompatibel)

[Novita AI](https://novita.ai/llm-api) bietet eine OpenAI-kompatible API für Open-Source- und führende LLMs (DeepSeek, Llama, Qwen und weitere). Da das `OpenAIChatClient` des Microsoft Agent Frameworks mit jedem OpenAI-kompatiblen Endpunkt funktioniert, können Sie Novita AI als direkten Ersatz für Azure OpenAI oder OpenAI verwenden.

Fügen Sie diese Variablen zu Ihrer Datei `.env` hinzu:

| Variable | Wo zu finden |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita-AI-Dashboard](https://novita.ai/settings/key-management) → API-Schlüssel |
| `NOVITA_BASE_URL` | Verwenden Sie `https://api.novita.ai/openai/v1` (Standardwert) |
| `NOVITA_MODEL_ID` | Zu verwendender Modellname (z. B. `moonshotai/kimi-k3`) |

**Beispielmodelle**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI hostet außerdem viele weitere Open-Source-Modellfamilien (Llama, Qwen, GLM und weitere) — die aktuelle Liste der verfügbaren Modelle und ihrer Modell-IDs finden Sie in der [Novita-AI-Modellbibliothek](https://novita.ai/llm-api).

Die aktuellen Beispiele übernehmen `NOVITA_*`-Variablen nicht automatisch. Um Novita AI zu verwenden, übergeben Sie diese Werte explizit, wenn Sie `OpenAIChatClient` im ausgeführten Beispiel erstellen.

## Alternativer Anbieter: Foundry Local (Modelle lokal auf dem Gerät ausführen)

[Foundry Local](https://foundrylocal.ai) ist eine schlanke Laufzeitumgebung, die Sprachmodelle **vollständig auf Ihrem eigenen Rechner** über eine OpenAI-kompatible API herunterlädt, verwaltet und bereitstellt — ganz ohne Cloud.

Da das `OpenAIChatClient` des Microsoft Agent Frameworks mit jedem OpenAI-kompatiblen Endpunkt funktioniert, ist Foundry Local eine direkte lokale Alternative zu Azure OpenAI.

**1. Foundry Local installieren**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Ein Modell herunterladen und ausführen** (dadurch wird auch der lokale Dienst gestartet):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Das Python-SDK installieren**, mit dem das Modell geladen und der lokale Endpunkt gestartet wird:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Das Microsoft Agent Framework auf Ihr lokales Modell ausrichten:**

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from agent_framework.openai import OpenAIChatCompletionClient

# Downloads (if needed) and loads the model, then starts the local OpenAI-compatible web service.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("phi-4-mini")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()

# Foundry Local serves the Chat Completions API, so use the Chat Completions client.
chat_client = OpenAIChatCompletionClient(
    base_url=manager.urls[0].rstrip("/") + "/v1",   # e.g. http://127.0.0.1:<port>/v1
    api_key="not-required",                          # Foundry Local does not check the key
    model=model.id,
)

agent = chat_client.as_agent(
    name="LocalAgent",
    instructions="You are a helpful assistant running fully on-device.",
)
```

> **Hinweis:** Foundry Local stellt einen OpenAI-kompatiblen **Chat Completions**-Endpunkt bereit. Verwenden Sie ihn für lokale Entwicklung und Offline-Szenarien. Für den vollständigen Funktionsumfang der **Responses API** (zustandsbehaftete Unterhaltungen usw.) verwenden Sie Azure OpenAI oder ein Microsoft Foundry-Projekt.

## Zusätzliche Einrichtung für Lektion 8 (Bing-Grounding-Workflow)

Das Beispiel für den bedingten Workflow in Lektion 8 verwendet **Grounding mit Bing Search**. Dafür ist eine separate, kostenpflichtige Bing-Ressource erforderlich, die mit Ihrem Foundry-Projekt verbunden ist, sowie eine Modelld bereitstellung, die das Tool unterstützt. Bitten Sie einen Projektadministrator, die Ressource bereitzustellen und zu verbinden; Notebook-Benutzer benötigen für die tägliche Arbeit lediglich die Berechtigung, die bestehende Projektverbindung zu verwenden. Die aktuellen Einrichtungsschritte finden Sie unter [Agenten mit Bing Search-Tools grounden](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools).

Legen Sie diese Variable in `.env` fest, wenn Sie das Beispiel ausführen möchten:

| Variable | Wo zu finden |
|----------|-----------------|
| `BING_CONNECTION_ID` | Öffnen Sie in Ihrem Foundry-Projekt **Verbindungen**, wählen Sie die Bing-Search-Verbindung aus und kopieren Sie deren vollständige Projektverbindungs-ID. Siehe den [Einrichtungsleitfaden für Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Problembehandlung

### „Authentifizierung für Mandanten fehlgeschlagen“ oder AADSTS-Fehler

Überprüfen Sie das Verzeichnis des Projekts, führen Sie dann `az login --tenant "<tenant-id>"` aus und wählen Sie dessen Abonnement erneut aus. Wenn Sie `AZURE_TENANT_ID` festgelegt haben, muss es übereinstimmen. Schließen Sie alle interaktiven MFA- oder Zustimmungsaufforderungen ab. Wenn der Fehler weiterhin besteht, verwenden Sie den spezifischen AADSTS-Code zur Diagnose; durch Erstellen eines neuen Verzeichnisses erhalten Sie keinen Zugriff auf das bestehende Projekt.

### 401 oder 403 PermissionDenied

Ein **401** bedeutet normalerweise, dass der Dienst das Token nicht akzeptiert hat: Überprüfen Sie die Anmeldung, den Mandanten, den Projektendpunkt und die Zielgruppe des Tokens unter [Einrichtung überprüfen](#verify-your-setup). Ein **403** nach erfolgreicher Tokenbeschaffung bedeutet normalerweise, dass dem angemeldeten Prinzipal die Rolle **Foundry User** für dieses Projekt fehlt. Überprüfen Sie die effektive Zuweisung, den Geltungsbereich und die Übertragungszeit, bevor Sie es erneut versuchen. Ein erfolgreicher direkter Aufruf eines Azure-OpenAI-Modells belegt nicht den Zugriff auf den Foundry Agent Service.

### Das Terminal funktioniert, aber das Notebook nicht

Wählen Sie in VS Code mit **Kernel auswählen** die Python-Umgebung aus, in der Sie `requirements.txt` installiert haben. Prüfen Sie bei Unsicherheit `import sys; print(sys.executable)` im Notebook. Ein lokales Terminal, ein Remote-Kernel und ein Codespace können jeweils unterschiedliche CLI-Sitzungen haben. Melden Sie sich dort an, wo der Kernel ausgeführt wird, suchen Sie nach veralteten Shell-Variablen, die `.env` überschreiben, starten Sie den Kernel neu und führen Sie das Notebook erneut ab der ersten Zelle aus. Das Azure-Konto in VS Code kann sich von `az account show` unterscheiden; diese Notebooks verwenden absichtlich Letzteres.

Wenn ein anderes Beispiel `DefaultAzureCredential` verwendet, kann [dessen Anmeldeinformationskette](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) vor der CLI einen durch die Umgebung konfigurierten Dienstprinzipal, eine verwaltete Identität oder eine zwischengespeicherte VS-Code-Identität auswählen. Prüfen Sie, welche Identität die Projektrolle besitzt. Verwenden Sie für eine lokale CLI-basierte Übung `AzureCliCredential`, anstatt einer unbeabsichtigten Identität Berechtigungen zuzuweisen.

### Das Anmeldefenster funktioniert unter Windows nicht oder lässt sich remote nicht öffnen

Versuchen Sie bei einem Windows-Web Account Manager (WAM)-Fehler die Browseranmeldung: Führen Sie `az config set core.enable_broker_on_windows=false` und anschließend `az login --tenant "<tenant-id>"` aus. Setzen Sie die Option zurück auf `true`, um WAM wiederherzustellen. Führen Sie in Codespaces, SSH oder einer anderen Umgebung ohne Browser `az login --tenant "<tenant-id>" --use-device-code` **im Remote-Terminal** aus und folgen Sie den Anweisungen. Siehe [interaktive Azure-CLI-Anmeldung](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### Fehler bei der Überprüfung von SSL-Zertifikaten unter macOS

Wenn Sie macOS verwenden und auf einen Fehler wie diesen stoßen:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Dies ist ein bekanntes Problem mit Python unter macOS, bei dem den System-SSL-Zertifikaten nicht automatisch vertraut wird. Versuchen Sie die folgenden Lösungen der Reihe nach:

**Option 1: Python-Skript zum Installieren von Zertifikaten ausführen (empfohlen)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Option 2: `truststore` installieren und verwenden**

```bash
pip install truststore
```

Fügen Sie dann Folgendes am Anfang Ihres Notebooks oder Skripts ein, bevor Sie Netzwerkaufrufe tätigen:

```python
import truststore
truststore.inject_into_ssl()
```

## Sie kommen nicht weiter?

Wenn Sie Probleme beim Ausführen dieser Einrichtung haben, kommen Sie auf unseren <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> oder <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">erstellen Sie ein Issue</a>.

## Nächste Lektion

Sie können jetzt den Code für diesen Kurs ausführen. Viel Freude beim Lernen über die Welt der KI-Agenten! 

[Einführung in KI-Agenten und Anwendungsfälle für Agenten](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->