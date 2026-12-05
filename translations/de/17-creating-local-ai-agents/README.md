# Erstellen von lokalen KI-Agenten mit Microsoft Foundry Local und Qwen

![Erstellen von lokalen KI-Agenten](../../../translated_images/de/lesson-17-thumbnail.f86434c595a408fc.webp)

Die vorherige Lektion skalierte Agenten *hoch* in die Cloud. Diese bringt sie *runter* auf eine einzelne Maschine. Am Ende hast du einen funktionierenden Engineering-Assistenten, der schlussfolgert, Werkzeuge aufruft, deine Dateien liest und deine Dokumentation durchsucht — **ohne einen einzigen Cloud-Inferenz-Aufruf.**

Warum sollte man das wollen? Drei Gründe, die in der realen Entwicklungsarbeit ständig auftauchen:

- **Privatsphäre.** Der Code und die Dokumente verlassen niemals die Maschine. Kein Prompt, kein Ausschnitt, keine Kundendaten überqueren die Netzwerkgrenze.
- **Kosten.** Lokale Inferenz hat keine Abrechnung pro Token. Du kannst den ganzen Tag iterieren zum Preis des Stroms.
- **Offline.** Im Flugzeug, in einer sicheren Einrichtung oder bei einem Ausfall funktioniert der Agent weiterhin.

Der Haken ist, dass du ein fortschrittliches Cloud-Modell gegen ein **Small Language Model (SLM)** eintauschst, das auf deiner CPU, GPU oder NPU läuft. Diese Lektion behandelt den Bau von Agenten, die innerhalb dieser Einschränkung *gut* sind, anstatt so zu tun, als gäbe es diese Einschränkung nicht.

## Einführung

Diese Lektion behandelt:

- **Small Language Models (SLMs)** — was sie sind, wo sie glänzen und wo nicht.
- **Microsoft Foundry Local** — eine Laufzeitumgebung, die Modelle auf dem Gerät herunterlädt und über eine **OpenAI-kompatible API** bereitstellt.
- **Qwen Funktionsaufruf-Modelle** — SLMs, die zuverlässig Werkzeugaufrufe erzeugen, was lokale *Agenten* (nicht nur lokalen Chat) ermöglicht.
- **Lokale Werkzeuge, lokales RAG und lokales MCP** — die dem Agenten Fähigkeiten ohne Cloud geben.
- **Hybride Muster** — wann man lokal bleibt und wann man die Cloud nutzt.

## Lernziele

Nach Abschluss dieser Lektion wirst du wissen, wie man:

- Die Kompromisse von SLMs erklärt und passende lokale Agenten-Anwendungsfälle auswählt.
- Ein Qwen-Modell lokal mit Foundry Local serviert und es über den OpenAI-kompatiblen Endpunkt verbindet.
- Einen Werkzeug-aufrufenden Agenten baut, der vollständig auf deinem Arbeitsrechner läuft.
- Lokales RAG über deine eigenen Dokumente mit einer lokalen Vektordatenbank (Chroma) hinzufügt.
- Den Agenten mit einem lokalen MCP-Server verbindet und über hybride lokal/Cloud-Designs nachdenkt.

## Voraussetzungen

Diese Lektion setzt voraus, dass du die vorherigen Lektionen abgeschlossen hast und vertraut bist mit:

- [Werkzeugverwendung](../04-tool-use/README.md) (Lektion 4) und [Agentic RAG](../05-agentic-rag/README.md) (Lektion 5).
- [Agentic Protokolle / MCP](../11-agentic-protocols/README.md) (Lektion 11).
- Dem [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lektion 14).

Du benötigst außerdem:

- Einen Entwicklerarbeitsplatz. **8 GB RAM sind ein realistisches Minimum**; 16 GB+ sind komfortabel. Eine GPU oder NPU hilft, ist aber nicht erforderlich.
- **Microsoft Foundry Local** installiert (siehe Setup-Abschnitt weiter unten).
- Python 3.12+ und die Pakete im Repository [`requirements.txt`](../../../requirements.txt), plus `foundry-local-sdk` (2.x), `openai` und `chromadb` für diese Lektion.

## Small Language Models: Das richtige Werkzeug für lokale Arbeit

