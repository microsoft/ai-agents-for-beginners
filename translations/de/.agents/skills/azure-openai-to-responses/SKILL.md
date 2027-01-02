---
name: azure-openai-to-responses
license: MIT
---
# Python-Apps von Azure OpenAI Chat Completions zur Responses API migrieren

> **VERBINDLICHE ANWEISUNGEN — GENAU BEFOLGEN**
>
> Diese Skill migriert Python-Codebasen, die Azure OpenAI Chat Completions verwenden,
> zur einheitlichen Responses API. Befolgen Sie diese Anweisungen genau.
> Improvisieren Sie keine Parameterzuordnungen und erfinden Sie keine API-Formen.

---

## Auslöser

Aktivieren Sie diese Skill, wenn der Benutzer Folgendes möchte:
- Eine Python-App von Azure OpenAI Chat Completions zur Responses API migrieren
- Die Verwendung des Python-OpenAI-SDK auf die neueste API-Form für Azure OpenAI aktualisieren
- Python-Code für GPT-5 oder neuere Modelle vorbereiten, die auf Azure Responses erfordern
- Wechseln von `AzureOpenAI`/`AsyncAzureOpenAI` zum standardmäßigen `OpenAI`/`AsyncOpenAI` Client mit dem v1-Endpunkt
- Einstellungswarnungen beheben, die sich auf `AzureOpenAI` Konstruktoren oder `api_version`

---

## ⚠️ Modellkompatibilität — ZUERST PRÜFEN

> **Prüfen Sie vor der Migration, ob Ihre Azure-OpenAI-Bereitstellung die Responses API unterstützt.**

### 1. Bereitstellung einem Smoke-Test unterziehen (am schnellsten)

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

try:
    resp = client.responses.create(
        model=os.environ["AZURE_OPENAI_DEPLOYMENT"],
        input="ping",
        max_output_tokens=50,
        store=False,
    )
    print(f"✅ Deployment supports Responses API: {resp.output_text}")
except Exception as e:
    print(f"❌ Deployment does NOT support Responses API: {e}")
