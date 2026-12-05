---
name: local-ai-agents
license: MIT
---
# Lokale KI-Agenten mit Foundry Local und Qwen erstellen

> Begleitfähigkeiten für [Lektion 17 – Lokale KI-Agenten erstellen](../../../17-creating-local-ai-agents/README.md).
> Verwenden Sie sie, um einem Lernenden zu helfen, einen Agenten zu bauen, der eigenständig denkt, Werkzeuge aufruft und in der Dokumentation sucht
> — alles vollständig auf dem eigenen Rechner ohne Cloud-Inferenz. Stützen Sie jede
> Empfehlung auf die Lektion und das ausführbare Notebook.

## Auslöser

Aktivieren Sie diese Fähigkeit, wenn ein Lernender:
- Einen Agenten **vollständig lokal** aus Datenschutz-, Kosten- oder Offline-Gründen ausführen möchte.
- Ein Modell lokal mit **Foundry Local** bereitstellen und über den OpenAI-kompatiblen Endpunkt verbinden will.
- Ein **Qwen Function-Calling**-Modell verwenden will, um zuverlässige lokale Werkzeugaufrufe zu steuern.
- **Lokales RAG** (Chroma) oder einen **lokalen MCP-Server** hinzufügen möchte.
- Eine **hybride** lokale/Cloud-Routing-Strategie entwerfen möchte.

## Kerngedanke

Ein SLM tauscht Breite gegen Datenschutz, Kosten und Offline-Fähigkeit ein. Die gewinnende
Strategie: **Lasst das SLM orchestrieren und die Werkzeuge die schwere Arbeit erledigen.** Die
Das Modell muss die Codebasis nicht *kennen* — es muss wissen, wann es
`read_file` und `search_docs` aufrufen soll. Das spielt einer SLM-Stärke in die Hände (begrenzte Entscheidungen
wie die Werkzeugauswahl) und entfernt sich von ihrer Schwäche (breites Wissen, langes Multi-Hop-
Denken).

## Warum gerade diese Bestandteile

- **Foundry Local** stellt einen **OpenAI-kompatiblen HTTP-Endpunkt** bereit, sodass Cloud-Agenten-Code übertragen wird, indem nur `base_url` geändert wird (und ein lokaler Platzhalter-API-Schlüssel verwendet wird). Es wählt auch automatisch die beste Build-Version (CPU/GPU/NPU) für die Maschine aus.
- **Qwen**-Modelle sind für Funktionsaufrufe trainiert und erzeugen konsistent gut formatierte Tool-Aufrufe — das ist es, was ein lokales *Chat*-Modell in einen lokalen *Agenten* verwandelt.
- **Chroma** läuft im Prozess und speichert Vektoren auf der Festplatte, sodass die gesamte RAG-Pipeline (einbetten → speichern → abrufen → argumentieren) lokal bleibt.
- **MCP** ist ein Transport, kein Cloud-Dienst: Ein MCP-Server kann lokal über `stdio` laufen.

## Wichtige Einrichtungsschritte

```bash
foundry model run qwen2.5-7b
foundry service status
```

```python
from foundry_local_sdk import Configuration, FoundryLocalManager  # foundry-local-sdk 2.x
from openai import OpenAI

FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen2.5-7b")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=manager.urls[0].rstrip("/") + "/v1", api_key="not-required")  # local placeholder
```

~8 GB RAM sind ein realistisches Minimum; eine GPU/NPU ist hilfreich, aber nicht erforderlich.

## Wichtige Muster zur Reproduktion

Verweise den Lernenden auf das Notebook
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Sandboxed-Tools**: Jedes Dateitool löst Pfade auf und lehnt alles außerhalb eines einzigen Projektstamms ab – selbst lokal läuft ein Tool mit den Benutzerberechtigungen.
- **Tool-calling loop**: Registriere Tools mit dem OpenAI-Tools-Schema, führe angeforderte Tools lokal aus, gib Ergebnisse zurück, wiederhole bis zur endgültigen Antwort.
- **Lokales RAG**: Füge Dokumente in eine Chroma-Sammlung ein oder aktualisiere sie; `search_docs` gibt die Top-k-Chunks zurück.
- **Lokales MCP**: Verbinde dich über `stdio` mit einem lokalen Server; begrenze es auf ein Projektverzeichnis und validiere dessen Ausgaben.

## Hybrides Routing (lokal als eines der Modelle)

| Situation | Wo es läuft |
|-----------|---------------|
| Sensible Daten / offline | Lokales SLM |
| Einfache, begrenzte Aufgabe | Lokales SLM (günstig, schnell) |
| Schwieriges Multi-Hop-Schlussfolgern bei nicht-sensiblen Daten | Cloud-Modell |
| Cloud-Ausfall | Lokales SLM (sanfter Abbau) |

Dies spiegelt die Modell-Routing-Idee aus Lektion 16 wider, wobei die Workstation eine
der Routen ist. Bevorzuge Designs, die lokal zurückfallen, damit der Agent in
Qualität abnimmt, anstatt komplett auszufallen.

## Schutzmaßnahmen für den Assistenten

- Halte jede Datei-/Tooloperation auf ein sandboxes Projektverzeichnis beschränkt.
- Sende keinen Code oder Daten in die Cloud, wenn das erklärte Ziel des Lernenden Privatsphäre/offline ist – halte die gesamte Pipeline lokal.
- Setze realistische Erwartungen an die Qualität des SLM; verlasse dich eher auf Tools und RAG als auf das auswendig gelernte Wissen des Modells.
- Beachte, dass Lektion 17 **keinen** Foundry-Responses-Endpunkt hat, daher gilt die Cloud-Smoketest-Aktion nicht – validiere durch Ausführung des Notebooks lokal.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->