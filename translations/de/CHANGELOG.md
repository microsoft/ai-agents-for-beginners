# Änderungsprotokoll

Alle nennenswerten Änderungen am **AI Agents for Beginners** Kurs sind in dieser Datei dokumentiert.

## [Released] — 2026-12-07

### Hinzugefügt

- **Anleitung zur Anmeldung mit einem persönlichen Azure-Konto** in [Kurseinrichtung](./00-course-setup/README.md), einschließlich Mandantenauswahl, optionaler Mandantenfixierung, Zugriff auf Foundry-Projekte, Einrichtungsüberprüfung und Fehlerbehebung bei der Authentifizierung.
- **Ausführbare Beispiele für Foundry-Prompt-Agenten und Copilot-Harnesses** in Lektion 02, zusammen mit einem Leitfaden zum Vergleich von Prompt-, gehosteten und anderen Microsoft-Agenttypen.
- **Optionale Remote-A2A-Abhängigkeiten** in [Lektion 11](./11-agentic-protocols/README.md), getrennt von der Standardinstallation des Kurses, da das zugehörige Workflow-Notebook die Zusammenarbeit innerhalb eines Prozesses demonstriert.
- **Das parallele Reisebeispiel in Lektion 08 wurde korrigiert** sodass der Planer unabhängig funktioniert, jede gestreamte Antwort mit der ID ihres Executors gekennzeichnet wird und der Leitfaden dem Fan-out-Graphen des Notebooks entspricht und erklärt, wann eine sequenzielle Abhängigkeit verwendet werden sollte.

### Geändert

