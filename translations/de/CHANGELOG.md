# Änderungsprotokoll

Alle wichtigen Änderungen am Kurs **KI-Agenten für Anfänger** sind in dieser Datei dokumentiert.

## [Veröffentlicht] — 02.12.2026

### Hinzugefügt

- **Übersicht der Microsoft-Agententypen** in [Lesson 02](../../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): Vergleichstabellen für Microsoft 365 Copilot deklarative/benutzerdefinierte Engine-Agenten und Microsoft Foundry Prompt-, sprachbasierte Prompt- und gehostete Agenten; Microsoft Copilot Harness (Vorschau) Laufzeitanleitung; eine Entscheidungshilfe und drei Wissensabfragefragen.
- **Querverweise** von [Lesson 01](./01-intro-to-ai-agents/README.md), [Lesson 14](./14-microsoft-agent-framework/README.md) und [Lesson 16](./16-deploying-scalable-agents/README.md), plus Links zu Kontext-Engineering und Speicher in den Lessons 12 und 13.

### Geändert

- **Leitfaden für Lesson 02-Services** verwendet jetzt Microsoft Foundry Agent Service (ehemals Azure AI Agent Service), entfernt die pauschale Offenbarung als öffentliche Vorschau, unterscheidet den V2-Stack des Kurses von Legacy Thread/Run-SDK-Beispielen und verlinkt aktuelle Dokumentation.
- **Leitfaden zur Bereitstellung in Lesson 16** unterscheidet jetzt das eigene Orchestrieren in einem gehosteten Agenten von der Foundry-gemanagten Orchestrierung in einem Prompt-Agenten. Die Microsoft Copilot Harness Vorschau wird für Produktionsanwendungen nicht empfohlen.
- **Korrekturen für aktuelle Quellen** beinhalten Work IQ Dev Tools als empfohlenen Pro-Code-Pfad für unterstützte Microsoft 365 deklarative Agentenszenarien und die Option von Copilot Studio, einen Harness-betriebenen Agenten aus einem Standard-Harness-Agenten zu erstellen.

### Hinweise und bekannte Einschränkungen

- Foundry deklarative Workflows (Vorschau) wurden am **1. Dezember 2026** eingestellt; die Übersicht verweist auf Microsoft Agent Framework Code-basierte Orchestrierung und Migrationsanleitungen.
- Quellen geprüft am **2. Dezember 2026**. Codebeispiele, Notebooks, Abhängigkeiten und CI sind unverändert. Übersetzungen und übersetzte Bilder werden nach dem Merge vom Co-op Translator übernommen.

## [Veröffentlicht] — 14.07.2026

Diese Version stellt den Kurs von zwei neu eingestellten Modellen um, migriert die verbleibenden Lesson-Notebooks zur stabilen Microsoft Agent Framework API und validiert die Python-Notebooks gegen eine aktive Microsoft Foundry-Implementierung.

### Geändert

