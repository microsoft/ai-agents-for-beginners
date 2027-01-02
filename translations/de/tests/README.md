# Agenten-Smoke-Tests

## Regressionstests für den Notebook-Runner

Führe `python -m unittest discover -s tests -p test_validate_notebooks.py` mit
PowerShell (`pwsh`) im PATH aus. Diese Offline-Prüfungen verwenden einen Stub-Interpreter und
temporäre Notebooks; sie führen keine Notebook-Zellen aus, verwenden keine Azure-Anmeldedaten
und benötigen keine Kursabhängigkeiten. Sie überprüfen, dass für die Ausführung eine ausdrückliche
Freigabe und Auswahl erforderlich sind, während `-List` Python niemals gestartet wird. Die Live-Ausführung von Notebooks
ist davon getrennt und setzt voraus, dass der Runner und die ausgewählten Notebooks zuerst überprüft werden; siehe
den [Validierungsleitfaden](../.agents/skills/testing-course-samples/SKILL.md).

## Smoke-Tests für gehostete Agents

Dieser Ordner enthält **Smoke-Test-Kataloge** für die Agents, die du im Kurs erstellst.
Ein Smoke-Test ist eine einfache, schnelle Prüfung, mit der festgestellt wird, ob ein **bereitgestellter gehosteter Microsoft Foundry
Agent** erreichbar ist, antwortet und seine grundlegenden Prompt-Erwartungen
erfüllt. Er ist eine erste Prüfstufe – kein Ersatz für die vollständige Evaluierungspipeline, die du in
Lektion 10 [lernst, und](../10-ai-agents-production/README.md) in
[Lektion 16](../16-deploying-scalable-agents/README.md).

Die Kataloge werden von der [AI-Smoke-Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action über den [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
Workflow verwendet.

## Ausführung

1. **Stelle den Agent der Lektion** als gehosteten Agent in Microsoft Foundry bereit (siehe
   Lektion 16 für den Bereitstellungs-Workflow). Notiere dir den **Agentnamen** und den Endpunkt deines
   **Foundry-Projekts**.
2. Füge diese Repository-Geheimnisse hinzu (Einstellungen → Geheimnisse und Variablen → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. Die föderierte
   Identität ruft nur den bereitgestellten Agent auf; weise ihr **Foundry Agent Consumer**
   auf Agent-Ebene oder auf Projektebene zu, wenn sie mehrere Agents testet. Sie
   benötigt nicht die **Foundry User** Rolle. Siehe [Foundry-RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Wähle im **Actions** -Tab die Option **Smoke-Tests für gehostete Agents ausführen** und wähle den
   `tests_file` für die Lektion aus. Gib dann den passenden `agent_name` und
   `project_endpoint`.

## Katalog → Lektion → Agentname

| Katalog | Lektion | Agent bereitstellen als |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Einführung in AI-Agents](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Tool-Nutzung](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – Agentic RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Skalierbare Agents bereitstellen](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Für welche Lektionen gibt es Smoke-Tests?

Smoke-Tests werden für Lektionen verwendet, in denen du einen Agent **bereitstellst,** dessen Textantworten sich
mit bekannten Inhalten abgleichen lassen. Lektionen, die konzeptionell sind, nur lokal ausgeführt werden
oder nicht deterministische kreative Ausgaben erzeugen, sind bewusst ausgeschlossen:

- **Lektion 17 (Lokale AI-Agents erstellen)** wird vollständig auf deiner Arbeitsstation mit
  Foundry Local ausgeführt und stellt keinen **Foundry-Responses-Endpunkt** bereit. Daher ist diese
  Action nicht anwendbar. Überprüfe sie, indem du das Notebook lokal ausführst.
- Lektionen zu Entwurfsmustern und Theorie (02, 03, 06, 07, 09, 12) enthalten keinen einzelnen
  bereitstellbaren Agent, für den ein Smoke-Test durchgeführt werden könnte.

## Katalogschema (Kurzübersicht)

Jeder Katalog ist ein JSON-Dokument mit einem Array auf oberster Ebene `tests` . Jeder Eintrag sendet eine POST-Anfrage mit
einem Prompt und überprüft die Antwort:

| Feld | Bedeutung |
|-------|---------|
| `id` | Eindeutige Schritt-ID, die im Protokoll ausgegeben wird. |
| `description` | Für Menschen lesbarer Zweck. |
| `prompt` | Die an den Agent gesendete Nachricht. |
| `assertions.status` | Erwarteter HTTP-Statuscode (Standardwert: 200). |
| `assertions.contains_any` | Bestanden, wenn die Antwort eine dieser Teilzeichenfolgen enthält. |
| `assertions.contains_all` | Bestanden, wenn die Antwort jede dieser Teilzeichenfolgen enthält. |
| `assertions.contains_none` | Bestanden, wenn die Antwort keine dieser Teilzeichenfolgen enthält. |
| `save_response_id_as` | Die Antwort-ID für einen späteren Schritt mit mehreren Nachrichten speichern. |
| `use_previous_response_id` | Diese Nachricht an eine gespeicherte Antwort-ID anknüpfen. |

Bei den Prüfungen wird die Groß- und Kleinschreibung bei Teilzeichenfolgen ignoriert. Siehe die
[Dokumentation der Action](https://github.com/marketplace/actions/ai-smoke-test) für
das vollständige Schema, einschließlich von Foundry verwalteter Konversationsressourcen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->