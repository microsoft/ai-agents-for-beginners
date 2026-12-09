# Agent-Rauchtests

Dieser Ordner enthält **Rauchtest-Kataloge** für die Agents, die Sie im Kurs erstellen.
Ein Rauchtest ist eine kostengünstige, schnelle Prüfung, ob ein **bereitgestellter, von Microsoft Foundry gehosteter
Agent** erreichbar ist, antwortet und seine grundlegendsten Prompt-
erwartungen erfüllt. Er ist eine erste Hürde — kein Ersatz für die vollständige Evaluierungs-
pipeline, die Sie in [Lektion 10](../10-ai-agents-production/README.md) und
[Lektion 16](../16-deploying-scalable-agents/README.md) kennenlernen.

Die Kataloge werden von der GitHub Action [AI-Rauchtest](https://github.com/marketplace/actions/ai-smoke-test)
über den Workflow [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
verwendet.

## Ausführen

1. **Stellen Sie den Agent der Lektion** in Microsoft Foundry als gehosteten Agent bereit (siehe
   Lektion 16 für den Bereitstellungs-Workflow). Notieren Sie sich den **Agent-Namen** und Ihren
   **Foundry-Projektendpunkt**.
2. Fügen Sie diese Repository-Geheimnisse hinzu (Settings → Secrets and variables → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. Die föderierte
   Identität ruft nur den bereitgestellten Agent auf; weisen Sie **Foundry Agent Consumer**
   auf Agent-Ebene zu oder auf Projektebene, wenn mehrere Agents getestet werden. Sie
   benötigt nicht die Rolle **Foundry User** des Entwicklers. Siehe [Foundry-RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Starten Sie auf der Registerkarte **Actions** den Workflow **Gehostete Agents rauchtesten** und wählen Sie den
   `tests_file` für die Lektion aus. Geben Sie anschließend das passende `agent_name` und
   `project_endpoint` an.

## Katalog → Lektion → Agent-Name

| Katalog | Lektion | Agent bereitstellen als |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Einführung in AI-Agents](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Tool-Nutzung](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – Agentic RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Skalierbare Agents bereitstellen](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Für welche Lektionen gibt es Rauchtests?

Rauchtests sind für Lektionen vorgesehen, in denen Sie einen **Agent bereitstellen**, dessen Textantworten
anhand bekannter Inhalte überprüft werden können. Lektionen, die konzeptionell sind, nur lokal ausgeführt werden
oder nichtdeterministische kreative Ausgaben erzeugen, sind bewusst ausgeschlossen:

- **Lektion 17 (Lokale AI-Agents erstellen)** wird vollständig auf Ihrer Workstation mit
  Foundry Local ausgeführt und stellt **keinen** Foundry Responses-Endpunkt bereit. Daher ist diese
  Action nicht anwendbar. Überprüfen Sie die Funktion, indem Sie das Notebook lokal ausführen.
- Lektionen zu Entwurfsmustern und Theorie (02, 03, 06, 07, 09, 12) enthalten keinen einzelnen
  bereitstellbaren Agent, der rauchgetestet werden könnte.

## Katalogschema (Kurzübersicht)

Jeder Katalog ist ein JSON-Dokument mit einem Array auf oberster Ebene `tests`. Jeder Eintrag sendet per POST
einen Prompt und überprüft die Antwort:

| Feld | Bedeutung |
|-------|---------|
| `id` | Eindeutige Schrittkennung, die im Protokoll ausgegeben wird. |
| `description` | Für Menschen lesbarer Zweck. |
| `prompt` | Die an den Agent gesendete Nachricht. |
| `assertions.status` | Erwarteter HTTP-Status (Standardwert 200). |
| `assertions.contains_any` | Bestanden, wenn die Antwort eine dieser Teilzeichenfolgen enthält. |
| `assertions.contains_all` | Bestanden, wenn die Antwort jede dieser Teilzeichenfolgen enthält. |
| `assertions.contains_none` | Bestanden, wenn die Antwort keine dieser Teilzeichenfolgen enthält. |
| `save_response_id_as` | Speichert die Antwort-ID für einen späteren Schritt mit mehreren Gesprächsrunden. |
| `use_previous_response_id` | Sendet diese Gesprächsrunde verkettet mit einer gespeicherten Antwort-ID. |

Bei den Überprüfungen handelt es sich um nicht zwischen Groß- und Kleinschreibung unterscheidende Teilzeichenfolgenvergleiche. Siehe die
[Dokumentation der Action](https://github.com/marketplace/actions/ai-smoke-test) für
das vollständige Schema, einschließlich von Foundry verwalteter Konversationsressourcen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->