- **Überarbeitete Kursübersicht und Lernhinweise** in der Haupt-README-Datei und im [Study Guide](./STUDY_GUIDE.md), mit Erläuterungen zu den Pfaden für Foundry, direktes Azure OpenAI und lokale Anbieter sowie Links zu den Voraussetzungen der Lektionen.
- **Die Authentifizierung für Foundry-gestützte Notebooks des Python Agent Framework wurde standardisiert** auf Azure-CLI-Anmeldedaten mit optionaler Mandantenauswahl und hilfreichen Vorabprüfungen. Es sind keine aktiven Azure-Einstellungen oder Anmeldedaten enthalten.
- **Die standardmäßigen SDK-Abhängigkeiten wurden aktualisiert** und der optionale A2A-Adapter sowie das SDK wurden separat unter `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Der MCP-Server von Lektion 11 wurde auf das MCP SDK 2.x migriert `MCPServer` API**, sein direkter Client wurde aktualisiert für `streamable_http_client`, und die MCP-1.x-Abhängigkeiten der Chainlit-Demo wurden isoliert. Das Protokollbeispiel demonstriert Fortschrittsmeldungen und Elicitation ohne veraltete, vom Server initiierte Sampling- oder Logging-Benachrichtigungen.
- **Die Anleitung zur Autorisierung von Smoke-Tests wurde korrigiert** damit für die Workload-Identität Foundry Agent Consumer statt der Foundry-User-Rolle des Entwicklers verwendet wird.

### Validierung und Einschränkungen

- Die aktuellen Abhängigkeitssätze für das Stammverzeichnis und die isolierte Chainlit-Umgebung wurden erfolgreich aufgelöst mit `pip install --dry-run`; veröffentlichte Paketindizes bestätigten, dass die festgelegten Versionen von Agent Framework, Azure und MCP aktuell sind.
- Sechs Tests für den MCP-Ereignisspeicher bestanden. Bei einem Loopback-Integrationstest mit MCP SDK 2.3.0 wurden die Tools aufgelistet, Elicitation akzeptiert, alle drei Server-Tools ausgeführt und Fortschrittsrückrufe empfangen; außerdem bestand der parallele Reisegraph den Test mit Agent Framework Core 1.26.0 und lokalen Test-Agenten.
- Frühere Live-Validierungen umfassten zehn zentrale Python-Notebooks des Agent Framework sowie die Prompt-Agenten- und Harness-Beispiele aus Lektion 02; fünf gezielte Authentifizierungstests bestanden. Diese Validierung erfolgte vor der aktuellen Aktualisierung der Abhängigkeiten und belegt nicht, dass alle Notebooks mit den derzeit festgelegten Versionen funktionieren.
- Das optionale A2A-Paketpaar bestand die Abhängigkeitsprüfungen und die lokale Client-Erstellung. Die Interoperabilität mit Remote-A2A wurde nicht getestet.
- Die Anmeldung mit persönlichen Konten, die Ausführung gehosteter Foundry-Agenten, Azure-gestützte Notebook-Ausführungen, der Bing-Verbindungsworkflow aus Lektion 08 und die Bereitstellung gehosteter Agenten wurden nicht live getestet; der Workflow aus Lektion 08 wurde mit lokalen Test-Agenten ausgeführt.
- Es wurden keine aktiven Projekteinstellungen oder Anmeldedaten hinzugefügt, und die Übersetzungsdateien wurden nicht geändert.

## [Released] — 2026-12-02

### Hinzugefügt

- **Übersicht über Microsoft-Agenttypen** in [Lektion 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): Vergleichstabellen für deklarative Agents von Microsoft 365 Copilot/und Agents mit benutzerdefinierter Engine sowie Microsoft Foundry Prompt-, sprachbasierte Prompt- und gehostete Agents; Microsoft Copilot Harness (Vorschau) Laufzeithinweise; ein Auswahlleitfaden und drei Fragen zur Wissensüberprüfung.
- **Querverweise** zwischen [Lektion 01](./01-intro-to-ai-agents/README.md), [Lektion 14](./14-microsoft-agent-framework/README.md)sowie [Lektion 16](./16-deploying-scalable-agents/README.md), außerdem Links zu Context Engineering und Memory in den Lektionen 12 und 13.

### Geändert

- **Die Servicehinweise in Lektion 02** verwenden nun Microsoft Foundry Agent Service (früher Azure AI Agent Service), verzichten auf die pauschale Aussage, dass sich alles in der öffentlichen Vorschau befindet, unterscheiden den V2-Stack des Kurses von den SDK-Beispielen für Legacy-Thread/Run und verlinken die aktuelle Dokumentation.
- **Die Hosting-Hinweise in Lektion 16** unterscheiden nun zwischen eigener Orchestrierung in einem gehosteten Agenten und der von Foundry verwalteten Orchestrierung in einem Prompt-Agenten. Die Vorschau des Microsoft Copilot Harness wird für Produktions-Workloads nicht empfohlen.
- **Korrekturen anhand aktueller Quellen** empfehlen Work IQ Dev Tools als professionellen, codebasierten Ansatz für unterstützte Szenarien mit deklarativen Microsoft-365-Agents und weisen darauf hin, dass Copilot Studio die Erstellung eines harnessgestützten Agenten aus einem Agenten mit Standard-Harness ermöglicht.

### Hinweise und bekannte Einschränkungen

- Die deklarativen Foundry-Workflows in der Vorschau (Vorschau) wurden am **1. Dezember 2026**; eingestellt; die Übersicht verweist auf die codebasierte Orchestrierung mit Microsoft Agent Framework und die Migrationshinweise.
- Quellen geprüft am **2. Dezember 2026**. Codebeispiele, Notebooks, Abhängigkeiten und CI sind unverändert. Übersetzungen und übersetzte Bilder werden nach dem Merge Co-op Translator überlassen.

## [Released] — 2026-07-14

Mit dieser Veröffentlichung wird der Kurs von zwei neu als veraltet eingestuften Modellen weggeführt, die verbleibenden Notebooks der Lektionen werden auf die stabile Microsoft-Agent-Framework-API migriert und die Python-Notebooks werden anhand einer Live-Bereitstellung von Microsoft Foundry validiert.

### Geändert

- **Veraltete Modelle ersetzt (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Sowohl `gpt-4.1` als auch `gpt-4.1-mini` sind nun veraltet (Veröffentlichter Einstellungstermin **14. Oktober 2026**). Alle Verweise im Kurs wurden ersetzt (Dokumente, `.env.example`, Python-/.NET-Notebooks und -Beispiele) durch das nicht veraltete `gpt-5-mini`. Das Modell-Routing-Beispiel in Lektion 16 behält einen kleinen/großen Kontrast bei und verwendet `gpt-5-nano` (klein) und `gpt-5-mini` (groß). Eingebundene Dateien von Drittanbietern ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), historische Texte zu GitHub Models sowie `azure-openai-to-responses` die Hinweise zu den Funktionen des Skills wurden absichtlich unverändert gelassen.
- **Das Handoff-Notebook in Lektion 14 wurde auf die stabile API migriert.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) verwendet jetzt `agent_framework.orchestrations.HandoffBuilder` mit `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`basiertes Streaming und `FoundryChatClient` (anstelle der entfernten Symbole aus der Zeit vor Version 1.0 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` Symbole).
- **Das Human-in-the-Loop-Notebook in Lektion 14 wurde auf die stabile API migriert.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) hält nun über `ctx.request_info(...)` + `@response_handler` (an, anstelle des entfernten `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`)und wird mit `WorkflowBuilder(start_executor=..., output_executors=[...])`erstellt, leitet strukturierte Ausgaben über `default_options={"response_format": ...}`und verwendet eine skriptgesteuerte Antwort, sodass das Notebook unbeaufsichtigt ausgeführt werden kann (ohne blockierende `input()`).
- **Umgebungskonfiguration** ([.env.example](../../.env.example)): Die Namen der Modellbereitstellungen wurden geändert in `gpt-5-mini`; hinzugefügt `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (Routing in Lektion 16) und die zuvor fehlenden `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (Browserverwendung in Lektion 15).
- **Abhängigkeiten** ([requirements.txt](../../requirements.txt)): festgelegt `agent-framework`, `agent-framework-foundry`, und `agent-framework-openai` auf `~=1.10.0` für eine konsistente, validierte Zusammenstellung (1.11.0 enthält experimentelle, inkompatible Änderungen an den von diesen Lektionen verwendeten Schnittstellen).

