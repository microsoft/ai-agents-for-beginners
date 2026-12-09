# Änderungsprotokoll

Alle wichtigen Änderungen am Kurs **KI-Agenten für Anfänger** sind in dieser Datei dokumentiert.

## [Veröffentlicht] — 2026-12-07

### Hinzugefügt

- **Anleitung zur Azure-Anmeldung mit persönlichem Konto** in [Kurseinrichtung](./00-course-setup/README.md), einschließlich der Auswahl und optionalen Festlegung eines Mandanten, des Zugriffs auf Foundry-Projekte, der Überprüfung der Einrichtung und der Problembehandlung bei der Authentifizierung.
- **Ausführbare Beispiele für Foundry-Prompt-Agenten und Copilot-Harnesses** in Lektion 02, zusammen mit einer Anleitung zum Vergleich von Prompt-, gehosteten und anderen Microsoft-Agententypen.
- **Optionale Remote-A2A-Abhängigkeiten** in [Lektion 11](./11-agentic-protocols/README.md), getrennt von der Standardinstallation des Kurses, da das Workflow-Notebook die Zusammenarbeit innerhalb eines Prozesses demonstriert.
- **Korrigiertes paralleles Reisebeispiel in Lektion 08**, sodass der Planer unabhängig funktioniert, jede gestreamte Antwort mit der ID ihres Executors gekennzeichnet wird und die Anleitung dem Fan-out-Graphen des Notebooks entspricht und erklärt, wann eine sequenzielle Abhängigkeit sinnvoll ist.

### Geändert

- **Kursübersicht und Lernhinweise überarbeitet** in der Haupt-README und im [Lernleitfaden](./STUDY_GUIDE.md), mit Erläuterungen zu den Pfaden für Foundry, direktes Azure OpenAI und lokale Anbieter sowie Links zu den Voraussetzungen der Lektionen.
- **Authentifizierung für Foundry-gestützte Python-Notebooks des Agent Framework standardisiert** auf Azure CLI-Anmeldeinformationen mit optionaler Mandantenauswahl und hilfreichen Vorabprüfungen. Es sind keine Live-Azure-Einstellungen oder Anmeldeinformationen enthalten.
- **Standardmäßige SDK-Abhängigkeiten aktualisiert** und den optionalen A2A-Adapter sowie das SDK separat in `11-agentic-protocols/code_samples/requirements-a2a.txt` dokumentiert.
- **MCP-Server von Lektion 11 auf die API `MCPServer` des MCP SDK 2.x migriert**, den direkten Client für `streamable_http_client` aktualisiert und die MCP-1.x-Abhängigkeiten der Chainlit-Demo isoliert. Das Protokollbeispiel demonstriert Fortschrittsmeldungen und Anforderung zusätzlicher Angaben, ohne veraltete, vom Server initiierte Sampling- oder Protokollierungsbenachrichtigungen.
- **Anleitung zur Smoke-Test-Autorisierung korrigiert**, sodass für die Workload-Identität Foundry Agent Consumer anstelle der Foundry-User-Rolle des Entwicklers verwendet wird.

### Validierung und Einschränkungen

- Die aktuellen Abhängigkeitsgruppen im Stammverzeichnis und für Chainlit wurden mit `pip install --dry-run` erfolgreich aufgelöst; veröffentlichte Paketindizes bestätigten, dass die festgelegten Versionen von Agent Framework, Azure und MCP aktuell sind.
- Sechs Tests für den MCP-Ereignisspeicher wurden bestanden. Bei einem Loopback-Integrationstest mit MCP SDK 2.3.0 wurden die Tools aufgelistet, eine Anforderung zusätzlicher Angaben angenommen, alle drei Server-Tools ausgeführt und Fortschrittsrückrufe empfangen; außerdem bestand der parallele Reise-Graph den Test mit Agent Framework Core 1.26.0 und lokalen Test-Agenten.
- Eine frühere Live-Validierung umfasste zehn zentrale Python-Notebooks des Agent Framework sowie die Prompt-Agent- und Harness-Beispiele aus Lektion 02; fünf gezielte Authentifizierungstests wurden bestanden. Sie erfolgte vor der aktuellen Aktualisierung der Abhängigkeiten und belegt nicht, dass alle Notebooks mit den aktuellen festgelegten Versionen funktionieren.
- Das optionale A2A-Paketpaar bestand die Abhängigkeitsprüfungen und die lokale Client-Erstellung. Die A2A-Interoperabilität über Remote-Verbindungen wurde nicht getestet.
- Die Anmeldung mit einem persönlichen Konto, die Ausführung gehosteter Foundry-Agenten, Azure-gestützte Notebook-Ausführungen, der Bing-Verbindungsworkflow aus Lektion 08 und die Bereitstellung gehosteter Agenten wurden nicht live getestet; der Workflow aus Lektion 08 wurde mit lokalen Test-Agenten erprobt.
- Es wurden keine Live-Projekteinstellungen oder Anmeldeinformationen hinzugefügt, und Übersetzungsdateien wurden nicht geändert.