```

> **Hinweis**: `max_output_tokens` hat ein **Minimum von 16** bei Azure OpenAI. Werte unter 16 führen zu einem 400-Fehler. Verwenden Sie für Smoke-Tests mindestens 50.

Wenn dies einen 404-Fehler zurückgibt, unterstützt das Modell der Bereitstellung Responses noch nicht — prüfen Sie die Referenz unten oder stellen Sie ein unterstütztes Modell erneut bereit.

### 2. Verfügbare Modelle in Ihrer Region prüfen (empfohlen)

Führen Sie das integrierte Modellkompatibilitätstool aus, um zu sehen, welche Modelle in Ihrer Region Responses API unterstützen:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

Damit wird Azure ARM live abgefragt und eine Kompatibilitätsmatrix angezeigt — welche Modelle Responses, strukturierte Ausgaben, Tools usw. unterstützen. Verwenden Sie `--filter gpt-5.1,gpt-5.2` zum Eingrenzen der Ergebnisse oder `--json` für Skripting.

### 3. Vollständige Referenz zur Modellunterstützung

- **Live-Abfrage**: `python migrate.py models` (siehe oben — regionsspezifisch und stets aktuell)
- **Verfügbarkeit durchsuchen**: [Modellübersicht und regionale Verfügbarkeit](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **Schnellstart und Anleitung**: **https://aka.ms/openai/start**

### ⚠️ Einschränkungen älterer Modelle

> **WARNUNG**: Ältere Modelle (also Modelle vor `gpt-4.1`) unterstützen möglicherweise nicht alle Funktionen der Responses API vollständig.
>
> Bekannte Einschränkungen älterer Modelle:
> - **`reasoning` Parameter**: Wird von vielen Modellen ohne Reasoning nicht unterstützt. Migrieren Sie `reasoning` nur, wenn der Parameter bereits im ursprünglichen Code vorhanden war.
> - **`seed` Parameter**: Wird von der Responses API überhaupt nicht unterstützt — entfernen Sie ihn aus allen Anfragen.
> - **Strukturierte Ausgabe über `text.format`**: Ältere Modelle setzen `strict: true` JSON-Schemas möglicherweise nicht zuverlässig durch.
> - **Tool-Orchestrierung**: GPT-5+ orchestriert Tool-Aufrufe als Teil des internen Reasonings. Ältere Modelle funktionieren weiterhin mit Responses, verfügen aber nicht über diese tiefe Integration.
> - **Temperature-Einschränkungen**: Bei der Migration zu `gpt-5`muss temperature weggelassen oder auf `1`gesetzt werden. Für ältere Modelle gilt diese Einschränkung nicht.

### O-Serie-Reasoning-Modelle (o1, o3-mini, o3, o4-mini)

Für Modelle der O-Serie gelten besondere Parametereinschränkungen. Bei der Migration von Apps, die auf Modelle der O-Serie ausgerichtet sind:

- **`temperature`**: Muss `1` (lauten oder weggelassen werden). Modelle der O-Serie akzeptieren keine anderen Werte.
- **`max_completion_tokens` → `max_output_tokens`**: Apps, die das Azure-spezifische `max_completion_tokens` verwenden, müssen zu `max_output_tokens`wechseln. Legen Sie hohe Werte fest, (4096+) da Reasoning-Tokens auf das Limit angerechnet werden.
- **`reasoning_effort`**: Wenn die App `reasoning_effort` (low/medium/high)verwendet, behalten Sie es bei — die Responses API unterstützt diesen Parameter für Modelle der O-Serie.
- **Streaming-Verhalten**: Modelle der O-Serie puffern die Ausgabe möglicherweise, bis das Reasoning abgeschlossen ist, bevor sie Text-Delta-Ereignisse ausgeben. Streaming funktioniert weiterhin, aber das erste `response.output_text.delta` kann später eintreffen als bei GPT-Modellen.
- **`top_p`**: Wird bei Modellen der O-Serie nicht unterstützt — entfernen Sie es, falls vorhanden.
- **Tool-Nutzung**: Modelle der O-Serie unterstützen Tools über die Responses API genauso wie GPT-Modelle, aber die Qualität der Tool-Aufruf-Orchestrierung variiert je nach Modell.

**Maßnahme — proaktive Modellhinweise**: Prüfen Sie während der Scanphase, auf welches Modell die App ausgerichtet ist (Bereitstellungsnamen, Umgebungsvariablen, Konfiguration). Wenn das Modell älter ist als `gpt-4.1` (nicht gpt-4.1+), informieren Sie den Benutzer proaktiv:
- Die Migration funktioniert mit dem aktuellen Modell für einfachen Text, Chat, Streaming und Tools.
- Neuere Modelle (`gpt-5.1`, `gpt-5.2`) bieten eine bessere Tool-Orchestrierung, eine zuverlässigere Durchsetzung strukturierter Ausgaben, Reasoning und eine regionale Verfügbarkeit über mehrere Regionen hinweg.
- Der Benutzer sollte ein Upgrade seiner Bereitstellung in Betracht ziehen, wenn es passt — die Migration wird dadurch nicht blockiert.

Blockieren oder verweigern Sie die Migration nicht aufgrund der Modellversion. Der Hinweis dient nur zur Information.

### GitHub Models unterstützt die Responses API NICHT

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) unterstützt die Responses API nicht.**

Wenn die Codebasis einen Codepfad für GitHub Models enthält, (suchen Sie nach `base_url` mit Verweis auf `models.github.ai` oder `models.inference.ai.azure.com`), **entfernen Sie ihn während der Migration vollständig** . Für die Responses API sind Azure OpenAI, OpenAI oder ein kompatibler lokaler Endpunkt erforderlich (z. B. Ollama mit Responses-Unterstützung).

Maßnahme während des Scans:
- Kennzeichnen Sie alle Codepfade für GitHub Models, die entfernt werden müssen.

---

## Framework-Migration

Viele Apps verwenden übergeordnete Frameworks auf Basis von OpenAI. Bei deren Migration ändern sich die APIs des Frameworks selbst — nicht nur die zugrunde liegenden OpenAI-Aufrufe.

### Microsoft Agent Framework (MAF)

**Prüfen Sie zuerst Ihre MAF-Version** — die Migration hängt davon ab, ob Sie MAF 1.0.0+ oder eine Beta vor Version 1.0.0/rc verwenden.

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **verwendet bereits die Responses API** — keine Migration erforderlich. Wenn die Codebasis das veraltete `OpenAIChatCompletionClient` (verwendet, das `chat.completions.create`)nutzt, ersetzen Sie es durch `OpenAIChatClient`.

| Vorher | Nachher |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

So prüfen Sie Ihre Version: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF vor Version 1.0.0 (Beta-/rc-Versionen)

In MAF-Versionen vor 1.0.0 wurde `OpenAIChatClient` Chat Completions verwendet. Aktualisieren Sie auf `agent-framework-openai>=1.0.0` wo `OpenAIChatClient` standardmäßig die Responses API verwendet.

Es sind keine weiteren Änderungen erforderlich — die `Agent` und Tool-APIs bleiben unverändert.

### LangChain (`langchain-openai`)

Fügen Sie `use_responses_api=True` zu `ChatOpenAI()`hinzu. Aktualisieren Sie außerdem den Zugriff auf die Antwort von `.content` zu `.text`.

| Vorher | Nachher |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

Vollständige Codebeispiele für Vorher- und/Nachher finden Sie im [cheat-sheet.md](./references/cheat-sheet.md).

---

## Migrationshinweise für das Frontend

> **Die Responses API betrifft die Serverseite.** Migrieren Sie Ihr Python-Backend; der HTTP-Vertrag des Frontends sollte unverändert bleiben, sofern Ihr Backend nicht nur eine dünne Durchleitung ist — in diesem Fall sollten Sie die Übernahme der Responses-Anfrageform in Betracht ziehen, um eine Übersetzungsschicht zu vermeiden. Wenn das Frontend OpenAI direkt mit einem clientseitigen Schlüssel aufruft, verlagern Sie diese Aufrufe zunächst in ein Backend.

### `@microsoft/ai-chat-protocol` veraltet

Das `@microsoft/ai-chat-protocol` npm-Paket ist veraltet und sollte ersetzt werden durch [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream). Wenn Sie es in einem Frontend finden:

1. Ersetzen Sie den CDN-Script-Tag:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. Entfernen Sie die `AIChatProtocolClient` Instanziierung (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. Ersetzen Sie `client.getStreamedCompletion(messages)` durch einen direkten `fetch()` Aufruf des Backend-Streaming-Endpunkts.
4. Ersetzen Sie `for await (const response of result)` durch `for await (const chunk of readNDJSONStream(response.body))`.
5. Aktualisieren Sie den Eigenschaftszugriff von `response.delta.content` / `response.error` zu `chunk.delta.content` / `chunk.error`.

---

## Ziele

- Ermitteln Sie alle Python-Aufrufstellen, die Chat Completions oder Legacy Completions mit Azure OpenAI verwenden.
- Schlagen Sie einen Migrationsplan und eine Reihenfolge für die Python-Codebasis vor.
- Nehmen Sie sichere, minimale Änderungen vor, um zur Responses API zu wechseln.
- Aktualisieren Sie Aufrufer so, dass sie das Ausgabeschema von Responses verwenden; keine Backward-Kompatibilitäts-Wrapper.
- Führen Sie Tests/und Linter aus; beheben Sie durch die Migration verursachte triviale Fehler.
- Erstellen Sie kleine, gut prüfbare Änderungssätze und geben Sie eine abschließende Zusammenfassung mit Diffs aus (keine Commits erstellen).

---

## Leitplanken

- Ändern Sie nur Dateien innerhalb des Git-Arbeitsbereichs. Schreiben Sie niemals außerhalb davon.
- Behalten Sie keine Abwärtskompatibilitäts-Shims bei; migrieren Sie den Code auf die neue API-Form.
- Hinterlassen Sie keine veralteten/Übergangskommentare oder Sicherungsdateien.
- Behalten Sie die Streaming-Semantik bei, wenn sie zuvor verwendet wurde; andernfalls verwenden Sie kein Streaming.
- Holen Sie vor dem Ausführen von Befehlen oder Netzwerkaufrufen eine Genehmigung ein, wenn der Genehmigungsmodus aktiv ist.
- Führen Sie keine `git add`/`git commit`/`git push`aus; nehmen Sie nur Änderungen im Arbeitsbaum vor.

---

## Schritt 0: Azure-OpenAI-Client-Migration (Voraussetzung)

Wenn die Codebasis `AzureOpenAI` oder `AsyncAzureOpenAI` Konstruktoren verwendet, migrieren Sie zuerst zu den standardmäßigen `OpenAI` / `AsyncOpenAI` Konstruktoren. Die Azure-spezifischen Konstruktoren sind veraltet in `openai>=1.108.1`.

### Warum der v1-API-Pfad?

Der neue `/openai/v1` Endpunkt verwendet den standardmäßigen `OpenAI()` Client anstelle von `AzureOpenAI()`, erfordert keinen `api_version` Parameter und funktioniert bei OpenAI und Azure OpenAI identisch. Derselbe Clientcode ist zukunftssicher — keine Versionsverwaltung erforderlich.

### Wichtige Änderungen

| Vorher | Nachher |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | Vollständig entfernen |

### Bereinigungscheckliste

- Entfernen Sie das `api_version` Argument aus der Client-Erstellung.
- Entfernen Sie die `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` Umgebungsvariablen aus `.env`, App-Einstellungen und Bicep-/Infrastrukturdateien.
- Benennen Sie `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` um in `.env`, in den App-Einstellungen, in der Bicep-/Infrastruktur und in Test-Fixtures (gemäß der Standardkonvention des Azure Identity SDK).
- Stellen Sie sicher, dass `openai>=1.108.1` in `requirements.txt` oder `pyproject.toml`.

### Migration von Umgebungsvariablen

| Alte Umgebungsvariable | Aktion | Hinweise |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **Entfernen** | Keine `api_version` erforderlich beim v1-Endpunkt |
| `AZURE_OPENAI_API_VERSION` | **Entfernen** | Wie oben |
| `AZURE_OPENAI_CLIENT_ID` | **Umbenennen** → `AZURE_CLIENT_ID` | Standardkonvention des Azure Identity SDK für `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **Beibehalten** | Weiterhin erforderlich für die Erstellung von `base_url` Konstruktoren |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **Beibehalten** | Wird verwendet als `model` Parameter in `responses.create` |
| `AZURE_OPENAI_API_KEY` | **Beibehalten** | Wird verwendet als `api_key` für schlüsselbasierte Authentifizierung |

