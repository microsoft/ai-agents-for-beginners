---
name: deploying-scalable-agents
license: MIT
---
# Skalierbare Agents mit Microsoft Foundry bereitstellen

> Ergänzende Skill für [Lektion 16 – Skalierbare Agents bereitstellen](../../../16-deploying-scalable-agents/README.md).
> Verwende sie, um Lernenden dabei zu helfen, einen Agent vom Prototyp in eine skalierbare,
> beobachtbare Produktionsbereitstellung zu überführen. Stütze jede Empfehlung auf die Inhalte der Lektion und
> das ausführbare Notebook; erfinde keine Foundry-APIs.

## Auslöser

Aktiviere diese Skill, wenn Lernende Folgendes möchten:
- Einen Agent als **gehosteten Agent** in Microsoft Foundry bereitstellen und versionieren/beobachtbar machen.
- Zwischen den Bereitstellungsmustern **clientgehostet, gehosteter Agent und Agent-Workflow** wählen.
- **Modellrouting**, **Antwort-Caching** oder **begrenzte Parallelität** hinzufügen, um Latenz und Kosten zu kontrollieren.
- Ein **Evaluierungstor** hinzufügen, damit keine schlechte Agent-Version ausgeliefert wird.
- Für Aktionen mit hohem Risiko einen Schritt zur **Genehmigung durch einen Menschen** hinzufügen.
- Einen Agent mit **OpenTelemetry**-Tracing für die Beobachtbarkeit in der Produktion instrumentieren.
- Einen bereitgestellten Agent einem **Smoke-Test** als schnelles Gate nach der Bereitstellung unterziehen.

## Zentrales Denkmodell

Ein Produktions-Agent besteht größtenteils aus dem operativen Gerüst *um* das Modell herum (~80 %),
nicht aus dem Modell selbst. Ordne jede Empfehlung einem dieser Aspekte zu:

| Aspekt | Prototyp → Produktion |
|---------|------------------------|
| Hosting | Notebook → versionierter gehosteter Dienst |
| Identität | dein `az login` → verwaltete Identität + RBAC mit eingeschränkten Berechtigungen |
| Zustand | im Speicher → ausgelagerter Thread-/Speicherspeicher |
| Fehler | Stacktrace → Wiederholungsversuche, Fallbacks, Warnmeldungen |
| Kosten | „ein paar Cent“ → erfasst, geroutet, zwischengespeichert, budgetiert |
| Qualität | nach Augenmaß → automatisiertes Evaluierungstor |
| Vertrauen | du genehmigst → Richtlinie + Beteiligung eines Menschen |

## Bereitstellungsmuster (wähle eins oder kombiniere)

1. **Clientgehostet** — die Reasoning-Schleife läuft in deinem Prozess. Maximale Kontrolle; du bist für Skalierung/Zustand verantwortlich.
2. **Gehosteter Agent (Foundry Agent Service)** — Foundry hostet die Schleife, speichert Threads, erzwingt RBAC/inhaltliche Sicherheit und zeigt den Agent im Portal an. Weniger Kontrolle, deutlich weniger Betriebsaufwand.
3. **Agent-Workflow** — mehrere Agents/Tools werden zu einem Graphen mit Verzweigungen, Genehmigungsknoten und dauerhaften Checkpoints zusammengesetzt.

## Lebenszyklus (die Schleife, in der ein Agent ausgeliefert wird)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Offline-Evaluierung ist ein Gate, kein nachträglicher Gedanke** — eine Version wird nicht ausgeliefert,
wenn sie den Schwellenwert nicht erreicht. Die Online-Beobachtbarkeit führt reale Fehler zurück
in den Offline-Testsatz.

## Hebel für Skalierung und Kosten (in Prioritätsreihenfolge)

1. **Das Modell passend dimensionieren** — verwende das kleinste Modell, das das Evaluierungstor passiert.
2. **Nach Komplexität routen** — kleines/schnelles Modell für einfache Anfragen, großes Modell für echtes Reasoning (eigener Klassifizierer oder Foundry Model Router).
3. **Zwischenspeichern** — nahezu identische Anfragen ohne Modellaufruf bedienen.
4. **Zustandsloses Design + begrenzte Parallelität** — Zustand auslagern; Wiederholungsversuche mit Backoff durchführen.

## Wichtige Muster zum Nachbilden

Verweise Lernende im Notebook auf diese Muster
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Anfrage-Handler**: Cache → nach Komplexität routen → Trace-Span → ausführen → zwischenspeichern.
- **Evaluierungstor**: einen Offline-Testsatz bewerten; `pass_rate >= threshold` zurückgeben und nur bereitstellen, wenn der Wert true ist.
- **Menschliche Genehmigung**: `@tool(approval_mode="always_require")` für Aktionen wie hohe Rückerstattungen.
- **Tracing**: jede Anfrage in `tracer.start_as_current_span(...)` einschließen und Attribute wie `routed.model`, `customer.id` festlegen.

## Einen bereitgestellten Agent einem Smoke-Test unterziehen

Überprüfe nach der Bereitstellung, ob der Endpunkt tatsächlich antwortet (eine erfolgreiche Bereitstellung kann trotzdem
stumm bleiben). Verwende die Aktion [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
über [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
mit dem Katalog in [`tests/`](../../../tests/README.md). Der Runner sendet jeden
Prompt per POST an `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
und prüft den Antworttext. Verwende **Foundry Agent Consumer** für den Agent oder
für das Projekt, wenn mehrere Agents vorhanden sind. Fordere ein Token für die Foundry-Zielgruppe an.

Schichte die Gates: **Smoke-Test** (erreichbar/antwortet, bei jeder Bereitstellung) → **Offline-
Evaluierung** (gut genug für die Auslieferung, vor der Freigabe) → **Online-Evaluierung** (wie
verhält sich der Agent im Einsatz, kontinuierlich).

## Unternehmenssteuerungen

- **RBAC**: Weise jedem gehosteten Agent eine verwaltete Identität mit den geringsten erforderlichen Berechtigungen zu.
- **MCP in der Produktion**: Behandle jeden MCP-Server als nicht vertrauenswürdige Grenze — pinne die Version, beschränke die Identität, validiere Ausgaben, begrenze die Rate und lege niemals Geheimnisse offen.

## Leitplanken für den Assistenten

- Bevorzuge das kanonische Muster `FoundryChatClient(...)` + `provider.as_agent(...)`, das im gesamten Kurs verwendet wird.
- Versprich keine Live-Azure-Ergebnisse, die du nicht überprüft hast; empfehle den Smoke-Test-Workflow, um eine Bereitstellung zu bestätigen.
- Verknüpfe Empfehlungen zu Evaluierung und Kosten: Die Evaluierung legt die Qualitätsuntergrenze fest, Routing/Caching halten die Kosten nahe an dieser Untergrenze.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->