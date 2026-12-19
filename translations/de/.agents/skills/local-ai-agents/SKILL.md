---
name: local-ai-agents
license: MIT
---
# Lokale KI-Agenten mit Foundry Local und Qwen erstellen

> Begleitender Skill für [Lektion 17 – Lokale KI-Agenten erstellen](../../../17-creating-local-ai-agents/README.md).
> Nutze ihn, um Lernenden dabei zu helfen, einen Agenten zu erstellen, der Schlussfolgerungen zieht, Tools aufruft und
> Dokumentation vollständig auf dem eigenen Rechner durchsucht – ohne Inferenz in der Cloud. Begründe jede
> Empfehlung mit den Inhalten der Lektion und dem ausführbaren Notebook.

## Auslöser

Aktiviere diesen Skill, wenn Lernende Folgendes möchten:
- Einen Agenten ausführen **vollständig auf dem Gerät** aus Gründen des Datenschutzes, der Kosten oder der Offline-Nutzung.
- Ein Modell lokal bereitstellen mit **Foundry Local** und über den OpenAI-kompatiblen Endpunkt verbinden.
- Ein **Qwen-Modell mit Funktionsaufruf** verwenden, um zuverlässige lokale Tool-Aufrufe zu ermöglichen.
- Lokales RAG **hinzufügen** (Chroma) oder einen **lokalen MCP-Server**.
- Eine **hybride** lokale/Cloud-Routing-Strategie entwerfen.

## Zentrales mentales Modell

Ein SLM tauscht Breite gegen Datenschutz, geringere Kosten und Offline-Betrieb. Die erfolgversprechende
Strategie: **Das SLM orchestrieren lassen und die Schwerarbeit den Tools überlassen.** Das
Modell muss nicht *wissen* wie die Codebasis aussieht – es muss wissen, wann es aufrufen soll
`read_file` und `search_docs`. Das spielt die Stärken eines SLM aus (begrenzte Entscheidungen
wie die Tool-Auswahl) und umgeht seine Schwächen (breites Wissen, lange Schlussfolgerungsketten mit mehreren Schritten
und Schlussfolgerungen).

## Warum genau diese Komponenten

- **Foundry Local** stellt einen **OpenAI-kompatiblen HTTP-Endpunkt**, bereit, sodass Cloud-Agentencode übernommen werden kann, indem nur `base_url` (geändert und ein lokaler Platzhalter-API-Schlüssel verwendet wird). Außerdem wählt es automatisch den am besten geeigneten Build (CPU/GPU/NPU) für den Rechner aus.
- **Qwen** Modelle werden für Funktionsaufrufe trainiert und erzeugen zuverlässig wohlgeformte Tool-Aufrufe – dadurch wird ein lokales *Chat-* Modell zu einem lokalen *Agenten*.
- **Chroma** läuft im Prozess und speichert Vektoren auf der Festplatte, sodass die gesamte RAG-Pipeline (Einbetten → Speichern → Abrufen → Schlussfolgern) lokal bleibt.
- **MCP** ist ein Transportprotokoll und kein Cloud-Dienst: Ein MCP-Server kann lokal ausgeführt werden über `stdio`.

## Wichtiges zur Einrichtung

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

~8 GB RAM sind ein realistisches Minimum; eine GPU/oder NPU ist hilfreich, aber nicht erforderlich.

## Wichtige Muster zum Nachbilden

Verweise die Lernenden auf das Notebook
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Abgeschottete Tools**: Jedes Datei-Tool löst Pfade auf und weist alle Pfade außerhalb eines einzelnen Projektstammverzeichnisses zurück – selbst lokal läuft ein Tool mit den Berechtigungen des Benutzers.
- **Tool-Aufrufschleife**: Registriere Tools mit dem OpenAI-Tools-Schema, führe angeforderte Tools lokal aus, gib die Ergebnisse zurück und wiederhole den Vorgang, bis eine endgültige Antwort vorliegt.
- **Lokales RAG**: Dokumente in eine Chroma-Collection upserten; `search_docs` liefert die obersten k Abschnitte zurück.
- **Lokales MCP**: Stelle über `stdio`eine Verbindung zu einem lokalen Server her; beschränke den Zugriff auf ein Projektverzeichnis und überprüfe die Ausgaben.

## Hybrides Routing (lokal als eines der Modelle)

| Situation | Ausführungsort |
|-----------|---------------|
| Sensible Daten / offline | Lokales SLM |
| Einfache, klar begrenzte Aufgabe | Lokales SLM (günstig, schnell) |
| Anspruchsvolle Schlussfolgerungen über mehrere Schritte bei nicht sensiblen Daten | Cloud-Modell |
| Cloud-Ausfall | Lokales SLM (schrittweise Verschlechterung) |

Dies entspricht dem Modell-Routing-Konzept aus Lektion 16, wobei die Arbeitsstation eine
der Routen darstellt. Bevorzuge Designs, die auf lokal zurückfallen, sodass sich die Leistung des Agenten
verschlechtert, statt dass er vollständig ausfällt.

## Leitplanken für den Assistenten

- Beschränke jede Datei-/Tool-Operation auf ein abgeschottetes Projektverzeichnis.
- Sende keinen Code und keine Daten an die Cloud, wenn das erklärte Ziel der Lernenden Datenschutz oder/Offline-Nutzung ist – halte die gesamte Pipeline lokal.
- Wecke realistische Erwartungen an die Qualität von SLMs; stütze dich auf Tools und RAG statt auf das gespeicherte Wissen des Modells.
- Beachte, dass Lektion 17 keinen **keinen** Foundry Responses-Endpunkt hat. Daher ist die Cloud-Smoke-Test-Aktion nicht anwendbar – überprüfe die Funktion, indem du das Notebook lokal ausführst.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->