Codebeispiele zur Client-Einrichtung (synchron, asynchron, Entra ID, API-Schlüssel, mandantenübergreifend)finden Sie in [cheat-sheet.md](./references/cheat-sheet.md).

---

## Schritt 1: Aufrufstellen mit veralteter API ermitteln

Führen Sie das Skript [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) aus, um alle Aufrufstellen zu finden, die migriert werden müssen:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

Oder führen Sie diese Suchen manuell aus — jeder Treffer ist ein Migrationsziel:

```bash
# Legacy API calls (must rewrite)
rg "chat\.completions\.create"
rg "ChatCompletion\.create"
rg "Completion\.create"

# Deprecated Azure client constructors (must replace)
rg "AzureOpenAI\("
rg "AsyncAzureOpenAI\("

# Response shape access patterns (must update)
rg "choices\[0\]\.message\.content"
rg "choices\[0\]\.delta\.content"
rg "choices\[0\]\.message\.function_call"
rg "choices\[0\]\.message\.tool_calls"

# Tool definitions in old nested format (must flatten)
rg '"function":\s*{\s*"name"'
rg "pydantic_function_tool"

# Tool results in old format (must convert to function_call_output)
rg '"role":\s*"tool"'
rg '"tool_call_id"'

# Deprecated parameters (must remove or rename)
rg "response_format"
rg "max_tokens\b"        # rename to max_output_tokens
rg "['\"]seed['\"]"      # remove entirely

# Deprecated env vars (clean up)
rg "AZURE_OPENAI_API_VERSION|AZURE_OPENAI_VERSION"
rg "AZURE_OPENAI_CLIENT_ID"  # should be AZURE_CLIENT_ID

# GitHub Models endpoints (must remove — Responses API not supported)
rg "models\.github\.ai|models\.inference\.ai\.azure"

# Framework-level legacy patterns (must update)
rg "OpenAIChatCompletionClient"  # MAF 1.0.0+: replace with OpenAIChatClient
rg "ChatOpenAI\(" | grep -v "use_responses_api"  # LangChain: needs use_responses_api=True

# Test infrastructure (must update)
rg "ChatCompletionChunk|AsyncCompletions\.create" tests/
rg "_azure_ad_token_provider" tests/
rg "prompt_filter_results|content_filter_results" tests/
rg "choices\[0\]" tests/

# Content filter error body access (must update — structure changed)
rg 'innererror.*content_filter_result|error\.body\["innererror"\]'
rg "content_filter_result\[" # old singular form — now content_filter_results (plural) inside content_filters array

# Raw HTTP calls to Chat Completions endpoint (must update URL)
rg "/openai/deployments/.*/chat/completions"
rg "api-version="
```