## [Veröffentlicht] — 2026-12-02

### Hinzugefügt

- **Übersicht über Microsoft-Agententypen** in [Lektion 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): Vergleichstabellen zu deklarativen Agents und Agents mit benutzerdefinierter Engine für Microsoft 365 Copilot sowie zu Prompt-, sprachbasierten Prompt- und gehosteten Agents in Microsoft Foundry; Hinweise zur Laufzeit des Microsoft Copilot Harness (Vorschau); ein Leitfaden zur Auswahl und drei Fragen zur Wissensüberprüfung.
- **Querverweise** aus [Lektion 01](./01-intro-to-ai-agents/README.md), [Lektion 14](./14-microsoft-agent-framework/README.md) und [Lektion 16](./16-deploying-scalable-agents/README.md) sowie Links zu Context Engineering und Memory in den Lektionen 12 und 13.

### Geändert

- **Diensthinweise in Lektion 02** verwenden jetzt Microsoft Foundry Agent Service (ehemals Azure AI Agent Service), entfernen die pauschale Aussage zur öffentlichen Vorschau, unterscheiden den V2-Stack des Kurses von älteren Beispielen mit Thread-/Run-SDK und verlinken auf aktuelle Dokumentation.
- **Hosting-Hinweise in Lektion 16** unterscheiden jetzt zwischen der Orchestrierung durch den Agenten in einem gehosteten Agenten und der von Foundry verwalteten Orchestrierung in einem Prompt-Agenten. Die Vorschau des Microsoft Copilot Harness wird für Produktions-Workloads nicht empfohlen.
- **Korrekturen anhand aktueller Quellen** umfassen Work IQ Dev Tools als empfohlenen Pro-Code-Pfad für unterstützte Szenarien mit deklarativen Agents für Microsoft 365 und die Möglichkeit in Copilot Studio, aus einem Agenten mit Standard-Harness einen Harness-gestützten Agenten zu erstellen.

### Hinweise und bekannte Einschränkungen

- Deklarative Foundry-Workflows (Vorschau) wurden am **1. Dezember 2026** eingestellt; die Übersicht verweist auf die codebasierte Orchestrierung mit Microsoft Agent Framework und Migrationshinweise.
- Quellen wurden am **2. Dezember 2026** überprüft. Codebeispiele, Notebooks, Abhängigkeiten und CI sind unverändert. Übersetzungen und übersetzte Bilder werden Co-op Translator nach dem Merge überlassen.

## [Veröffentlicht] — 2026-07-14

Diese Version stellt den Kurs auf zwei neu als veraltet gekennzeichnete Modelle um, migriert die verbleibenden Notebooks der Lektionen auf die stabile Microsoft Agent Framework API und validiert die Python-Notebooks anhand einer Live-Bereitstellung von Microsoft Foundry.

### Geändert