Ein fortschrittliches Cloud-Modell hat hunderte Milliarden Parameter und ein Rechenzentrum dahinter. Ein SLM hat nur ein paar Milliarden Parameter und muss in den RAM deines Laptops passen. Dieser Unterschied setzt klare Erwartungen.

**SLMs sind gut in:**

- Strukturierten, begrenzten Aufgaben — Klassifikation, Extraktion, Zusammenfassung eines bekannten Dokuments.
- **Werkzeugaufrufen** — zu entscheiden, welche Funktion mit welchen Argumenten aufgerufen wird.
- Schneller, günstiger und privater Iteration auf deinen eigenen Daten.

**SLMs sind weniger stark in:**

- Offenem, mehrstufigem Schließen über große Kontexte.
- Umfassendem Weltwissen (sie haben weniger gesehen und vergessen schneller).

Die Gewinnerstrategie für lokale Agenten ist daher: **lass das SLM orchestrieren, und lass die Werkzeuge die schwere Arbeit machen.** Das Modell muss deine Codebasis nicht *kennen* — es muss wissen, wann es `read_file` und `search_docs` aufrufen soll. Das spielt direkt in die Stärken eines SLM.

```mermaid
flowchart LR
    U[Developer] --> A[Local SLM Agent]
    A -->|decides which tool| T1[read_file]
    A -->|decides which tool| T2[search_docs RAG]
    A -->|decides which tool| T3[analyze_code]
    T1 --> A
    T2 --> A
    T3 --> A
    A --> R[Answer, fully on-device]
```

## Microsoft Foundry Local

**Microsoft Foundry Local** ist eine leichte Laufzeitumgebung, die Modelle vollständig auf deiner Maschine herunterlädt, verwaltet und bereitstellt. Das wichtigste Feature für uns ist, dass es einen **OpenAI-kompatiblen HTTP-Endpunkt** bereitstellt — das bedeutet, dass das OpenAI SDK und der OpenAI-Client des Microsoft Agent Frameworks mit nur einer Änderung von `base_url` dagegen arbeiten. Alles, was du über den Aufbau von Agenten gelernt hast, überträgt sich direkt; nur der Endpunkt verschiebt sich von der Cloud zu `localhost`.

Foundry Local wählt auch automatisch den besten Build eines Modells für deine Hardware aus — eine CPU-Version, eine CUDA/GPU-Version oder eine NPU-Version — sodass du nicht pro Maschine manuell optimieren musst.

### Einrichtung

Installiere Foundry Local (siehe dazu die [Dokumentation](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) für dein Betriebssystem) und bestätige, dass es funktioniert:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Sobald der Dienst läuft, hast du einen lokalen, OpenAI-kompatiblen Endpunkt (normalerweise `http://localhost:PORT/v1`). Das Notebook verwendet den `foundry-local-sdk`, um das Modell herunterzuladen und zu laden und den Endpunkt selbst zu starten, dann liest es die URL aus dem SDK aus, sodass du den Port nicht hartkodieren musst.

## Qwen Funktionaufrufe: Warum sie wichtig sind

Ein Agent ist nur ein Agent, wenn er Werkzeuge aufrufen kann. Viele SLMs können chatten, produzieren aber unzuverlässige, fehlerhafte Werkzeugaufrufe. **Qwen**-Modelle sind für Funktionaufrufe trainiert und erzeugen konsequent wohlgeformte Werkzeugaufrufstrukturen — was genau einen lokalen Chatbot in einen lokalen *Agenten* verwandelt.

Der Ablauf ist die Standard-Werkzeugaufruf-Schleife, die du bereits kennst, nur eben lokal auf dem Gerät:

```mermaid
sequenceDiagram
    participant U as User
    participant A as Qwen Agent (local)
    participant T as Local Tool
    U->>A: "What does auth.py do?"
    A->>A: Decide: call read_file
    A->>T: read_file("auth.py")
    T-->>A: file contents
    A->>A: Reason over contents
    A-->>U: Explanation
```

## Lokales RAG

Die Dokumentationssuche ist der Ort, an dem lokale Agenten sich auszahlen. Statt zu hoffen, dass das SLM deine Framework-Dokumentation auswendig gelernt hat, bettest du diese Dokumente in eine **lokale Vektordatenbank** ein und lässt den Agenten die relevanten Abschnitte bei Bedarf abrufen.