### Hinweise und bekannte Einschränkungen

- **Mit Microsoft Foundry live validiert.** Die Python-Notebooks wurden ohne Benutzeroberfläche ausgeführt mit `nbconvert` für ein Microsoft-Foundry-Projekt unter Verwendung von `gpt-5-mini` (und `gpt-5-nano` für das Routing in Lektion 16). Stellen Sie in Ihrem eigenen Projekt entsprechende, nicht veraltete Modelle bereit; die Notebooks lesen den Namen der Bereitstellung aus `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Einige Lektionen benötigen weiterhin zusätzliche Ressourcen.** Lektion 05 benötigt Azure AI Search; der Bing-Grounding-Workflow in Lektion 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) benötigt eine Bing-Verbindung und gehostete Tools von Microsoft Foundry Agent Service; Lektion 13 (Cognee) und Lektion 17 (Foundry Local) benötigen jeweils ihre eigene Laufzeitumgebung.

## [Released] — 2026-07-13

Diese Veröffentlichung ergänzt zwei neue Lektionen, die den Bereitstellungsbogen vervollständigen – mit der Skalierung von Agents bis hin zu Microsoft Foundry und der Ausführung auf einem einzelnen Arbeitsplatzrechner – sowie eine Smoke-Test-Pipeline, eine überarbeitete Kursnavigation, neue Lernenden-Skills und ein aktualisiertes Branding.

### Hinzugefügt

- **Lektion 16 – Bereitstellung skalierbarer Agents mit Microsoft Foundry.** Neue Lektion [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) und ausführbares Notebook [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) zum Erstellen eines Kundenservice-Agenten für den Produktionseinsatz (Tools, RAG, Memory, Modell-Routing, Antwort-Caching, menschliche Freigabe, ein Evaluierungsschritt und OpenTelemetry-Tracing), mit Mermaid-Diagrammen zu Entwicklung/Bereitstellung/und Laufzeit, einer Wissensüberprüfung, einer Aufgabe und einer Herausforderung.
- **Lektion 17 – Lokale KI-Agents mit Foundry Local und Qwen erstellen.** Neue Lektion [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) und Notebook [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) zum Erstellen eines vollständig lokal ausgeführten Engineering-Assistenten (mit Qwen-Funktionsaufrufen über Foundry Local, sandboxbasierten Dateitools, lokalem RAG mit Chroma und optionalem lokalem MCP), mit ausschließlich lokalen / Lokal-RAG- / und Tool-Aufruf-Diagrammen, einer Wissensüberprüfung, einer Aufgabe und einer Herausforderung.
- **Smoke-Test-Pipeline.** Neuer [KI-Smoke-Test](https://github.com/marketplace/actions/ai-smoke-test) Workflow [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) sowie Katalogen pro Lektion unter [tests/](./tests/README.md) für die bereitstellbaren Agents in den Lektionen 01, 04, 05 und 16, mit einer Index-README-Datei, die jeden Katalog der entsprechenden Lektion und dem Namen des gehosteten Agenten zuordnet. Lektion 16 erhält den Abschnitt „Einen bereitgestellten Agenten mit Smoke-Tests validieren“; in den Lektionen 01/04/und 05 kommt ein optionaler Verweis auf Smoke-Tests hinzu.
- **Lernenden-Skills.** Neue Agent-Skills unter `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (bündeln die Anleitungen aus den Lektionen 16 und 17)sowie [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (beschreibt, wie sich die Notebook-Beispiele anhand einer Live-Bereitstellung von Microsoft Foundry validieren lassen / und der Einrichtung von Azure OpenAI).
- **Runner zur Notebook-Validierung.** Neues Skript [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) führt jedes Python-Notebook ohne Benutzeroberfläche aus mit `nbconvert` und gibt eine Matrix mit BESTANDEN/FEHLGESCHLAGEN aus (sowie `results.json`). Das Skript erkennt das Stammverzeichnis des Repositorys und Python automatisch und schließt Notebooks aus, die nicht zum Kurs gehören (`.venv`, `site-packages`, `translations`, Vorlagen-Assets für Skills) und `.NET` Notebooks standardmäßig aus; außerdem unterstützt es `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`und `-Python`.
- **Kursnavigation.** Hinzugefügt wurden Links zur vorherigen und/nächsten Lektion für die Lektionen 11–15 (die zuvor fehlten) sodass nun der gesamte Kurs in beide Richtungen von 00 bis 18 verknüpft ist.
- **Neue Vorschaubilder.** Vorschaubilder für die Lektionen 16 und 17 sowie ein aktualisiertes Social-Media-Bild für das Repository [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (werben nun für die beiden neuen Lektionen und die `aka.ms/ai-agents-beginners` URL).
- **Abhängigkeiten** ([requirements.txt](../../requirements.txt)): hinzugefügt `foundry-local-sdk` und `chromadb` für Lektion 17.

### Geändert

- **Die Hauptdatei [README.md](./README.md)** enthält in der Lektionstabelle nun Links zu den Inhalten der Lektionen 16 und 17 (zuvor „Demnächst verfügbar“); das Repository-Bild wurde aktualisiert auf `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: enthält nun die Lektionen 16 und 17 im Leitfaden zu den einzelnen Lektionen und in den Lernpfaden sowie einen Abschnitt „Bereitgestellte Agents mit Smoke-Tests validieren“.
- **[AGENTS.md](./AGENTS.md)**: aktualisiert die Anzahl der Lektionen und die/Beschreibung (00–18), ergänzt einen Abschnitt zur Smoke-Test-Validierung und Beispiele für die Benennung von Beispielen aus Lektion 16/und 17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "„Vorherige Lektion“ verweist nun auf Lektion 17 (zuvor auf Lektion 15), wodurch die Verknüpfungskette geschlossen wird.
- **Modellverweise auf nicht veraltete Modelle vereinheitlicht.** Alle `gpt-4o` / `gpt-4o-mini` Verweise im gesamten Kurs (Dokumentation, `.env.example`Python-/.NET-Notebooks und Beispiele) durch `gpt-4.1-mini` — `gpt-4o` (alle Versionen) wird 2026 eingestellt. Das Modell-Routing-Beispiel in Lektion 16 behält einen kleinen/großen Kontrast mit `gpt-4.1-mini` (klein) und `gpt-4.1` (groß). Python-Notebooks wählen das Modell jetzt anhand von Umgebungsvariablen aus (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) anstatt einen Modellnamen fest zu codieren.

### Hinweise und bekannte Einschränkungen

- **Autorisierung per Smoke-Test prüfen.** Konfigurieren Sie die Azure-OIDC-Geheimnisse (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) und weisen Sie der Workload-Identität **Foundry Agent Consumer** für jeden Ziel-Agenten oder beim Testen mehrerer Agenten auf Projektebene zu. Die Workflow-Identität benötigt nicht die Rolle **Foundry User** des Entwicklers. Siehe [Tests/README.md](./tests/README.md).
- **Lektion 17 ist nur lokal ausführbar.** Sie verfügt über keinen Foundry-Responses-Endpunkt, daher ist die Smoke-Test-Aktion nicht anwendbar. Überprüfen Sie sie, indem Sie das Notebook auf Ihrer Workstation ausführen.

## [Released] — 2026-07-06

Diese Version stellt den Kurs auf die **Azure OpenAI Responses API**, um, vereinheitlicht die Produktbenennung auf **Microsoft Foundry** und das **Microsoft Agent Framework (MAF)**, stellt GitHub Models ein, aktualisiert SDK-Versionen und fügt neue Inhalte zu lokalen Modellen und zum Hosten anderer Frameworks auf Foundry hinzu.

### Hinzugefügt

- **Migrations-Skill** — Installiert wurde der [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (aus [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) unter `.agents/skills/`, einschließlich seiner Referenzen und des Scanner-Skripts.
- **Foundry Local (Modelle auf dem Gerät ausführen)** — Neuer Abschnitt „Alternativer Anbieter: Foundry Local“ in [00-course-setup/README.md](./00-course-setup/README.md) mit Informationen zur Installation (`winget` / `brew`), `foundry model run`, zu `foundry-local-sdk`und zur Anbindung `FoundryLocalManager` an das Microsoft Agent Framework über `OpenAIChatClient`.
- **Hosting von LangChain- / und LangGraph-Agenten auf Microsoft Foundry** — Neuer Abschnitt in [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) sowie ein ausführbares Beispiel [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) unter Verwendung von `langchain-azure-ai[hosting]` und `ResponsesHostServer` (dem `/responses` Protokoll), basierend auf [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Neuer Abschnitt „Praxisbeispiel: Microsoft Project Opal“ in [15-browser-use/README.md](./15-browser-use/README.md) der Opal als Unternehmens-Agent für die Computerbedienung einordnet und mit Kurskonzepten verknüpft (Human-in-the-Loop, Vertrauen/Sicherheit, Planung, Skills).
- **Zweites Python-Beispiel für Lektion 02** — Hinzugefügt [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (siehe „Geändert“ — migriert vom früheren Semantic-Kernel-Notebook) und in der README der Lektion verlinkt.
- **Abschnitt „Modelle und Anbieter“** hinzugefügt zu [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Geändert

- **Chat Completions → Responses API (Python).** Beispiele, die das Modell direkt aufriefen, wurden von Chat Completions auf die Responses API migriert (`client.responses.create(input=..., store=False)`, `resp.output_text`), wobei der `OpenAI` Client mit dem stabilen Azure OpenAI- `/openai/v1/` Endpunkt (verwendet wird `api_version`). Betroffene Beispiele sind unter anderem:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — der vollständige Leitfaden zu Function Calling (Tool-Schema ins Responses-Format übertragen, Tool-Ergebnisse zurückgegeben als `function_call_output`, `max_output_tokens`usw.).
- **GitHub Models → Azure OpenAI.** GitHub Models ist veraltet (und wird eingestellt **im Juli 2026**) und unterstützt die Responses API nicht. Alle Codepfade für GitHub Models wurden auf Azure OpenAI / Microsoft Foundry in Python- und .NET-Beispielen umgestellt:
  - Python: Workflow-Notebooks in Lektion 08 (`01`–`03`), Lektion 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + zugehörige `.md` Dokumentation sowie die dotNET-Workflow-Notebooks in Lektion 08/`.md` (`01`–`03`) verwenden jetzt `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` mit `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Das frühere `02-semantic-kernel.ipynb` wurde für die Verwendung des Microsoft Agent Framework mit Azure OpenAI (Responses API) neu geschrieben und umbenannt in `02-python-agent-framework-azure-openai.ipynb`.
- **Vereinheitlicht auf `FoundryChatClient` + `as_agent`.** README- und Notebook-Code, der auf `AzureAIProjectAgentProvider` verwies, wurde auf das kanonische Muster vereinheitlicht, das in Lektion 01 und den Beispielen des Frameworks selbst verwendet wird: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` mit `provider.as_agent(...)`. Aktualisiert in den READMEs und Notebooks der Lektionen 02–14 (z. B. Speicher in Lektion 13, alle Notebooks in Lektion 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Produktbenennung.** Im gesamten englischen Inhalt umbenannt:
  - „Azure AI Foundry“ / „Azure AI Studio“ → **Microsoft Foundry**
  - „Azure AI Agent Service“ → **Microsoft Foundry Agent Service**
  - (Unverändert: „Azure OpenAI“, „Azure AI Search“, „Azure AI Inference“ und Umgebungsvariablennamen.)
- **Abhängigkeiten** ([requirements.txt](../../requirements.txt)):
  - Version fixiert für `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Version fixiert für `openai>=1.108.1` (Mindestversion für die Responses API).
  - Entfernt wurde `azure-ai-inference` (wurde nur von den migrierten GitHub-Models-Beispielen verwendet).
- **Umgebungskonfiguration** ([.env.example](../../.env.example)): GitHub-Models-Variablen entfernt (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`)hinzugefügt wurden `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`sowie optional `AZURE_OPENAI_API_KEY`; Benennung auf Microsoft Foundry aktualisiert.
- **Dokumentation** — Aktualisiert [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)und [STUDY_GUIDE.md](./STUDY_GUIDE.md) für die oben genannten (Einrichtungs-Umgebungsvariablen, Überprüfungssnippet, Anbieterhinweise und Benennung).

### Entfernt

- GitHub-Models-Onboarding-Schritte und Umgebungsvariablen aus der Einrichtungsdokumentation (durch Azure OpenAI ersetzt / Microsoft Foundry).

### Sicherheit / Datenschutz (Bereinigung öffentlicher Freigaben)

- Ausführungs-Ausgaben aus Jupyter-Notebooks entfernt, die eine echte **Azure-Abonnement-ID**, Ressourcengruppen- / Ressourcennamen und Bing-Verbindungs-ID sowie lokale Entwickler- **Dateipfade und Benutzernamen**, enthielten:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Überprüft: Im erfassten englischen Inhalt sind keine API-Schlüssel, Token, Abonnement-IDs oder persönlichen Pfade mehr enthalten (Die `GITHUB_TOKEN` noch vorhandenen Verweise sind das GitHub-Actions-Token in Workflows und das PAT des GitHub-MCP-Servers in der Einrichtung von Lektion 11 – beides ist legitim und hat nichts mit GitHub Models zu tun).

### Hinweise und bekannte Einschränkungen

- **Nicht ausgeführt/oder kompiliert.** Dies sind Lernbeispiele, die hinsichtlich API/und Benennung aktualisiert wurden. Sie wurden nicht mit aktiven Azure-Ressourcen ausgeführt, und die .NET-Beispiele wurden in dieser Umgebung nicht kompiliert. Überprüfen Sie sie anhand Ihrer eigenen Microsoft-Foundry- / oder Azure-OpenAI-Bereitstellung.
- **Die Modellbereitstellung muss die Responses API unterstützen.** Verwenden Sie eine Bereitstellung wie `gpt-4.1-mini`, `gpt-4.1`, oder ein `gpt-5.x` Modell. Ältere Modelle unterstützen die grundlegenden Responses-Funktionen, aber nicht alle Features.
- **Version des Agent Framework.** Die Beispiele verwenden die neueste MAF-Version (`>=1.10.0`). Der kanonische Aufruf zum Erstellen eines Agenten lautet `client.as_agent(...)`; die APIs wurden anhand der veröffentlichten Dokumentation des Frameworks und eines installierten Builds überprüft. Wenn Sie eine andere Version festlegen, prüfen Sie, ob die Methoden verfügbar sind (`as_agent` im Vergleich zu `create_agent`).
- **Workflow-Notebook 04 aus Lektion 08** behält absichtlich `AzureAIAgentClient` (bei `agent-framework-azure-ai`) da es gehostete Tools des Microsoft Foundry Agent Service verwendet (Bing Grounding, Code Interpreter); es basiert bereits auf Responses.
- **.NET-Standardbereitstellung.** Zwei dotNET-Workflow-Beispiele aus Lektion 08 hatten zuvor ein bestimmtes Modell fest codiert; jetzt verwenden sie standardmäßig `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Wenn ein Beispiel multimodale/Bildeingabe erfordert, legen Sie `AZURE_OPENAI_DEPLOYMENT` auf ein geeignetes Modell fest.
- **Foundry Local** stellt einen OpenAI-kompatiblen **Chat-Completions-** Endpunkt für die lokale Entwicklung bereit. Verwenden Sie Azure OpenAI / Microsoft Foundry für den vollständigen Funktionsumfang der Responses API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->