- **Veraltete Modelle ersetzt (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Sowohl `gpt-4.1` als auch `gpt-4.1-mini` sind jetzt veraltet (veröffentlichtes Einstellungsdatum: **14. Oktober 2026**). Alle Verweise im Kurs (Dokumentation, `.env.example`, Python-/ .NET-Notebooks und Beispiele) wurden durch das nicht veraltete `gpt-5-mini` ersetzt. Das Beispiel zum Modell-Routing in Lektion 16 behält den Kontrast zwischen einem kleinen und einem großen Modell bei und verwendet dafür `gpt-5-nano` (klein) und `gpt-5-mini` (groß). Eingebundene Dateien von Drittanbietern ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), historische Texte zu GitHub Models und die Funktionshinweise des Skills `azure-openai-to-responses` wurden bewusst nicht geändert.
- **Handoff-Notebook von Lektion 14 auf die stabile API migriert.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) verwendet jetzt `agent_framework.orchestrations.HandoffBuilder` mit `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, Streaming auf Basis von `event.type` und `FoundryChatClient` (anstelle der entfernten Symbole `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` aus der Zeit vor Version 1.0).
- **Human-in-the-Loop-Notebook von Lektion 14 auf die stabile API migriert.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) hält jetzt über `ctx.request_info(...)` + `@response_handler` an (anstelle der entfernten Symbole `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), erstellt mit `WorkflowBuilder(start_executor=..., output_executors=[...])`, verarbeitet strukturierte Ausgaben über `default_options={"response_format": ...}` und verwendet eine skriptgesteuerte Antwort, damit das Notebook unbeaufsichtigt ausgeführt werden kann (ohne blockierendes `input()`).
- **Umgebungskonfiguration** ([.env.example](../../.env.example)): Die Modellbereitstellungsnamen wurden auf `gpt-5-mini` umgestellt; `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (Modell-Routing in Lektion 16) und das zuvor fehlende `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (Browser-Use in Lektion 15) wurden hinzugefügt.
- **Abhängigkeiten** ([requirements.txt](../../requirements.txt)): `agent-framework`, `agent-framework-foundry` und `agent-framework-openai` wurden auf `~=1.10.0` festgelegt, um eine konsistente und validierte Zusammenstellung sicherzustellen (Version 1.11.0 enthält experimentelle, inkompatible Änderungen an den in diesen Lektionen verwendeten Schnittstellen).

### Hinweise und bekannte Einschränkungen

