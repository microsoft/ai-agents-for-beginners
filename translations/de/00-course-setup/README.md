# Kurseinrichtung

## Einführung

In dieser Lektion erfahren Sie, wie Sie die Codebeispiele dieses Kurses ausführen.

## Tauschen Sie sich mit anderen Lernenden aus und erhalten Sie Hilfe

Bevor Sie mit dem Klonen Ihres Repositorys beginnen, treten Sie dem [Discord-Kanal „AI Agents For Beginners“](https://aka.ms/ai-agents/discord) bei, um Hilfe bei der Einrichtung zu erhalten, Fragen zum Kurs zu stellen oder sich mit anderen Lernenden auszutauschen.

## Dieses Repository klonen oder forken

Klonen oder forken Sie zunächst das GitHub-Repository. Dadurch erhalten Sie eine eigene Version des Kursmaterials, die Sie ausführen, testen und anpassen können!

Klicken Sie dazu auf den Link zum <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">Repository forken</a>

Sie sollten nun unter folgendem Link Ihre eigene geforkte Version dieses Kurses haben:

![Geforktes Repository](../../../translated_images/de/forked-repo.33f27ca1901baa6a.webp)

### Flacher Klon (für Workshops empfohlen / Codespaces)

  >Das vollständige Repository kann groß sein (~3 GB) wenn Sie den vollständigen Verlauf und alle Dateien herunterladen. Wenn Sie nur am Workshop teilnehmen oder nur einige wenige Lektionsordner benötigen, lädt ein flacher Klon (oder ein partieller Klon) deutlich weniger herunter.

#### Schneller flacher Klon – minimaler Verlauf, alle Dateien

Ersetzen Sie `<your-username>` in den folgenden Befehlen durch die URL Ihres Forks (oder, falls Sie möchten, durch die URL des Upstream-Repositorys).

So klonen Sie nur den Verlauf des letzten Commits (kleiner Download):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

So klonen Sie einen bestimmten Branch:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Partieller (Sparse) Klon – minimale Blobs und nur ausgewählte Ordner

Dabei werden Partial Clone und Sparse-Checkout verwendet (erfordert Git 2.25+; eine moderne Git-Version mit Unterstützung für Partial Clone wird empfohlen):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Wechseln Sie in den Repository-Ordner:

```bash
cd ai-agents-for-beginners
```

Geben Sie dann an, welche Ordner Sie möchten (das folgende Beispiel zeigt zwei Ordner):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Nachdem Sie die Dateien geklont und überprüft haben: Wenn Sie nur die Dateien benötigen und Speicherplatz freigeben möchten (ohne Git-Verlauf), löschen Sie bitte die Repository-Metadaten (💀 nicht rückgängig zu machen – Sie verlieren sämtliche Git-Funktionen):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### GitHub Codespaces verwenden (empfohlen, um große lokale Downloads zu vermeiden)

- Erstellen Sie über die [GitHub-Benutzeroberfläche](https://github.com/codespaces).  

- einen neuen Codespace für dieses Repository. Führen Sie dann im Terminal des neu erstellten Codespace einen der obigen flachen oder partiellen/Klonbefehle aus, um nur die benötigten Lektionsordner in den Codespace-Arbeitsbereich zu übernehmen.
- Optional: Entfernen Sie nach dem Klonen in Codespaces .git, um zusätzlichen Speicherplatz freizugeben (siehe obige Befehle zum Entfernen).
- Hinweis: Wenn Sie das Repository lieber direkt in Codespaces öffnen möchten (ohne zusätzlichen Klon), beachten Sie, dass Codespaces die Devcontainer-Umgebung einrichtet und möglicherweise trotzdem mehr bereitstellt, als Sie benötigen.

#### Tipps

- Ersetzen Sie die Klon-URL immer durch die Ihres Forks, wenn Sie Änderungen vornehmen und/Commit-Änderungen vornehmen möchten.
- Wenn Sie später mehr Verlauf oder weitere Dateien benötigen, können Sie sie abrufen oder Sparse-Checkout so anpassen, dass weitere Ordner einbezogen werden.

## Code ausführen

Dieser Kurs umfasst eine Reihe von Jupyter-Notebooks, mit denen Sie praktische Erfahrungen beim Erstellen von KI-Agenten sammeln können.

Die Foundry-Notebooks verwenden **Microsoft Agent Framework (MAF)**. `FoundryChatClient` sendet Anforderungen an die **Responses API in Ihrem Foundry-Projekt**. Der Agent und seine Python-Tools werden im Kernel ausgeführt; ein Aufruf von `as_agent()` veröffentlicht keinen gehosteten Agenten.

Die folgenden Anweisungen gelten für die `*-python-agent-framework.ipynb` Notebooks. Für andere Python-Beispiele, darunter die separaten Azure-OpenAI- und lokalen Modell-Notebooks, gelten eigene Voraussetzungen.

## Voraussetzungen

- Python 3.12+
  - **HINWEIS**: Wenn Python 3.12 nicht installiert ist, installieren Sie es unbedingt. Erstellen Sie anschließend Ihre virtuelle Umgebung mit python3.12, damit die in der Datei requirements.txt angegebenen richtigen Versionen installiert werden.
  
    >Beispiel

    Python-venv-Verzeichnis erstellen:

    ```bash
    python -m venv venv
    ```

    Aktivieren Sie anschließend die venv-Umgebung für:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: Für die Beispielcodes mit .NET müssen Sie [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) oder höher installieren. Überprüfen Sie anschließend die installierte .NET-SDK-Version:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** – Erforderlich für die Authentifizierung. Installieren Sie es über [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure-Abonnement** – Für den Zugriff auf Microsoft Foundry und Microsoft Foundry Agent Service.
- **Microsoft Foundry-Projekt** – Ein Projekt mit einem bereitgestellten Modell (z. B. `gpt-5-mini`). Siehe [Schritt 1](#step-1-create-a-microsoft-foundry-project) unten.

Wir haben eine `requirements.txt` Datei im Stammverzeichnis dieses Repositorys hinzugefügt, die alle Python-Pakete enthält, die zum Ausführen der Codebeispiele benötigt werden.

Sie können sie installieren, indem Sie im Terminal im Stammverzeichnis des Repositorys den folgenden Befehl ausführen:

```bash
pip install -r requirements.txt
```

Wir empfehlen, eine virtuelle Python-Umgebung zu erstellen, um Konflikte und Probleme zu vermeiden.

## VS Code einrichten

Stellen Sie sicher, dass Sie in VS Code die richtige Python-Version verwenden.

![Bild](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Microsoft Foundry und Microsoft Foundry Agent Service einrichten

### Schritt 1: Microsoft Foundry-Projekt erstellen

Zum Ausführen der Notebooks benötigen Sie ein Microsoft Foundry- **Projekt** mit einem bereitgestellten Modell. Wenn Sie bereits Zugriff auf ein solches Projekt haben, fahren Sie mit Schritt 2 fort. Andernfalls erstellen Sie das Projekt in der aktuellen Microsoft-Foundry-Umgebung; ein Hub ist nicht erforderlich.

1. Rufen Sie [ai.azure.com](https://ai.azure.com) auf und melden Sie sich mit Ihrem Azure-Konto an.
2. Wählen Sie **Projekt erstellen** und folgen Sie den Anweisungen, um Ihr Projekt zu erstellen.
3. Wechseln Sie im Projekt zu **Erstellen** → **Modelle**, Wählen Sie ein unterstütztes Modell aus und stellen Sie es bereit.

### Schritt 2: Projektendpunkt und Bereitstellungsnamen des Modells abrufen

Rufen Sie im Microsoft-Foundry-Portal Ihr Projekt auf:

- **Projektendpunkt** – Wechseln Sie zur Seite **Übersicht** und kopieren Sie die Endpunkt-URL.

![Projektverbindungszeichenfolge](../../../translated_images/de/project-endpoint.8cf04c9975bbfbf1.webp)

- **Bereitstellungsname des Modells** – Wechseln Sie zu **Erstellen** → **Modelle**, Wählen Sie Ihr bereitgestelltes Modell aus und notieren Sie dessen Bereitstellungsnamen.

### Schritt 3: Bei Azure anmelden mit `az login`

Führen Sie `az login` in einem Terminal **auf dem Computer oder im Codespace aus, in dem Ihr Jupyter-Kernel ausgeführt wird**. Wählen Sie das Abonnement aus Schritt 1 aus, das das Projekt enthält.

#### Persönliche Microsoft-Konten

Mit einem persönlichen Microsoft-Konto (wie `@hotmail.com` oder `@outlook.com`) und einem kostenlosen Azure-Abonnement oder einem Abonnement mit nutzungsabhängiger Bezahlung können Sie diese Notebooks verwenden. Sie **müssen** kein Geschäfts- oder Schulkonto und keinen neuen Mandanten haben. Ihrem Abonnement ist bereits ein Microsoft-Entra-Mandant zugeordnet, der häufig als **Standardverzeichnis**. bezeichnet wird. Sie benötigen weiterhin eine verfügbare Modellbereitstellung und ein Kontingent; für Modellaufrufe können Gebühren anfallen.

Wechseln Sie im Azure-Portal zum Verzeichnis, das Ihr Abonnement enthält, und kopieren Sie die **Microsoft Entra ID → Übersicht → Mandanten-ID**. Wenn in der CLI bereits das richtige Abonnement ausgewählt ist, liefert `az account show --query tenantId -o tsv` dieselbe ID. Ersetzen Sie die Platzhalter unten (einschließlich der spitzen Klammern):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Warum `az login`?** Diese Notebooks verwenden `AzureCliCredential` und damit die von Ihnen ausgewählte CLI-Identität statt eines anderen, in Ihrem Editor zwischengespeicherten Kontos. Ein Modell-API-Schlüssel ist nicht erforderlich. Normalerweise müssen Sie **nicht** übergeben `--scope`: Das SDK fordert ein Token für den Dienst an. Wenn die CLI Sie ausdrücklich auffordert, sich erneut für die Foundry-Zielgruppe anzumelden, verwenden Sie `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Behalten Sie das Präfix `https://` bei.

#### Dem Lernenden Zugriff auf das Projekt gewähren

Um diese Notebooks mit einer vorhandenen Bereitstellung auszuführen, verwenden Sie die Rolle **Foundry User** (früher **Azure AI User**) für das **Foundry-Projekt**, oder gleichwertige Datenebeneberechtigungen, die von der übergeordneten Ressource übernommen wurden. Diese Rolle ermöglicht Projektrückschlüsse und das Erstellen von Agenten. Die Berechtigung zum Anzeigen oder Verwalten der Azure-Ressource gewährt für sich allein keinen Zugriff auf die Datenebene. Das Erstellen eines Projekts und das Bereitstellen eines Modells in Schritt 1 sind separate Verwaltungsaufgaben.

Prüfen Sie in der **Zugriffssteuerung (IAM)**, des Projekts den Zugriff des Lernenden, bevor Sie eine Rolle hinzufügen. Bitten Sie bei Bedarf jemanden mit der Berechtigung, Rollen für diesen Bereich zuzuweisen (z. B. einen **Owner** dort) darum, den folgenden Befehl auszuführen. Verwenden Sie die **Benutzerobjekt-ID des Lernenden im Mandanten des Projekts**, und nicht dessen E-Mail-Adresse, Mandanten-ID oder Abonnement-ID. Der Lernende kann sie nach der Anmeldung mit `az ad signed-in-user show --query id -o tsv`abrufen. Kopieren Sie die vollständige Azure- **Ressourcen-ID** (mit der Endung `/accounts/<account>/projects/<project>`) aus den Ressourceneigenschaften im Portal; sie ist **nicht** der HTTPS-Endpunkt.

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

| Variable | Fundstelle |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry-Portal → Ihr Projekt → **Übersicht** Seite |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry-Portal → **Erstellen** → **Modelle** → Bereitstellungsname Ihres bereitgestellten Modells |
| `AZURE_TENANT_ID` (optional) | Legen Sie die Mandanten-ID aus Schritt 3 fest, um Tokenanforderungen an das Verzeichnis des Projekts zu binden. Lassen Sie den Wert leer, um das aktive CLI-Verzeichnis zu verwenden. |

Das ist für die meisten Lektionen alles! Die Notebooks authentifizieren sich automatisch über Ihre `az login` Sitzung.

### Schritt 5: Python-Abhängigkeiten installieren

```bash
pip install -r requirements.txt
```

Führen Sie dies in der zuvor erstellten virtuellen Umgebung aus und wählen Sie diese Umgebung anschließend als Jupyter-Kernel des Notebooks aus.

### Einrichtung überprüfen

- [ ] Führen Sie `az account show` in der Kernel-Umgebung aus. Überprüfen Sie `tenantId` und das Abonnement `id` anhand des Verzeichnisses und des Abonnements, die im Azure-Portal für das Foundry-Projekt angezeigt werden.
- [ ] Führen Sie `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`aus. Ein Zeitstempel bedeutet, dass Entra ein Foundry-Token ausgestellt hat; die Abfrage vermeidet die Ausgabe des Tokens selbst. Damit wird **nicht** die Projektberechtigung getestet.
- [ ] Öffnen Sie die Foundry-Ressource und das Projekt dieses Abonnements. Vergleichen Sie dessen **Übersicht → Projektendpunkt** mit `AZURE_AI_PROJECT_ENDPOINT` in Ihrer `.env`, einschließlich des Kontohostnamens und `/api/projects/<project-name>`. Überprüfen Sie den Bereitstellungsnamen im selben Projekt. Anhand der URL allein lassen sich weder das Abonnement noch der Mandant bestimmen.
- [ ] Führen Sie nach einer `az login`, `az account set` oder einer `.env` Änderung den Jupyter-Kernel neu aus und starten Sie das Notebook dann ab der ersten Zelle. Die Vorabprüfungen kontrollieren die Konfiguration und den Tokenabruf; beim ersten Agentenlauf wird der Dienstzugriff überprüft. Geben Sie keine Tokens oder ungeschwärzten Kontoinformationen weiter, wenn Sie um Hilfe bitten.

## Optionale Einrichtung: Foundry IQ (Azure AI Search; Lektionen 5 und 16)

In den Lektionen 5 und 16 wird standardmäßig eine **speicherinterne Wissensdatenbank** verwendet. Lektion 5 greift nie auf einen Search-Dienst zu. Lektion 16 verwendet nur dann einen vorhandenen Index, wenn **beide** `AZURE_SEARCH_SERVICE_ENDPOINT` und `AZURE_SEARCH_API_KEY` festgelegt sind. Es werden nur Abfragen an den Index gesendet. Verwenden Sie daher einen **Abfrageschlüssel**, und keinen Administratorschlüssel. Siehe die [Voraussetzungen für Lektion 16](../16-deploying-scalable-agents/README.md#prerequisites) zu den Indexfeldern.

Die folgenden RBAC-Schritte gelten für die separate Anleitung zur Indexerstellung und Ihren eigenen Code. Überspringen Sie sie für die Lektionen-Notebooks; sie ermöglichen keinen schlüssellosen Zugriff auf Search in Lektion 16.

1. **Rollenbasierte Zugriffssteuerung** für Ihren Search-Dienst aktivieren:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Weisen Sie sich die erforderlichen Rollen zu** (Erstellen/Indizes laden und abfragen):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Fügen Sie den Endpunkt** zu Ihrer `.env` Datei hinzu:

| Variable | Fundstelle |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure-Portal → Ihre **Azure-AI-Search** Ressource → **Übersicht** → URL |
| `AZURE_SEARCH_API_KEY` | Für die optionale Integration in Lektion 16: Azure-Portal → Ihr Search-Dienst → **Einstellungen** → **Schlüssel** → **Abfrageschlüssel verwalten** |

> **Warum schlüssellos??** Administratorschlüssel gewähren vollständigen Schreibzugriff auf Ihren Search-Dienst und können über `.env` Dateien offengelegt werden. Mit RBAC wird stattdessen Ihre `az login` Identität verwendet – dasselbe schlüssellose Entra-ID-Verfahren, das auch die Kursnotebooks nutzen (über `AzureCliCredential` / `DefaultAzureCredential`). Siehe [Mit Rollen eine Verbindung mit Azure AI Search herstellen](https://learn.microsoft.com/azure/search/search-security-rbac).

Die vollständigen Beispiele zur Indexerstellung in Python und .NET finden Sie in der [Einrichtungsanleitung für Azure AI Search](./AzureSearch.md) .

## Zusätzliche Einrichtung für Notebooks, die Azure OpenAI direkt aufrufen

Die Azure OpenAI-Variante in Lektion 2 und das Notizbuch mit Systemnachricht in Lektion 6 rufen **Azure OpenAI** direkt auf, statt über ein Foundry-Projekt zu gehen. Lege die folgenden Variablen nur für Beispiele fest, die sie verwenden; für `*-python-agent-framework.ipynb`.

| Variable | Wo zu finden |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure-Portal → deine **Azure OpenAI** -Ressource → **Schlüssel und Endpunkt** → Endpunkt (z. B. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Der Name deines bereitgestellten Modells (z. B. `gpt-5-mini`) das die Responses API unterstützt |
| `AZURE_OPENAI_API_KEY` | Optional – nur, wenn du schlüsselbasierte Authentifizierung statt `az login` / Entra ID |

> Die Responses API verwendet den stabilen `/openai/v1/` Endpunkt, daher ist kein `api-version` erforderlich. Melde dich mit `az login` an, um die schlüssellose Entra-ID-Authentifizierung zu verwenden.

## Alternativer Anbieter: MiniMax (OpenAI-kompatibel)

[MiniMax](https://platform.minimaxi.com/) stellt Modelle mit großem Kontextfenster bereit (mit bis zu 204.000 Tokens) über eine OpenAI-kompatible API. Da das `OpenAIChatClient` des Microsoft Agent Framework mit jedem OpenAI-kompatiblen Endpunkt funktioniert, kannst du MiniMax als direkten Ersatz für Lektionen verwenden, die `OpenAIChatClient`.

Füge diese Variablen zu deiner `.env` Datei hinzu:

| Variable | Wo zu finden |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax-Plattform](https://platform.minimaxi.com/) → API-Schlüssel |
| `MINIMAX_BASE_URL` | Verwende den `https://api.minimax.io/v1` (Standardwert) |
| `MINIMAX_MODEL_ID` | Zu verwendender Modellname (z. B. `MiniMax-M3`) |

**Beispielmodelle**: `MiniMax-M3` (empfohlen), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (schnellere Antworten). Modellnamen und Verfügbarkeit können sich im Laufe der Zeit ändern, und der Zugriff auf ein bestimmtes Modell kann von deinem Konto abhängen.

Die Codebeispiele, die `OpenAIChatClient` (z. B. den Hotelbuchungs-Workflow aus Lektion 14) verwenden, erkennen deine MiniMax-Konfiguration automatisch und verwenden sie, wenn `MINIMAX_API_KEY` festgelegt ist.

## Alternativer Anbieter: Novita AI (OpenAI-kompatibel)

[Novita AI](https://novita.ai/llm-api) bietet eine OpenAI-kompatible API für Open-Source- und hochmoderne LLMs (DeepSeek, Llama, Qwen und mehr). Da das `OpenAIChatClient` des Microsoft Agent Framework mit jedem OpenAI-kompatiblen Endpunkt funktioniert, kannst du Novita AI als direkten Ersatz für Azure OpenAI oder OpenAI verwenden.

Füge diese Variablen zu deiner `.env` Datei hinzu:

| Variable | Wo zu finden |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita-AI-Dashboard](https://novita.ai/settings/key-management) → API-Schlüssel |
| `NOVITA_BASE_URL` | Verwende den `https://api.novita.ai/openai/v1` (Standardwert) |
| `NOVITA_MODEL_ID` | Zu verwendender Modellname (z. B. `moonshotai/kimi-k3`) |

**Beispielmodelle**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI hostet auch viele weitere Open-Source-Modellfamilien (Llama, Qwen, GLM und mehr) – sieh in der [Novita-AI-Modellbibliothek](https://novita.ai/llm-api) nach einer aktuellen Liste verfügbarer Modelle und ihrer Modell-IDs.

Die aktuellen Beispiele verwenden `NOVITA_*` Variablen nicht automatisch. Um Novita AI zu verwenden, übergib diese Werte explizit beim Erstellen von `OpenAIChatClient` in dem Beispiel, das du ausführst.

## Alternativer Anbieter: Foundry Local (Modelle lokal auf dem Gerät ausführen)

[Foundry Local](https://foundrylocal.ai) ist eine schlanke Laufzeitumgebung, die Sprachmodelle herunterlädt, verwaltet und bereitstellt **vollständig auf deinem eigenen Rechner** über eine OpenAI-kompatible API – ganz ohne Cloud.

Da das `OpenAIChatClient` des Microsoft Agent Framework mit jedem OpenAI-kompatiblen Endpunkt funktioniert, ist Foundry Local eine lokale Alternative zu Azure OpenAI, die direkt verwendet werden kann.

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

**3. Das Python-SDK installieren** das zum Laden des Modells und Starten des lokalen Endpunkts verwendet wird:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Das Microsoft Agent Framework auf dein lokales Modell verweisen lassen:**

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

> **Hinweis:** Foundry Local stellt einen OpenAI-kompatiblen **Chat Completions** -Endpunkt bereit. Verwende ihn für die lokale Entwicklung und Offline-Szenarien. Für den vollständigen Funktionsumfang der **Responses API** – (zustandsbehaftete Unterhaltungen usw.), verwende Azure OpenAI oder ein Microsoft-Foundry-Projekt.

## Zusätzliche Einrichtung für Lektion 8 (Bing-Grounding-Workflow)

Das Beispiel für einen bedingten Workflow in Lektion 8 verwendet **Grounding mit Bing Search**. Dafür sind eine separate, kostenpflichtige Bing-Ressource, die mit deinem Foundry-Projekt verbunden ist, sowie eine Modellbereitstellung erforderlich, die das Tool unterstützt. Bitte eine Projektadministration, die Ressource bereitzustellen und zu verbinden; Notebook-Benutzer benötigen im Alltag lediglich die Berechtigung, die bestehende Projektverbindung zu verwenden. Siehe [Grounding-Agents mit Bing-Search-Tools](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) für die aktuellen Einrichtungsschritte.

Lege diese Variable in `.env` fest, wenn du das Beispiel ausführen möchtest:

| Variable | Wo zu finden |
|----------|-----------------|
| `BING_CONNECTION_ID` | Öffne in deinem Foundry-Projekt **Verbindungen**, wähle die Bing-Search-Verbindung aus und kopiere ihre vollständige Projektverbindungs-ID. Siehe die [Einrichtungsanleitung für Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Fehlerbehebung

### „Authentifizierung für Mandanten fehlgeschlagen“ oder AADSTS-Fehler

Überprüfe das Verzeichnis des Projekts und führe dann `az login --tenant "<tenant-id>"` aus, um das Abonnement erneut auszuwählen. Falls du `AZURE_TENANT_ID`festgelegt hast, muss es übereinstimmen. Schließe alle interaktiven MFA- oder Zustimmungsaufforderungen ab. Besteht der Fehler weiterhin, verwende den spezifischen AADSTS-Code zur Diagnose; das Erstellen eines neuen Verzeichnisses gewährt keinen Zugriff auf das bestehende Projekt.

### 401- oder 403-PermissionDenied-Fehler

Ein **401** bedeutet normalerweise, dass der Dienst das Token nicht akzeptiert hat: Überprüfe die Anmeldung, den Mandanten, den Projektendpunkt und die Zielgruppe des Tokens unter [Einrichtung überprüfen](#verify-your-setup). Ein **403** nach erfolgreicher Tokenbeschaffung bedeutet normalerweise, dass dem angemeldeten Prinzipal die Rolle **Foundry User** für dieses Projekt fehlt. Überprüfe die effektive Zuweisung, den Geltungsbereich und die Übertragungszeit, bevor du es erneut versuchst. Ein erfolgreicher direkter Azure-OpenAI-Modellaufruf beweist nicht, dass Zugriff auf Foundry Agent Service besteht.

### Das Terminal funktioniert, aber das Notebook nicht

Wähle in VS Code **Kernel auswählen** , um die Python-Umgebung auszuwählen, in der du `requirements.txt`installiert hast. Wenn du unsicher bist, überprüfe `import sys; print(sys.executable)` im Notebook. Ein lokales Terminal, ein Remote-Kernel und ein Codespace können jeweils unterschiedliche CLI-Sitzungen haben. Melde dich dort an, wo der Kernel ausgeführt wird, achte auf veraltete Shell-Variablen, die `.env`überschreiben, starte den Kernel neu und führe die Zellen ab der ersten erneut aus. Das Azure-Konto in VS Code kann sich von `az account show`unterscheiden; diese Notebooks verwenden bewusst Letzteres.

Falls ein anderes Beispiel `DefaultAzureCredential`, [verwendet, kann dessen Anmeldeinformationskette](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) vor der CLI einen dienstkonfigurierten Dienstprinzipal, eine verwaltete Identität oder eine zwischengespeicherte VS-Code-Identität auswählen. Überprüfe, welche Identität die Projektrolle besitzt. Verwende für eine lokale CLI-basierte Übung `AzureCliCredential` anstatt einer unbeabsichtigten Identität Berechtigungen zuzuweisen.

### Das Anmeldefenster schlägt unter Windows fehl oder lässt sich remote nicht öffnen

Bei einem Windows-Web-Account-Manager- (WAM-) Fehler versuche die Browseranmeldung: Führe `az config set core.enable_broker_on_windows=false`aus, dann `az login --tenant "<tenant-id>"`. Setze die Option wieder auf `true` , um WAM wieder zu aktivieren. Führe für Codespaces, SSH oder eine andere Umgebung ohne Browser `az login --tenant "<tenant-id>" --use-device-code` **im Remote-Terminal** aus und folge den Anweisungen. Siehe [Interaktive Azure-CLI-Anmeldung](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### Fehler bei der Überprüfung von SSL-Zertifikaten unter macOS

Wenn du macOS verwendest und ein Fehler wie der folgende auftritt:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Dies ist ein bekanntes Problem mit Python unter macOS, bei dem die System-SSL-Zertifikate nicht automatisch als vertrauenswürdig eingestuft werden. Probiere die folgenden Lösungen der Reihe nach aus:

**Option 1: Das Skript „Install Certificates“ von Python ausführen (empfohlen)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Option 2: Installieren und verwenden `truststore`**

```bash
pip install truststore
```

Füge dann Folgendes am Anfang deines Notebooks oder Skripts ein, bevor du Netzwerkaufrufe ausführst:

```python
import truststore
truststore.inject_into_ssl()
```

## Kommst du nicht weiter?

Wenn du Probleme beim Ausführen dieser Einrichtung hast, schau in unserem <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure-AI-Community-Discord</a> vorbei oder <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">erstelle ein Issue</a>.

## Nächste Lektion

Du kannst jetzt den Code für diesen Kurs ausführen. Viel Spaß beim Lernen über die Welt der KI-Agenten! 

[Einführung in KI-Agenten und Anwendungsfälle für Agenten](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->