### Heuristiken (Ermitteln und umschreiben)

- **Chat-Completions-Client**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Azure-Client-Konstruktoren**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **Tools**: Konvertieren Sie Funktionsaufruf-Tooldefinitionen vom verschachtelten Format (`{"type": "function", "function": {"name": ...}}`) in das flache Responses-Format (`{"type": "function", "name": ...}`); verwenden Sie `tool_choice`; geben Sie Tool-Ergebnisse als `{"type": "function_call_output", "call_id": ..., "output": ...}` Elemente zurück (nicht `{"role": "tool", ...}`).
- **Tool-Roundtrips**: wenn das Modell Funktionsaufrufe zurückgibt, füge `response.output` Elemente zur Unterhaltung hinzu (kein manuelles `{"role": "assistant", "tool_calls": [...]}` dict), und füge dann `function_call_output` Elemente für jedes Ergebnis hinzu.
- **Few-Shot-Tool-Beispiele**: wenn die Unterhaltung hartcodierte Beispiele für Tool-Aufrufe enthält, wandle sie in `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` Elemente um. IDs müssen mit `fc_`.
- **`pydantic_function_tool()`**: dieser Helper generiert weiterhin das alte verschachtelte Format und ist **nicht kompatibel** mit `responses.create()`. Ersetze ihn durch manuelle Tool-Definitionen oder einen Wrapper zum Abflachen.
- **Mehrere Gesprächsrunden**: verwalte den Gesprächsverlauf in der App; übergib vorherige Gesprächsrunden über `input` Elemente.
- **Formatierung**: ersetze Chat's oberste Ebene `response_format` durch `text.format` in Responses. Kanonische Form: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **Inhaltselemente**: ersetze Chat `content[].type: "text"` durch Responses `content[].type: "input_text"` für Benutzer-/und Systemnachrichten.
- **Bildinhaltselemente**: ersetze Chat `content[].type: "image_url"` durch Responses `content[].type: "input_image"`. Das `image_url` Feld ändert sich von einem verschachtelten Objekt `{"url": "..."}` in eine einfache Zeichenfolge. Beispiele für vorher/und nachher findest du im Spickzettel.
- **Reasoning-Aufwand**: **migriere nur `reasoning` wenn es bereits im ursprünglichen Code vorhanden ist**.
- **Fehlerbehandlung für Inhaltsfilter**: die Fehlerstruktur des Antworttexts hat sich geändert. Chat Completions verwendete `error.body["innererror"]["content_filter_result"]` (Singular); die Responses API verwendet `error.body["content_filters"][0]["content_filter_results"]` (Plural, innerhalb eines Arrays). Code, der auf `innererror` zugreift, löst `KeyError`aus. Passe ihn an den neuen Pfad an.
- **Direkte HTTP-Aufrufe**: wenn die App die Azure OpenAI REST API direkt aufruft (über `requests`, `httpx`, usw.) mit `/openai/deployments/{name}/chat/completions?api-version=...`, ändere es zu `/openai/v1/responses`. Der Anforderungstext ändert sich: `messages` → `input`, füge hinzu `max_output_tokens` und `store: false`, entferne `api-version` Abfrageparameter. Der Antworttext ändert sich: `choices[0].message.content` → `output[0].content[0].text` (Hinweis: `output_text` ist eine praktische SDK-Eigenschaft, die im rohen REST-JSON nicht vorhanden ist).