- **Anhand von Microsoft Foundry live validiert.** Die Python-Notebooks wurden im Headless-Modus mit `nbconvert` anhand eines Microsoft-Foundry-Projekts ausgeführt, wobei `gpt-5-mini` (und `gpt-5-nano` für das Modell-Routing in Lektion 16) verwendet wurde. Stellen Sie gleichwertige, nicht veraltete Modelle in Ihrem eigenen Projekt bereit; die Notebooks lesen den Bereitstellungsnamen aus `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Einige Lektionen benötigen weiterhin zusätzliche Ressourcen.** Lektion 05 benötigt Azure AI Search; der Bing-Grounding-Workflow in Lektion 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) benötigt eine Bing-Verbindung und gehostete Tools von Microsoft Foundry Agent Service; Lektion 13 (Cognee) und Lektion 17 (Foundry Local) benötigen eigene Laufzeitumgebungen.

## [Veröffentlicht] — 2026-07-13

Diese Version ergänzt zwei neue Lektionen, die den Bereitstellungspfad vervollständigen – Agenten auf Microsoft Foundry skalieren und auf einen einzelnen Arbeitsplatzrechner verkleinern – sowie eine Smoke-Test-Pipeline, eine überarbeitete Kursnavigation, neue Skills für Lernende und ein aktualisiertes Branding.

### Hinzugefügt

- **Lektion 16 — Skalierbare Agenten mit Microsoft Foundry bereitstellen.** Neue Lektion [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) und ausführbares Notebook [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) zum Erstellen eines produktionsreifen Kundensupport-Agenten (Tools, RAG, Memory, Modell-Routing, Antwort-Caching, menschliche Freigabe, ein Evaluierungs-Gate und OpenTelemetry-Tracing), mit Mermaid-Diagrammen zu Entwicklung, Bereitstellung und Laufzeit, einer Wissensüberprüfung, einer Aufgabe und einer Herausforderung.
- **Lektion 17 — Lokale KI-Agenten mit Foundry Local und Qwen erstellen.** Neue Lektion [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) und Notebook [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) zum Erstellen eines vollständig auf dem Gerät ausgeführten Engineering-Assistenten (Qwen Function Calling über Foundry Local, isolierte Datei-Tools, lokales RAG mit Chroma, optionales lokales MCP), mit Diagrammen für den rein lokalen Betrieb, lokales RAG und Tool-Aufrufe, einer Wissensüberprüfung, einer Aufgabe und einer Herausforderung.
- **Smoke-Test-Pipeline.** Neuer Workflow [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) sowie Kataloge für die einzelnen Lektionen unter [tests/](./tests/README.md) für die bereitstellbaren Agenten in den Lektionen 01, 04, 05 und 16, mit einer README-Indexdatei, die jeden Katalog der jeweiligen Lektion und dem Namen des gehosteten Agenten zuordnet. Lektion 16 erhält einen Abschnitt „Einen bereitgestellten Agenten mit Smoke-Tests validieren“; die Lektionen 01/04/05 erhalten einen optionalen Verweis auf Smoke-Tests.
- **Skills für Lernende.** Neue Agent Skills unter `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (mit den Inhalten zu Lektion 16 und 17) und [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (zur Validierung der Notebook-Beispiele anhand einer Live-Konfiguration mit Microsoft Foundry / Azure OpenAI).
- **Runner zur Notebook-Validierung.** Neues [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1), das jedes Python-Notebook im Headless-Modus mit `nbconvert` ausführt und eine BESTANDEN/NICHT BESTANDEN-Matrix ausgibt (sowie `results.json`). Es erkennt automatisch das Stammverzeichnis des Repositorys und Python, schließt standardmäßig Notebooks aus, die nicht zum Kurs gehören (`.venv`, `site-packages`, `translations`, Skill-Vorlagenressourcen) sowie `.NET`-Notebooks, und unterstützt `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet` und `-Python`.
- **Kursnavigation.** Links zu vorherigen und nächsten Lektionen für die Lektionen 11–15 hinzugefügt (zuvor fehlend), sodass der gesamte Kurs in beiden Richtungen von 00 bis 18 durchgängig verknüpft ist.
- **Neue Vorschaubilder.** Vorschaubilder für die Lektionen 16 und 17 sowie ein aktualisiertes Social-Media-Bild des Repositorys [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (bewirbt jetzt die beiden neuen Lektionen und die URL `aka.ms/ai-agents-beginners`).
- **Abhängigkeiten** ([requirements.txt](../../requirements.txt)): `foundry-local-sdk` und `chromadb` für Lektion 17 hinzugefügt.

### Geändert

- **Lektionstabelle der Haupt-[README.md](./README.md)**: Lektionen 16 und 17 verlinken jetzt auf ihre Inhalte (zuvor „Demnächst verfügbar“); das Repository-Bild wurde auf `repo-thumbnailv3.png` aktualisiert.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: Lektionen 16 und 17 zum Leitfaden mit Erläuterungen zu den einzelnen Lektionen und zu den Lernpfaden hinzugefügt sowie ein Abschnitt „Bereitgestellte Agenten mit Smoke-Tests validieren“.
- **[AGENTS.md](./AGENTS.md)**: Anzahl/Beschreibung der Lektionen aktualisiert (00–18), einen Abschnitt zur Validierung mit Smoke-Tests und Beispiele zur Benennung von Beispielen für Lektion 16/17 hinzugefügt.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: „Vorherige Lektion“ verweist jetzt auf Lektion 17 (war Lektion 15) und schließt damit die Kette.
- **Modellreferenzen auf nicht veraltete Modelle vereinheitlicht.** Alle `gpt-4o` / `gpt-4o-mini` Referenzen im gesamten Kurs (Dokumentation, `.env.example`, Python-/.NET-Notebooks und Beispiele) wurden ersetzt durch `gpt-4.1-mini` — `gpt-4o` (alle Versionen) wird 2026 eingestellt. Das Modell-Routing-Beispiel in Lektion 16 behält einen Klein-/Groß-Kontrast bei und verwendet `gpt-4.1-mini` (klein) und `gpt-4.1` (groß). Python-Notebooks wählen das Modell nun aus Umgebungsvariablen (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) statt einen Modellnamen fest zu kodieren.

### Hinweise und bekannte Einschränkungen

- **Autorisierung für Smoke-Tests.** Konfigurieren Sie die Azure-OIDC-Secrets (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) und weisen Sie der Workload-Identität die Rolle **Foundry Agent Consumer** für jeden Ziel-Agenten oder beim Testen mehrerer Agenten auf Projektebene zu. Die Workflow-Identität benötigt nicht die Entwicklerrolle **Foundry User** . Siehe [tests/README.md](./tests/README.md).
- **Lektion 17 läuft nur lokal.** Sie hat keinen Foundry-Responses-Endpunkt, daher ist die Smoke-Test-Aktion nicht anwendbar; überprüfen Sie sie, indem Sie das Notebook auf Ihrem Arbeitsplatzrechner ausführen.

## [Released] — 2026-07-06

Dieses Release migriert den Kurs zur **Azure OpenAI Responses API**, vereinheitlicht die Produktbezeichnung auf **Microsoft Foundry** und das **Microsoft Agent Framework (MAF)**, stellt GitHub Models ein, aktualisiert SDK-Versionen und ergänzt neue Inhalte zu lokalen Modellen und zum Hosting anderer Frameworks auf Foundry.

### Hinzugefügt

- **Migrations-Skill** – Der [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (aus [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) wurde installiert unter `.agents/skills/`, einschließlich seiner Referenzen und seines Scanner-Skripts.
- **Foundry Local (Modelle auf dem Gerät ausführen)** – Neuer Abschnitt „Alternative Provider: Foundry Local“ in [00-course-setup/README.md](./00-course-setup/README.md) zur Installation (`winget` / `brew`), `foundry model run`, zu `foundry-local-sdk`und zur Anbindung von `FoundryLocalManager` an das Microsoft Agent Framework über `OpenAIChatClient`.
- **Hosting von LangChain- / LangGraph-Agenten auf Microsoft Foundry** – Neuer Abschnitt in [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) sowie ein ausführbares Beispiel [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) mit `langchain-azure-ai[hosting]` und `ResponsesHostServer` (dem `/responses` Protokoll), basierend auf [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** – Neuer Abschnitt „Real-World Example: Microsoft Project Opal“ in [15-browser-use/README.md](./15-browser-use/README.md) der Opal als Unternehmensagenten zur Computernutzung einordnet und mit Kurskonzepten verknüpft (Human-in-the-Loop, Vertrauen/Sicherheit, Planung, Skills).
- **Zweites Python-Beispiel für Lektion 02** – Hinzugefügt: [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (siehe „Geändert“ – aus dem früheren Semantic-Kernel-Notebook migriert) und in der README der Lektion verlinkt.
- **Modelle und Anbieter** Abschnitt hinzugefügt zu [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Geändert

- **Chat Completions → Responses API (Python).** Beispiele, die das Modell direkt aufriefen, wurden von Chat Completions zur Responses API migriert (`client.responses.create(input=..., store=False)`, `resp.output_text`); dabei wird der `OpenAI` Client mit dem stabilen Azure-OpenAI-Endpunkt `/openai/v1/` verwendet (ohne `api_version`). Zu den betroffenen Beispielen gehören:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) – die vollständige Anleitung zu Funktionsaufrufen (Tool-Schema auf das Responses-Format abgeflacht, Tool-Ergebnisse zurückgegeben als `function_call_output`, `max_output_tokens`, usw.).
- **GitHub Models → Azure OpenAI.** GitHub Models ist veraltet (Einstellung im **Juli 2026**) und unterstützt die Responses API nicht. Alle GitHub-Models-Codepfade wurden in Python- und .NET-Beispielen auf Azure OpenAI / Microsoft Foundry umgestellt:
  - Python: Workflow-Notebooks aus Lektion 08 (`01`–`03`), Lektion 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + zugehörige `.md` Dokumentation und die dotNET-Workflow-Notebooks aus Lektion 08/`.md` (`01`–`03`) verwenden jetzt `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` mit `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Das frühere `02-semantic-kernel.ipynb` wurde für die Verwendung des Microsoft Agent Framework mit Azure OpenAI (Responses API) umgeschrieben und umbenannt in `02-python-agent-framework-azure-openai.ipynb`.
- **Vereinheitlichung auf `FoundryChatClient` + `as_agent`.** README- und Notebook-Code mit Referenzen auf `AzureAIProjectAgentProvider` wurde auf das kanonische Muster vereinheitlicht, das in Lektion 01 und den frameworkeigenen Beispielen verwendet wird: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` mit `provider.as_agent(...)`. Aktualisiert in den READMEs und Notebooks der Lektionen 02–14 (z. B. Speicher in Lektion 13, alle Notebooks aus Lektion 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Produktbezeichnungen.** Im gesamten englischsprachigen Inhalt umbenannt:
  - „Azure AI Foundry“ / „Azure AI Studio“ → **Microsoft Foundry**
  - „Azure AI Agent Service“ → **Microsoft Foundry Agent Service**
  - (Unverändert: „Azure OpenAI“, „Azure AI Search“, „Azure AI Inference“ und Namen von Umgebungsvariablen.)
- **Abhängigkeiten** ([requirements.txt](../../requirements.txt)):
  - Version festgeschrieben: `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Version festgeschrieben: `openai>=1.108.1` (Minimum für die Responses API).
  - Entfernt: `azure-ai-inference` (wurde nur von den migrierten GitHub-Models-Beispielen verwendet).
- **Umgebungskonfiguration** ([.env.example](../../.env.example)): GitHub-Models-Variablen entfernt (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); hinzugefügt: `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`, und optional `AZURE_OPENAI_API_KEY`; Bezeichnung auf Microsoft Foundry aktualisiert.
- **Dokumentation** – Aktualisiert: [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)und [STUDY_GUIDE.md](./STUDY_GUIDE.md) entsprechend den obigen Änderungen (Umgebungsvariablen für die Einrichtung, Überprüfungs-Snippet, Hinweise zu Anbietern, Bezeichnungen).

### Entfernt

- Einrichtungsschritte und Umgebungsvariablen für GitHub Models aus der Einrichtungsdokumentation (ersetzt durch Azure OpenAI / Microsoft Foundry).

### Sicherheit / Datenschutz (Bereinigung für die öffentliche Freigabe)

- Ausführungsoutput von Jupyter-Notebooks entfernt, der eine echte **Azure-Abonnement-ID**, Ressourcengruppen- / Ressourcennamen und Bing-Verbindungs-ID sowie **lokale Dateipfade und Benutzernamen von Entwicklern**, offenlegte, in:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Überprüft, dass im versionsverwalteten englischsprachigen Inhalt keine API-Schlüssel, Tokens, Abonnement-IDs oder persönlichen Pfade verblieben sind (die `GITHUB_TOKEN` Referenzen, die verbleiben, sind das GitHub-Actions-Token in Workflows und das GitHub-MCP-Server-PAT in der Einrichtung von Lektion 11 – beide sind legitim und stehen nicht mit GitHub Models in Zusammenhang).

### Hinweise und bekannte Einschränkungen

- **Nicht ausgeführt/kompiliert.** Diese Lehrbeispiele wurden hinsichtlich API-/Bezeichnungskorrektheit aktualisiert; sie wurden nicht mit aktiven Azure-Ressourcen ausgeführt, und die .NET-Beispiele wurden in dieser Umgebung nicht kompiliert. Überprüfen Sie sie mit Ihrer eigenen Microsoft-Foundry- / Azure-OpenAI-Bereitstellung.
- **Die Modellbereitstellung muss die Responses API unterstützen.** Verwenden Sie eine Bereitstellung wie `gpt-4.1-mini`, `gpt-4.1`oder ein `gpt-5.x` Modell. Ältere Modelle unterstützen die Kernfunktionen von Responses, aber nicht alle Features.
- **Agent-Framework-Version.** Die Beispiele zielen auf das aktuelle MAF ab (`>=1.10.0`). Der kanonische Aufruf zur Agentenerstellung lautet `client.as_agent(...)`; APIs wurden anhand der veröffentlichten Framework-Dokumentation und eines installierten Builds überprüft. Wenn Sie eine andere Version festschreiben, prüfen Sie die Verfügbarkeit der Methoden (`as_agent` gegenüber `create_agent`).
- **Workflow-Notebook 04 aus Lektion 08** behält absichtlich `AzureAIAgentClient` (aus `agent-framework-azure-ai`) bei, da es gehostete Tools des Microsoft Foundry Agent Service verwendet (Bing Grounding, Codeinterpreter); es basiert bereits auf Responses.
- **.NET-Standardbereitstellung.** Zwei dotNET-Workflow-Beispiele aus Lektion 08 hatten zuvor ein bestimmtes Modell fest kodiert; sie verwenden jetzt standardmäßig `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Wenn ein Beispiel auf multimodale/visuelle Eingaben angewiesen ist, setzen Sie `AZURE_OPENAI_DEPLOYMENT` auf ein geeignetes Modell.
- **Foundry Local** stellt einen OpenAI-kompatiblen **Chat-Completions** Endpunkt bereit und ist für die lokale Entwicklung vorgesehen; verwenden Sie Azure OpenAI / Microsoft Foundry für den vollen Funktionsumfang der Responses API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->