Wir verwenden **Chroma**, einen eingebetteten Vektorspeicher, der im Prozess läuft und keine Serververwaltung benötigt. Die Pipeline ist komplett lokal: lokales Einbettungsmodell → lokale Vektoren → lokale Abfrage → lokales SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Das ist das gleiche Agentic-RAG-Muster aus Lektion 5 — der einzige Unterschied ist, dass alle Komponenten auf deiner Maschine laufen.

## Lokale MCP-Server

[MCP](../11-agentic-protocols/README.md) ist ein Transport, kein Cloud-Dienst. Ein MCP-Server kann als lokaler Prozess auf `stdio` laufen und Werkzeuge über das Standardprotokoll deinem Agenten bereitstellen. So kannst du das wachsende Ökosystem von MCP-Servern — Dateisystemzugriffe, Git-Operationen, Datenbankabfragen — komplett offline nutzen.

Die Sicherheitslage ist anders als in der Cloud, aber nicht nicht vorhanden: Ein lokaler MCP-Server läuft immer noch mit den Berechtigungen deines Benutzers, also begrenze, was er berühren kann (z.B. ein Projektordner, nicht dein ganzes Home-Verzeichnis) und behandle seine Ausgaben als Eingaben zur Validierung.

## Hybride Cloud- und lokale Muster

Local-first bedeutet nicht Local-only. Ausgereifte Systeme routen nach Sensitivität und Schwierigkeit:

| Situation | Wo es läuft |
| --- | --- |
| Sensibler Code / Daten oder offline | **Lokales SLM** |
| Einfache, begrenzte Aufgabe | **Lokales SLM** (günstig, schnell) |
| Schwieriges mehrstufiges Schließen bei nicht-sensiblen Daten | **Cloud-Modell** |
| Alles während eines Ausfalls | **Lokales SLM** (sanfter Degradierung) |

Das spiegelt die Idee der **Modell-Routing** (Modellvermittlung) aus Lektion 16 wider — nur dass eines der "Modelle" jetzt deine eigene Maschine ist. Ein robustes Design fällt lokal zurück, wenn die Cloud nicht verfügbar ist, sodass der Agent in der Qualität nachlässt statt komplett auszufallen.

```mermaid
flowchart LR
    Q[Request] --> S{Sensitive or offline?}
    S -->|yes| L[Local SLM]
    S -->|no| C{Needs deep reasoning?}
    C -->|no| L
    C -->|yes| Cloud[Cloud model]
    L --> Out[Response]
    Cloud --> Out
```

## Praktische Übung: Ein lokaler Engineering-Assistent

Öffne [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) und arbeite sie durch. Du wirst einen **lokalen Engineering-Assistenten** bauen, der komplett auf deinem Arbeitsrechner läuft und kann:

1. **Werkzeuge aufrufen** — via Qwen Funktionaufrufe durch Foundry Local.
2. **Lokale Dateioperationen durchführen** — Dateien in einem Projektverzeichnis auflisten und lesen.
3. **Code analysieren** — grundlegende Metriken einer Quelldatei berichten.
4. **Dokumentation durchsuchen** — lokales RAG über einen Docs-Ordner mit Chroma.
5. **MCP nutzen** — mit einem lokalen MCP-Server verbinden (mit elegantem Überspringen, falls keiner konfiguriert ist).

Zu keinem Zeitpunkt wird eine Cloud-Inferenz verwendet.

### Durchgang

Der Assistent verbindet sich mit Foundry Local über den OpenAI-kompatiblen Endpunkt, sodass der Agent-Code dem aus den Cloud-Lektionen fast identisch sieht — nur der Client ändert sich:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialise the SDK, then download (first run only) and load the model from the catalog.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen2.5-7b")
if not model.is_cached:
    model.download()
model.load()