---

## Schritt 2: Migration durchführen

### Migrationshinweise (Chat Completions → Responses)

- **Warum migrieren?**: Responses ist die einheitliche API für Text, Tools und Streaming; Chat Completions ist veraltet. Für GPT-5 ist Responses erforderlich, um die beste Leistung zu erzielen.
- **HTTP**: Der Azure-Endpunkt wechselt von `/openai/deployments/{name}/chat/completions` zu `/openai/v1/responses`.
- **Felder**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` bleibt bestehen.
- **Formatierung**: `response_format` → `text.format` mit einem passenden Objekt.
- **Inhaltselemente**: Ersetze Chat `content[].type: "text"` durch Responses `content[].type: "input_text"` für System-/und Benutzernachrichten.
- **Bildinhaltselemente**: Ersetze Chat `content[].type: "image_url"` durch Responses `content[].type: "input_image"`. Wandle das `image_url` Feld von `{"image_url": {"url": "..."}}` in `{"image_url": "..."}` (eine einfache Zeichenfolge um – entweder eine HTTPS-URL oder einen `data:image/...;base64,...` Daten-URI).

### Referenz zur Parameterzuordnung

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (Array von Elementen) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (Objekt) |
| `temperature` | `temperature` (unverändert) |
| `stop` | `stop` (unverändert) |
| `frequency_penalty` | `frequency_penalty` (unverändert) |
| `presence_penalty` | `presence_penalty` (unverändert) |
| `tools` / Funktionsaufrufe | `tools` (unverändert) |
| `seed` | **Entfernen** (nicht unterstützt) |
| `store` | `store` (gesetzt auf `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (einfache Zeichenfolge) |