- **Umstellung von eingestellten Modellen (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Sowohl `gpt-4.1` als auch `gpt-4.1-mini` sind jetzt eingestellt (veröffentlichter Außerdienststellungsdatum **14. Oktober 2026**). Jeglicher Kursverweis (Dokumentation, `.env.example`, Python/.NET-Notebooks und Beispiele) wurde durch das nicht eingestellte `gpt-5-mini` ersetzt. Das Model-Routing-Beispiel in Lesson 16 stellt weiterhin einen kleinen/großen Kontrast dar, indem es `gpt-5-nano` (klein) und `gpt-5-mini` (groß) nutzt. Eingebundene Drittanbieterdaten ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), der historische GitHub Models-Text und die Fähigkeitsnotizen der `azure-openai-to-responses`-Skill wurden absichtlich nicht geändert.
- **Notizbuch zur Übergabe von Lektion 14 auf die stabile API migriert.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) verwendet jetzt `agent_framework.orchestrations.HandoffBuilder` mit `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, auf `event.type` basierendem Streaming und `FoundryChatClient` (ersetzt die entfernten pre-1.0 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` Symbole).
- **Notizbuch zur Mensch-in-der-Schleife in Lektion 14 auf die stabile API migriert.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) pausiert jetzt über `ctx.request_info(...)` + `@response_handler` (ersetzt die entfernten `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), baut mit `WorkflowBuilder(start_executor=..., output_executors=[...])`, steuert strukturierte Ausgaben durch `default_options={"response_format": ...}` und verwendet eine skriptgestützte Antwort, sodass das Notizbuch unbeaufsichtigt ausgeführt werden kann (kein blockierendes `input()`).
- **Umgebungskonfiguration** ([.env.example](../../.env.example)): Modellbereitstellungsnamen wurden auf `gpt-5-mini` umgestellt; `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (Lektion 16 Routing) und das zuvor fehlende `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (Lektion 15 Browser-Nutzung) hinzugefügt.
- **Abhängigkeiten** ([requirements.txt](../../requirements.txt)): `agent-framework`, `agent-framework-foundry` und `agent-framework-openai` auf `~=1.10.0` festgelegt für eine in sich stimmige, validierte Menge (1.11.0 bringt experimentelle Breaking Changes für die in diesen Lektionen genutzten Oberflächen).

### Anmerkungen und bekannte Einschränkungen

- **Validiert gegen live Microsoft Foundry.** Die Python-Notizbücher wurden headless mit `nbconvert` gegen ein Microsoft Foundry-Projekt mit `gpt-5-mini` (und `gpt-5-nano` für Lektion 16 Routing) ausgeführt. Bereitstellen Sie gleichwertige, nicht veraltete Modelle in Ihrem eigenen Projekt; die Notizbücher lesen den Bereitstellungsnamen aus `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT` aus.
- **Benötigt für einige Lektionen noch zusätzliche Ressourcen.** Lektion 05 benötigt Azure AI Search; der Bing-Verankerungs-Workflow in Lektion 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) benötigt eine Bing-Verbindung und Microsoft Foundry Agent Service gehostete Tools; Lektion 13 (Cognee) und Lektion 17 (Foundry Local) benötigen eigene Laufzeitumgebungen.

## [Veröffentlicht] — 2026-07-13

Dieses Release fügt zwei neue Lektionen hinzu, die den Bereitstellungsbogen abschließen — Skalierung von Agenten bis zu Microsoft Foundry und hinunter zu einem einzelnen Arbeitsplatz — plus eine Smoke-Test-Pipeline, aktualisierte Kursnavigation, neue Lernendenfertigkeiten und aktualisiertes Branding.

### Hinzugefügt

- **Lektion 16 — Bereitstellung skalierbarer Agenten mit Microsoft Foundry.** Neue Lektion [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) und ausführbares Notizbuch [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb), welches einen produktiven Kundenbetreuungsagenten aufbaut (Tools, RAG, Speicher, Modell-Routing, Antwort-Caching, menschliche Zustimmung, eine Evaluierungsschranke und OpenTelemetry-Tracing), mit Entwicklungs-/Bereitstellungs-/Laufzeit-Mermaid-Diagrammen, einer Wissensüberprüfung, einer Aufgabe und einer Herausforderung.
- **Lektion 17 — Erstellung lokaler KI-Agenten mit Foundry Local und Qwen.** Neue Lektion [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) und Notizbuch [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb), welches einen vollständig gerätebasierten Ingenieursassistenten aufbaut (Qwen Funktionsaufrufe via Foundry Local, sandboxed Dateitools, lokales RAG mit Chroma, optionales lokales MCP), mit nur lokalem / lokal-RAG / Tool-Aufruf Diagrammen, Wissensüberprüfung, Aufgabe und Herausforderung.
- **Smoke-Test-Pipeline.** Neuer [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) Workflow [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) sowie Kataloge pro Lektion unter [tests/](./tests/README.md) für die bereitstellbaren Agenten in Lektionen 01, 04, 05 und 16, mit einer Index-README, die jeden Katalog der jeweiligen Lektion und dem Agentennamen zuordnet. Lektion 16 erhält eine Sektion "Validierung eines bereitgestellten Agenten mit Smoke-Tests"; Lektionen 01/04/05 erhalten einen optionalen Smoke-Test-Verweis.
- **Lernendenfertigkeiten.** Neue Agentenfertigkeiten unter `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (vereint die Anleitung der Lektionen 16 und 17) und [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (wie die Notizbuchbeispiele gegen eine Live Microsoft Foundry / Azure OpenAI Umgebung validiert werden).
- **Notebook-Validierungs-Runner.** Neuer [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1), der jedes Python-Notebook headless mit `nbconvert` ausführt und eine BESTANDEN/FEHLER-Matrix ausdruckt (plus `results.json`). Erkennt automatisch das Repository-Stammverzeichnis und Python, schließt standardmäßig Nicht-Kurs-Notebooks (`.venv`, `site-packages`, `translations`, Skill-Vorlagen-Assets) und `.NET` Notebooks aus, und unterstützt `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet` und `-Python`.
- **Kursnavigation.** Vorher/Nächste-Lektion-Links zu Lektionen 11–15 hinzugefügt (zuvor fehlend), so dass der gesamte Kurs 00 → 18 in beide Richtungen verketten kann.
- **Neue Thumbnails.** Lektionsthumbnails für Lektionen 16 und 17, plus ein aktualisiertes Repository-Social-Image [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (bewirbt nun die zwei neuen Lektionen und die `aka.ms/ai-agents-beginners` URL).
- **Abhängigkeiten** ([requirements.txt](../../requirements.txt)): `foundry-local-sdk` und `chromadb` für Lektion 17 hinzugefügt.

### Geändert

- **Haupt-[README.md](./README.md)** Lektionstabelle: Lektionen 16 und 17 verlinken jetzt zu ihrem Inhalt (vorher "Coming Soon"); Repository-Bild auf `repo-thumbnailv3.png` aktualisiert.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: Lektionen 16 und 17 zum Lektion-für-Lektion-Leitfaden und den Lernpfaden hinzugefügt sowie eine Sektion "Validierung von bereitgestellten Agenten mit Smoke Tests".
- **[AGENTS.md](./AGENTS.md)**: Lektionenzahl/-beschreibung (00–18) aktualisiert, Smoke-Test-Validierungssektion hinzugefügt und Beispielbenennungen für Lektion 16/17 eingefügt.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "Vorherige Lektion" zeigt nun auf Lektion 17 (war Lektion 15) und schließt die Verkettung.
- **Standardisierte Modellreferenzen bei nicht veralteten Modellen.** Alle `gpt-4o` / `gpt-4o-mini` Referenzen im Kurs (Dokumentation, `.env.example`, Python/.NET Notizbücher und Beispiele) durch `gpt-4.1-mini` ersetzt — `gpt-4o` (alle Versionen) wird 2026 eingestellt. Lektion 16 Modell-Routing-Beispiel erhält einen kleinen/großen Kontrast mit `gpt-4.1-mini` (klein) und `gpt-4.1` (groß). Python-Notizbücher wählen jetzt Modell aus Umgebungsvariablen (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) statt feste Modellnamen.

### Anmerkungen und bekannte Einschränkungen

- **Nicht gegen live Azure ausgeführt.** Die neuen Lektionen-Notizbücher sind pädagogische Beispiele; führen Sie sie gegen Ihre eigene Microsoft Foundry / Foundry Local Umgebung aus und validieren Sie sie. Der Smoke-Test Workflow erfordert, dass Sie den Lektionen-Agenten bereitstellen und Azure OIDC-Geheimnisse (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) mit der **Azure AI User** Rolle auf Foundry-Projektumfang konfigurieren.
- **Lektion 17 ist lokal nur.** Es gibt keinen Foundry Responses Endpunkt, daher gilt der Smoke-Test-Workflow nicht; validieren Sie es durch Ausführen des Notizbuchs auf Ihrem Arbeitsplatz.

## [Veröffentlicht] — 2026-07-06

Dieses Release migriert den Kurs auf die **Azure OpenAI Responses API**, standardisiert Produktnamen auf **Microsoft Foundry** und das **Microsoft Agent Framework (MAF)**, stellt GitHub Models ein, aktualisiert SDK-Versionen und fügt neue Inhalte zu lokalen Modellen und dem Hosting anderer Frameworks auf Foundry hinzu.

### Hinzugefügt

- **Migrationsfertigkeit** — Installierte die [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agentenfertigkeit (aus [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) unter `.agents/skills/`, inkl. Verweise und Scanner-Skript.
- **Foundry Local (Modelle auf Gerät ausführen)** — Neue Sektion "Alternativer Anbieter: Foundry Local" in [00-course-setup/README.md](./00-course-setup/README.md), welche Installation (`winget` / `brew`), `foundry model run`, `foundry-local-sdk` und die Anbindung von `FoundryLocalManager` an das Microsoft Agent Framework via `OpenAIChatClient` behandelt.
- **Hosting von LangChain / LangGraph Agenten auf Microsoft Foundry** — Neue Sektion in [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) plus ausführbares Beispiel [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) mit `langchain-azure-ai[hosting]` und `ResponsesHostServer` (dem `/responses`-Protokoll), basierend auf [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Neue Sektion "Echtes Beispiel: Microsoft Project Opal" in [15-browser-use/README.md](./15-browser-use/README.md) stellt Opal als Agenten für Unternehmenscomputer-Nutzung dar und setzt ihn in Bezug zum Kurs (Mensch-in-der-Schleife, Vertrauen/Sicherheit, Planung, Fertigkeiten).
- **Zweite Lektion 02 Python-Beispiel** — Hinzugefügt [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (siehe „Geändert“ — migriert vom ehemaligen Semantic Kernel-Notizbuch) und im Unterrichts-README verlinkt.
- Abschnitt **Modelle und Anbieter** zu [STUDY_GUIDE.md](./STUDY_GUIDE.md) hinzugefügt.

### Geändert

- **Chat Completions → Responses API (Python).** Beispiele, die das Modell direkt aufriefen, wurden von Chat Completions zur Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`) migriert, wobei der `OpenAI`-Client gegen den stabilen Azure OpenAI-`/openai/v1/`-Endpunkt (kein `api_version`) verwendet wird. Betroffene Beispiele sind:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — der vollständige Funktionsaufruf-Durchgang (Werkzeugschema auf das Responses-Format abgeflacht, Werkzeugergebnisse als `function_call_output`, `max_output_tokens` usw. zurückgegeben).
- **GitHub-Modelle → Azure OpenAI.** GitHub-Modelle sind veraltet (Auslauf **Juli 2026**) und unterstützen die Responses API nicht. Alle GitHub-Modelle-Codepfade wurden in Azure OpenAI / Microsoft Foundry über Python- und .NET-Beispiele konvertiert:
  - Python: Lesson 08 Workflow-Notizbücher (`01`–`03`), Lesson 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + Begleit-`.md`-Dokumentation, und die Lesson 08 dotNET-Workflow-Notizbücher/`.md` (`01`–`03`) verwenden jetzt `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` mit `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Das ehemalige `02-semantic-kernel.ipynb` wurde umgeschrieben, um das Microsoft Agent Framework mit Azure OpenAI (Responses API) zu verwenden, und in `02-python-agent-framework-azure-openai.ipynb` umbenannt.
- **Standardisiert auf `FoundryChatClient` + `as_agent`.** README- und Notizbuch-Code, der auf `AzureAIProjectAgentProvider` verwies, wurde auf das kanonische Muster aus Lesson 01 und den Framework-eigenen Beispielen vereinheitlicht: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` mit `provider.as_agent(...)`. Aktualisiert in den READMEs und Notizbüchern der Lektionen 02–14 (z. B. Lesson 13 Memory, alle Lesson 14 Notizbücher, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Produktbenennung.** Im gesamten englischen Inhalt umbenannt:
  - „Azure AI Foundry“ / „Azure AI Studio“ → **Microsoft Foundry**
  - „Azure AI Agent Service“ → **Microsoft Foundry Agent Service**
  - (Unverändert: „Azure OpenAI“, „Azure AI Search“, „Azure AI Inference“ und Umgebungsvariablen-Namen.)
- **Abhängigkeiten** ([requirements.txt](../../requirements.txt)):
  - Festgelegt: `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Festgelegt: `openai>=1.108.1` (Minimum für die Responses API).
  - Entfernt: `azure-ai-inference` (wurde nur von den migrierten GitHub-Modelle-Beispielen verwendet).
- **Umgebungskonfiguration** ([.env.example](../../.env.example)): Entfernt GitHub-Modelle-Variablen (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); hinzugefügt `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT` und optional `AZURE_OPENAI_API_KEY`; Benennung auf Microsoft Foundry aktualisiert.
- **Dokumentation** — Aktualisiert [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md) und [STUDY_GUIDE.md](./STUDY_GUIDE.md) entsprechend (Setup-Umgebungsvariablen, Verifizierungssnippet, Anbieterhinweise, Benennung).

### Entfernt

- GitHub-Modelle-Onboarding-Schritte und Umgebungsvariablen aus den Setup-Dokumenten (von Azure OpenAI / Microsoft Foundry ersetzt).

### Sicherheit / Datenschutz (Bereinigung der öffentlichen Freigabe)

- Aus Jupyter-Notizbüchern alle Ausführungsausgaben entfernt, die eine echte **Azure-Abonnement-ID**, Ressourcengruppen- / Ressourcennamen und Bing-Verbindungs-ID sowie Entwickler-**lokale Dateipfade und Benutzernamen** offenlegten, in:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Verifiziert, dass keine API-Schlüssel, Tokens, Abonnement-IDs oder persönliche Pfade im getrackten englischen Inhalt verbleiben (die verbliebenen `GITHUB_TOKEN`-Verweise sind der GitHub Actions-Token in Workflows und der GitHub MCP-Server-PAT in Lesson 11 Setup — beide legitim und nicht mit GitHub-Modellen verbunden).

### Hinweise und bekannte Einschränkungen

- **Nicht ausgeführt/kompiliert.** Dies sind Bildungsbeispiele, die für API- und Benennungsrichtigkeit aktualisiert wurden; sie wurden nicht gegen Live-Azure-Ressourcen ausgeführt, und die .NET-Beispiele wurden in dieser Umgebung nicht kompiliert. Validieren Sie sie an Ihrer eigenen Microsoft Foundry / Azure OpenAI-Installation.
- **Modellbereitstellung muss die Responses API unterstützen.** Verwenden Sie eine Bereitstellung wie `gpt-4.1-mini`, `gpt-4.1` oder ein `gpt-5.x`-Modell. Ältere Modelle unterstützen die Kernfunktionalitäten der Responses API, aber nicht alle Features.
- **Agent-Framework-Version.** Die Beispiele zielen auf die neueste MAF (`>=1.10.0`). Der kanonische Agent-Erstellungsaufruf ist `client.as_agent(...)`; die APIs wurden anhand der veröffentlichten Framework-Dokumentation und einer installierten Version validiert. Bei Nutzung einer anderen Version bestätigen Sie bitte die Methodenverfügbarkeit (`as_agent` vs `create_agent`).
- **Lesson 08 Workflow-Notizbuch 04** behält absichtlich `AzureAIAgentClient` (aus `agent-framework-azure-ai`), da es Microsoft Foundry Agent Service gehostete Tools verwendet (Bing-Grundlage, Code-Interpreter); es basiert bereits auf Responses.
- **.NET-Standardbereitstellung.** Zwei Lesson 08 dotNET-Workflow-Beispiele hatten zuvor ein bestimmtes Modell fest codiert; jetzt verwenden sie standardmäßig `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Wenn ein Beispiel multimodale / Vision-Eingaben benötigt, legen Sie `AZURE_OPENAI_DEPLOYMENT` auf ein geeignetes Modell fest.
- **Foundry Local** stellt einen OpenAI-kompatiblen **Chat Completions** Endpunkt bereit und ist für lokale Entwicklung gedacht; verwenden Sie Azure OpenAI / Microsoft Foundry für den vollständigen Funktionsumfang der Responses API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->