# Start the built-in OpenAI-compatible web service and point the OpenAI SDK at it.
manager.start_web_service()
client = OpenAI(base_url=manager.urls[0].rstrip("/") + "/v1", api_key="not-required")  # api_key is a local placeholder
```

Die Werkzeuge sind gewöhnliche Python-Funktionen, die an ein Projektverzeichnis gebunden sind:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Beachte die Sandbox-Prüfung — selbst lokal ist ein Werkzeug, das beliebige Pfade liest, eine Gefahrenquelle. Das Notebook hält jedes Werkzeug auf ein einziges Projekt-Stammverzeichnis beschränkt.

## Wissenskontrolle

Teste dein Verständnis, bevor du zur Aufgabe übergehst.

**1. Nenne zwei konkrete Gründe, einen Agenten lokal statt in der Cloud auszuführen.**

<details>
<summary>Antwort</summary>

Je zwei der folgenden: **Privatsphäre** (Code und Daten verlassen niemals die Maschine), **Kosten** (keine Abrechnung pro Token) und **Offline-Fähigkeit** (funktioniert ohne Netzwerk – im Flugzeug, in sicherer Einrichtung oder bei Ausfall). Regulatorische/Vorschriften, die das Senden von Daten im Gerät verbieten, sind ein häufiger Treiber für den Datenschutzgrund.
</details>

**2. Wie ist die empfohlene Arbeitsteilung zwischen einem SLM und seinen Werkzeugen in einem lokalen Agenten, und warum?**

<details>
<summary>Antwort</summary>

Lass das SLM **orchestrieren** (entscheiden, welches Werkzeug mit welchen Argumenten aufgerufen wird) und lass die **Werkzeuge die schwere Arbeit machen** (Dateien lesen, Dokumentation abrufen, Ergebnisse berechnen). SLMs sind stark bei begrenzten Entscheidungen wie Werkzeugauswahl, aber schwächer bei umfassendem Wissen und langer mehrstufiger Schlussfolgerung, daher spielt das Nutzen der Werkzeuge zu ihren Stärken.
</details>

**3. Was macht es möglich, Cloud-Agenten-Code mit Foundry Local wiederzuverwenden?**

<details>
<summary>Antwort</summary>

Foundry Local stellt einen **OpenAI-kompatiblen HTTP-Endpunkt** bereit. Das OpenAI SDK und der OpenAI-Client des Agent Frameworks arbeiten dagegen, indem nur der `base_url` geändert wird (und ein Platzhalter-API-Schlüssel für lokal verwendet wird). Alles andere am Agenten-Code bleibt gleich.
</details>

**4. Warum verwenden wir speziell ein Qwen Funktionaufruf-Modell statt eines beliebigen SLM?**

<details>
<summary>Antwort</summary>

Weil ein Agent zuverlässige, wohlgeformte **Werkzeugaufrufe** erzeugen muss. Viele SLMs können chatten, liefern aber fehlerhafte oder inkonsistente Werkzeugaufrufstrukturen. Qwen-Modelle sind für Funktionaufrufe trainiert und produzieren konsistente Werkzeugaufrufe, was einen lokalen Chatbot in einen funktionierenden lokalen Agenten verwandelt.
</details>

**5. Welche Komponenten laufen in der lokalen RAG-Pipeline auf der Maschine?**

<details>
<summary>Antwort</summary>

Alle: das Einbettungsmodell, die Vektordatenbank (Chroma, auf der Festplatte), der Abrufschritt und das SLM. Dokumente werden lokal eingebettet, lokal gespeichert, lokal abgerufen und vom lokalen Modell verarbeitet — keine Komponente greift auf die Cloud zu.
</details>

**6. Ein lokaler MCP-Server läuft auf deiner Maschine. Macht ihn das automatisch sicher? Welche Vorsicht solltest du trotzdem walten lassen?**

<details>
<summary>Antwort</summary>

Nein. Ein lokaler MCP-Server läuft mit den Berechtigungen deines Benutzers, sodass er alles berühren kann, was du kannst. Begrenze ihn auf das, was er braucht (z.B. ein einzelnes Projektverzeichnis statt deines gesamten Home-Ordners) und behandle seine Ausgaben als Eingaben, die du vor der Nutzung validierst.
</details>

**7. Beschreibe eine sinnvolle hybride Routing-Regel, die ein lokales Modell umfasst.**

<details>
<summary>Antwort</summary>

Route sensible oder Offline-Anfragen an das lokale SLM; einfache begrenzte Aufgaben an das lokale SLM für Geschwindigkeit und Kosten; schwieriges mehrstufiges Schließen bei nicht-sensiblen Daten an ein Cloud-Modell; und falle auf das lokale SLM zurück, wenn die Cloud nicht verfügbar ist, sodass der Agent sanft verschlechtert, statt auszufallen. Das ist Modell-Routing (Lektion 16) mit der lokalen Maschine als einem der Modelle.
</details>

**8. Was ist eine realistische Mindestmenge an RAM für das Ausführen des lokalen Agenten in dieser Lektion, und was bringt mehr RAM dir?**

<details>
<summary>Antwort</summary>

Etwa **8 GB** sind ein realistisches Minimum; 16 GB+ sind komfortabel. Mehr RAM ermöglicht dir, größere, leistungsfähigere Modelle zu betreiben und mehr Kontext im Speicher zu halten. Eine GPU oder NPU beschleunigt die Inferenz, ist aber nicht notwendig — Foundry Local wählt eine CPU-Version, wenn kein Beschleuniger verfügbar ist.
</details>

## Aufgabe

Erweitere den lokalen Engineering-Assistenten zu einem **lokalen Dokumentationsprüfer** für ein kleines Projekt deiner Wahl (verwende gerne einen der Lektionen-Ordner dieses Repos).

Deine Abgabe sollte:

1. **Einen echten Docs-/Code-Ordner** in Chroma indexieren (mindestens fünf Dateien).
2. **Fügen Sie ein `find_todos` Tool hinzu**, das das Projekt nach `TODO`/`FIXME` Kommentaren durchsucht und diese mit Datei- und Zeilennummer zurückgibt — wobei die gleiche Sandbox-Prüfung wie bei `read_file` beibehalten wird.
3. **Stellen Sie dem Agenten drei Fragen**, die ihn zwingen, Tools zu kombinieren: eine reine RAG-Frage, eine, die das Lesen einer bestimmten Datei erfordert, und eine, die das Finden von TODOs erfordert.
4. **Messen Sie es**: Zeit jeder der drei Antworten und notieren Sie diese in einer Markdown-Zelle. Kommentieren Sie, ob die Latenz für Ihren beabsichtigten Arbeitsablauf akzeptabel ist.

Schreiben Sie dann einen kurzen Absatz darüber, **was Sie für diesen Prüfer in die Cloud verlagern und was Sie lokal behalten würden** und warum. Bewertet wird, ob die lokalen Komponenten korrekt miteinander verbunden sind und ob Ihr hybrides Reasoning stimmig ist — nicht die Modellqualität.

## Zusammenfassung

In dieser Lektion haben Sie einen Agenten gebaut, der vollständig auf Ihrer eigenen Maschine läuft:

- **SLMs** tauschen Breite gegen Privatsphäre, Kosten und Offline-Betrieb ein — und glänzen, wenn sie **Tools orchestrieren** statt das gesamte Wissen selbst zu tragen.
- **Foundry Local** stellt Modelle geräteintern über einen **OpenAI-kompatiblen Endpunkt** bereit, sodass Ihr Cloud-Agenten-Code mit einer einzigen Zeilenänderung übertragen wird.
- **Qwen Funktionsaufruf-Modelle** ermöglichen zuverlässige lokale Tool-Aufrufe — und damit lokale *Agenten*.
- **Lokales RAG** (Chroma) und **lokales MCP** geben dem Agenten Fähigkeiten, ohne die Maschine zu verlassen.
- **Hybride Muster** erlauben es, nach Sensitivität und Schwierigkeit zu routen, wobei lokal als eleganter Fallback dient.

Dies schließt den Bereitstellungsbogen ab: Lektion 16 skalierte Agenten in Microsoft Foundry hoch, und diese Lektion hat sie auf eine einzelne Workstation herunter skaliert. Die nächste Lektion widmet sich der sicheren Bereitstellung von Agenten.

## Zusätzliche Ressourcen

- <a href="https://learn.microsoft.com/azure/ai-foundry/foundry-local/" target="_blank">Microsoft Foundry Local Dokumentation</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Microsoft Foundry Dokumentation</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Qwen Funktionsaufruf Dokumentation</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Chroma Vektor-Datenbank</a>

## Vorherige Lektion

[Bereitstellung skalierbarer Agenten](../16-deploying-scalable-agents/README.md)

## Nächste Lektion

[Absicherung von KI-Agenten](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->