Vollständige Codebeispiele für vorher/und nachher findest du in [cheat-sheet.md](./references/cheat-sheet.md).

Informationen zur Migration der Testinfrastruktur (Mocks, Snapshots, Assertions)findest du in [test-migration.md](./references/test-migration.md).

Hinweise zur Fehlerbehebung und Fallstricke findest du in [troubleshooting.md](./references/troubleshooting.md).

---

## Datenaufbewahrung und Zustand

- Setze `store: false` für alle Responses-Anfragen.
- Verlasse dich nicht auf vorherige Nachrichten-IDs oder serverseitig gespeicherten Kontext; verwalte den Zustand clientseitig und beschränke Metadaten auf ein Minimum.

---

## Abnahmekriterien

### Prüfpunkte auf Codeebene (alle müssen erfüllt sein)

- [ ] Keine Treffer für `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` in migrierten Dateien.
- [ ] Keine Treffer für `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — alle Konstruktoren verwenden `OpenAI`/`AsyncOpenAI` mit dem v1-Endpunkt.
- [ ] Keine Treffer für `rg "models\.github\.ai|models\.inference\.ai\.azure"` — Codepfade für GitHub Models wurden entfernt.
- [ ] Keine Treffer für `rg "OpenAIChatCompletionClient"` — MAF-Code ab Version 1.0.0 verwendet `OpenAIChatClient` (das die Responses API verwendet). Bei Versionen vor 1.0.0 auf `agent-framework-openai>=1.0.0`.
- [ ] Alle `ChatOpenAI(...)` Aufrufe enthalten `use_responses_api=True`.
- [ ] Keine Treffer für `rg "choices\[0\]"` — der gesamte Zugriff auf Antworten verwendet `resp.output_text` oder das Responses-Ausgabeschema.
- [ ] Kein `response_format` auf oberster Ebene; alle strukturierten Ausgaben verwenden `text={"format": {...}}`.
- [ ] `openai>=1.108.1` und `azure-identity` in `requirements.txt` oder `pyproject.toml`; Abhängigkeiten wurden neu installiert.
- [ ] `store=False` bei jedem `responses.create` Aufruf gesetzt.
- [ ] Kein `api_version` bei der Client-Erstellung; `AZURE_OPENAI_API_VERSION` aus Umgebungsdateien und Infrastruktur entfernt.

### Prüfpunkte für die Testinfrastruktur (alle müssen erfüllt sein)

- [ ] Keine Treffer für `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] Keine Treffer für `rg "_azure_ad_token_provider" tests/` — Assertions wurden so angepasst, dass sie prüfen auf `isinstance(client, AsyncOpenAI)` oder `base_url`.
- [ ] Keine Treffer für `rg "prompt_filter_results|content_filter_results" tests/` — Azure-spezifische Filter-Mocks wurden entfernt.
- [ ] Mock-Fixtures verwenden `kwargs.get("input")` nicht `kwargs.get("messages")`.
- [ ] Snapshot- / Golden-Dateien wurden auf die Responses-Streaming-Form aktualisiert (kein `choices[0]`, `function_call`, `logprobs`, usw.).
- [ ] `pytest` besteht nach allen Testanpassungen ohne Fehler.

