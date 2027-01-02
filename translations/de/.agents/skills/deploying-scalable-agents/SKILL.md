---
name: deploying-scalable-agents
license: MIT
---
# Bereitstellen skalierbarer Agents mit Microsoft Foundry

> Begleit-Skill für [Lektion 16 – Bereitstellen skalierbarer Agents](../../../16-deploying-scalable-agents/README.md).
> Verwenden Sie ihn, um Lernenden dabei zu helfen, einen Agenten vom Prototyp zu einer skalierbaren, beobachtbaren
> Produktionsbereitstellung zu überführen. Verankern Sie jede Empfehlung im Inhalt der Lektion und
> im ausführbaren Notebook; erfinden Sie keine Foundry-APIs.

## Auslöser

Aktivieren Sie diesen Skill, wenn Lernende Folgendes möchten:
- Einen Agenten in Microsoft Foundry als **gehosteten Agenten** bereitstellen und versionieren/sowie beobachtbar machen.
- Zwischen **clientgehosteten, gehosteten Agenten und Agent-Workflow** Bereitstellungsmustern wählen.
- Modellrouting **hinzufügen,**, **Antwort-Caching**, oder **begrenzte Nebenläufigkeit** zur Steuerung von Latenz und Kosten hinzufügen.
- Ein **Evaluierungs-Gate** hinzufügen, damit keine fehlerhafte Agentenversion ausgeliefert wird.
- Einen **Genehmigungsschritt durch einen Menschen** für risikoreiche Aktionen hinzufügen.
- Einen Agenten mit **OpenTelemetry** Tracing für die Beobachtbarkeit in der Produktion instrumentieren.
- **Einen** bereitgestellten Agenten als schnelles Gate nach der Bereitstellung einem Smoke-Test unterziehen.

## Zentrales mentales Modell

Ein Produktions-Agent besteht größtenteils aus dem operativen Grundgerüst *rund um* das Modell (~80%),
und nicht aus dem Modell selbst. Ordnen Sie jede Empfehlung einem dieser Bereiche zu:

| Bereich | Vom Prototyp zur Produktion |
|---------|------------------------|
| Hosting | Notebook → versionierter gehosteter Dienst |
| Identität | Ihre `az login` → verwaltete Identität + eingeschränkte RBAC-Berechtigungen |
| Zustand | im Arbeitsspeicher → externer Thread-/Speicher |
| Fehlerbehandlung | Stacktrace → Wiederholungsversuche, Fallbacks, Warnmeldungen |
| Kosten | „ein paar Cent“ → erfasst, geroutet, zwischengespeichert, budgetiert |
| Qualität | visuelle Prüfung → automatisiertes Evaluierungs-Gate |
| Vertrauen | Sie genehmigen → Richtlinie + Genehmigung durch einen Menschen |

## Bereitstellungsmuster (eines auswählen oder kombinieren)

1. **Clientgehostet** – die Reasoning-Schleife läuft in Ihrem Prozess. Maximale Kontrolle; Sie verwalten die Skalierung und den/Zustand.
2. **Gehosteter Agent (Foundry Agent Service)** – Foundry hostet die Schleife, speichert Threads, setzt RBAC- und/Inhaltssicherheitsrichtlinien durch und zeigt den Agenten im Portal an. Weniger Kontrolle, deutlich weniger Betriebsaufwand.
3. **Agent-Workflow** – mehrere Agenten und/Tools, die zu einem Graphen mit Verzweigungen, Genehmigungsknoten und dauerhaften Checkpoints zusammengesetzt sind.

## Lebenszyklus (die Schleife, mit der ein Agent ausgeliefert wird)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Die Offline-Evaluierung ist ein Gate und kein nachträglicher Einfall** – eine Version wird nicht ausgeliefert,
wenn sie den Schwellenwert nicht erreicht. Die Online-Beobachtbarkeit führt tatsächliche Fehler zurück
in den Offline-Testsatz.

## Hebel für Skalierung und Kosten (nach Priorität geordnet)

1. **Die Modellgröße passend wählen** – verwenden Sie das kleinste Modell, das das Evaluierungs-Gate besteht.
2. **Nach Komplexität routen** – ein kleines,/schnelles Modell für einfache Anfragen, ein großes Modell für echtes Reasoning (eigener Klassifikator oder Foundry Model Router).
3. **Zwischenspeichern** – nahezu identische Anfragen ohne Modellaufruf beantworten.
4. **Zustandsloses Design + begrenzte Nebenläufigkeit** – Zustand extern speichern; mit exponentiellem Backoff erneut versuchen.

## Wichtige Muster zum Nachbilden

Verweisen Sie Lernende im Notebook auf diese Muster
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Anfragehandler**: zwischenspeichern → nach Komplexität routen → Trace-Span → ausführen → zwischenspeichern.
- **Evaluierungs-Gate**: einen Offline-Testsatz bewerten; zurückgeben `pass_rate >= threshold` und nur bereitstellen, wenn der Wert true ist.
- **Genehmigung durch einen Menschen**: `@tool(approval_mode="always_require")` bei Aktionen wie hohen Rückerstattungen.
- **Tracing**: jede Anfrage in `tracer.start_as_current_span(...)` einschließen und Attribute wie `routed.model`, `customer.id`.

## Einen bereitgestellten Agenten einem Smoke-Test unterziehen

Überprüfen Sie nach der Bereitstellung, ob der Endpunkt tatsächlich antwortet (Eine erfolgreiche Bereitstellung kann trotzdem
stumm). Verwenden Sie die Aktion [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
über [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
mit dem Katalog in [`tests/`](../../../tests/README.md). Der Runner sendet für jede
Eingabeaufforderung an `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
und überprüft den Antworttext. Verwenden Sie **Foundry Agent Consumer** für den Agenten oder
für mehrere Agents für das Projekt. Fordern Sie ein Token für die Foundry-Audience an.

Die Gates aufeinander abstimmen: **Smoke-Test** (erreichbar/und antwortet; bei jeder Bereitstellung) → **Offline-
Evaluierung** (ausreichend gut für die Bereitstellung vor der Freigabe) → **Online-Evaluierung** (wie
verhält sich der Agent im laufenden Betrieb – kontinuierlich).

## Unternehmenskontrollen

- **RBAC**: Weisen Sie jedem gehosteten Agenten eine verwaltete Identität mit den geringstmöglichen Berechtigungen zu.
- **MCP in der Produktion**: Behandeln Sie jeden MCP-Server als nicht vertrauenswürdige Grenze – fixieren Sie die Version, beschränken Sie die Identität, validieren Sie Ausgaben, begrenzen Sie die Rate und legen Sie niemals Geheimnisse offen.

## Leitplanken für den Assistenten

- Bevorzugen Sie das kanonische `FoundryChatClient(...)` + `provider.as_agent(...)` Muster, das im gesamten Kurs verwendet wird.
- Versprechen Sie keine ungeprüften Live-Azure-Ergebnisse; empfehlen Sie den Smoke-Test-Workflow, um eine Bereitstellung zu bestätigen.
- Halten Sie Evaluierungs- und Kostenempfehlungen zusammen: Die Evaluierung legt die Qualitätsuntergrenze fest, Routing/und Caching halten die Kosten nahe an dieser Untergrenze.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->