### Funktionale Prüfpunkte (manuell oder über ein Test-Harness überprüfen)

- [ ] **Einfache Vervollständigung**: Nicht-Streaming- `responses.create` liefert ein nicht leeres `output_text`.
- [ ] **Streaming-Parität**: wenn der ursprüngliche Code Streaming verwendete, streamt der migrierte Code und liefert `response.output_text.delta` Ereignisse mit nicht leeren Deltas.
- [ ] **Strukturierte Ausgabe**: bei Verwendung von `text.format` mit `json_schema`, `json.loads(resp.output_text)` erfolgreich ist und dem Schema entspricht.
- [ ] **Tool-Aufruf-Schleife**: wenn Tools verwendet werden, ruft das Modell sie auf, die App führt sie aus und die Folgeanfrage liefert ein endgültiges `output_text` (keine Endlosschleife).
- [ ] **Async-Parität**: wenn `AsyncAzureOpenAI` verwendet wurde, funktioniert `AsyncOpenAI` gleichwertig mit `await`.
- [ ] **Fehlerrate**: keine neuen 400-/401/oder 404-Fehler im Vergleich zur Ausgangsbasis vor der Migration.

### Ergebnisse

- Die Zusammenfassung enthält die bearbeiteten Dateien, vorherige/und nachherige Anzahlen veralteter Aufrufstellen sowie nächste Schritte.
- Änderungen sind ausschließlich Bearbeitungen im Arbeitsverzeichnis (keine Commits).

---

## Anforderungen an die SDK-Version

| Paket | Mindestversion |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | aktuellste Version (für EntraID-Authentifizierung) |

---

## Referenzen

- [Spickzettel — alle Codeausschnitte](./references/cheat-sheet.md)
- [Testmigration — Mocks, Snapshots, Assertions](./references/test-migration.md)
- [Fehlerbehebung — Fehler, Risikotabelle, Fallstricke](./references/troubleshooting.md)
- [detect_legacy.py — automatisierter Scanner](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Azure OpenAI Starter Kit](https://aka.ms/openai/start)
- [Azure OpenAI Responses API-Dokumentation](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Lebenszyklus der Azure OpenAI API-Versionen](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [OpenAI Responses API-Referenz](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->