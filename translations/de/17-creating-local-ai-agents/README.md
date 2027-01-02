# Lokale KI-Agenten mit Microsoft Foundry Local und Qwen erstellen

![Lokale KI-Agenten erstellen](../../../translated_images/de/lesson-17-thumbnail.f86434c595a408fc.webp)

In der vorherigen Lektion wurden Agenten *hoch* in die Cloud skaliert. In dieser Lektion holen wir sie *herunter* auf einen einzelnen Rechner. Am Ende steht ein funktionierender Engineering-Assistent, der Schlussfolgerungen zieht, Tools aufruft, Ihre Dateien liest und Ihre Dokumentation durchsucht – **ohne einen einzigen Inferenzaufruf in der Cloud.**

Warum sollte man das wollen? Drei Gründe, die in der praktischen Entwicklungsarbeit immer wieder auftauchen:

- **Datenschutz.** Der Code und die Dokumente verlassen niemals den Rechner. Kein Prompt, kein Codeausschnitt und keine Kundendaten überschreiten die Netzwerkgrenze.
- **Kosten.** Bei lokaler Inferenz fallen keine Kosten pro Token an. Sie können den ganzen Tag iterieren – zum Preis des Stroms.
- **Offline.** Im Flugzeug, in einer sicheren Einrichtung oder während eines Ausfalls funktioniert der Agent weiterhin.

Der Haken: Sie tauschen ein Cloud-Modell der Spitzenklasse gegen ein **kleines Sprachmodell (SLM)** ein, das auf Ihrer CPU, GPU oder NPU läuft. In dieser Lektion geht es darum, Agenten zu entwickeln, die unter dieser Einschränkung *gut* funktionieren, statt so zu tun, als gäbe es sie nicht.

## Einführung

In dieser Lektion behandeln wir:

- **Kleine Sprachmodelle (SLMs)** – was sie sind, worin sie glänzen und wo ihre Grenzen liegen.
- **Microsoft Foundry Local** – eine Laufzeitumgebung, die Modelle auf das Gerät herunterlädt und dort über eine **mit OpenAI kompatible API**.
- **Qwen-Modelle für Function Calling** – SLMs, die zuverlässig Tool-Aufrufe erzeugen und damit lokale *Agenten* (und nicht nur lokalen Chat) ermöglichen.
- **Lokale Tools, lokales RAG und lokales MCP** – damit der Agent auch ohne Cloud leistungsfähig ist.
- **Hybride Muster** – wann lokal gearbeitet werden sollte und wann die Cloud sinnvoll ist.

## Lernziele

Nach Abschluss dieser Lektion wissen Sie, wie Sie:

- die Abwägungen bei SLMs erklären und geeignete Anwendungsfälle für lokale Agenten auswählen.
- ein Qwen-Modell mit Foundry Local lokal bereitstellen und über den OpenAI-kompatiblen Endpunkt damit verbinden.
- einen Tool-aufrufenden Agenten erstellen, der vollständig auf Ihrer Workstation läuft.
- lokales RAG über Ihre eigenen Dokumente mit einer lokalen Vektordatenbank hinzufügen (Chroma).
- den Agenten mit einem lokalen MCP-Server verbinden und hybride lokale/Cloud-Architekturen abwägen.

## Voraussetzungen

In dieser Lektion wird vorausgesetzt, dass Sie die vorherigen Lektionen abgeschlossen haben und mit Folgendem vertraut sind:

- [Tool-Verwendung](../04-tool-use/README.md) (Lektion 4) und [Agentic RAG](../05-agentic-rag/README.md) (Lektion 5).
- [Agentenprotokolle / MCP](../11-agentic-protocols/README.md) (Lektion 11).
- dem [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lektion 14).

Außerdem benötigen Sie:

- Eine Entwickler-Workstation. **8 GB RAM sind ein realistisches Minimum**; Mit 16 GB oder mehr sind Sie gut aufgestellt. Eine GPU oder NPU ist hilfreich, aber nicht erforderlich.
- **Microsoft Foundry Local** installiert (siehe den Setup-Abschnitt weiter unten).
- Python 3.12+ und die Pakete im Repository [`requirements.txt`](../../../requirements.txt), sowie `foundry-local-sdk` (2.x), `openai`und `chromadb` für diese Lektion.

## Kleine Sprachmodelle: das richtige Werkzeug für lokale Aufgaben

Ein Cloud-Modell der Spitzenklasse hat Hunderte Milliarden Parameter und ein Rechenzentrum im Rücken. Ein SLM hat einige Milliarden Parameter und muss in den Arbeitsspeicher Ihres Laptops passen. Dieser Unterschied setzt klare Erwartungen.

**SLMs eignen sich gut für:**

- Strukturierte, klar abgegrenzte Aufgaben – Klassifizierung, Extraktion und Zusammenfassung eines bekannten Dokuments.
- **Tool-Aufrufe** – entscheiden, welche Funktion mit welchen Argumenten aufgerufen werden soll.
- Schnelle, kostengünstige und private Iterationen mit Ihren eigenen Daten.

**SLMs sind weniger gut bei:**

- offenem, mehrstufigem Schlussfolgern über große Kontexte hinweg.
- Umfassendem Weltwissen (sie haben weniger gesehen und vergessen mehr).

Die beste Strategie für lokale Agenten lautet daher: **Das SLM orchestriert, und die Tools übernehmen die eigentliche Arbeit.** Das Modell muss Ihre Codebasis nicht *kennen* – es muss wissen, wann es `read_file` und `search_docs`aufrufen soll. Das spielt die Stärken eines SLM direkt aus.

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

**Microsoft Foundry Local** ist eine schlanke Laufzeitumgebung, die Modelle vollständig auf Ihren Rechner herunterlädt, verwaltet und dort bereitstellt. Für uns ist besonders wichtig, dass sie einen **mit OpenAI kompatiblen HTTP-Endpunkt** bereitstellt – das bedeutet, dass das OpenAI SDK und der OpenAI-Client des Microsoft Agent Framework damit funktionieren, wenn Sie lediglich `base_url`ändern. Alles, was Sie über die Entwicklung von Agenten gelernt haben, lässt sich direkt übertragen; nur der Endpunkt wechselt von der Cloud zu `localhost`.

Foundry Local wählt außerdem automatisch den am besten geeigneten Modell-Build für Ihre Hardware aus – einen CPU-Build, einen CUDA-/GPU-Build oder einen NPU-Build. So müssen Sie nicht für jeden Rechner manuell optimieren.

### Einrichtung

Installieren Sie Foundry Local (siehe die [Dokumentation](https://learn.microsoft.com/azure/foundry-local/get-started) für Ihr Betriebssystem), und prüfen Sie anschließend, ob es funktioniert:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Sobald der Dienst läuft, steht Ihnen ein lokaler, OpenAI-kompatibler Endpunkt zur Verfügung (typischerweise `http://localhost:PORT/v1`). Das Notebook verwendet den `foundry-local-sdk` zum Herunterladen und Laden des Modells sowie zum Starten des Endpunkts. Anschließend liest es die URL aus dem SDK aus, sodass Sie den Port nicht fest codieren müssen.

## Qwen Function Calling: Warum es wichtig ist

Ein Agent ist nur dann ein Agent, wenn er Tools aufrufen kann. Viele SLMs können chatten, erzeugen aber unzuverlässige oder fehlerhafte Tool-Aufrufe. **Qwen-** Modelle werden für Function Calling trainiert und erzeugen zuverlässig korrekt formatierte Tool-Aufrufstrukturen – genau das macht aus einem lokalen Chatmodell einen lokalen *Agenten*.

Der Ablauf entspricht dem bekannten Tool-Aufruf-Zyklus, findet aber direkt auf dem Gerät statt:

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

Bei der Dokumentationssuche spielen lokale Agenten ihre Stärken aus. Statt darauf zu hoffen, dass das SLM sich die Dokumentation Ihres Frameworks gemerkt hat, betten Sie diese in eine **lokale Vektordatenbank** ein und lassen den Agenten bei Bedarf die relevanten Textabschnitte abrufen.

Wir verwenden **Chroma**, , einen eingebetteten Vektorspeicher, der ohne zu verwaltenden Server direkt im Prozess läuft. Die gesamte Pipeline ist lokal: lokales Einbettungsmodell → lokale Vektoren → lokaler Abruf → lokales SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Dies ist dasselbe Agentic-RAG-Muster wie in Lektion 5 – nur läuft jetzt jede Komponente auf Ihrem Rechner.

## Lokale MCP-Server

[MCP](../11-agentic-protocols/README.md) ist ein Transportprotokoll und kein Cloud-Dienst. Ein MCP-Server kann als lokaler Prozess auf `stdio`laufen und Ihrem Agenten über das Standardprotokoll Tools bereitstellen. So können Sie das wachsende MCP-Server-Ökosystem – Dateisystemzugriff, Git-Operationen und Datenbankabfragen – vollständig offline nutzen.

Die Sicherheitslage unterscheidet sich von der Cloud, ist aber nicht risikofrei: Ein lokaler MCP-Server läuft weiterhin mit den Berechtigungen Ihres Benutzers. Beschränken Sie daher seinen Zugriff auf (ein Projektverzeichnis und nicht Ihren gesamten Home-Ordner) und behandeln Sie seine Ausgaben als Eingaben, die validiert werden müssen.

## Hybride Muster für Cloud und lokale Ausführung

Local-first bedeutet nicht ausschließlich lokal. Ausgereifte Systeme leiten Anfragen anhand ihrer Vertraulichkeit und Komplexität weiter:

| Situation | Ausführungsort |
| --- | --- |
| Vertraulicher Code / Daten oder Offline-Betrieb | **Lokales SLM** |
| Einfache, klar abgegrenzte Aufgabe | **Lokales SLM** (kostengünstig, schnell) |
| Komplexes mehrstufiges Schlussfolgern mit nicht vertraulichen Daten | **Cloud-Modell** |
| Alles während eines Ausfalls | **Lokales SLM** (kontrollierter Funktionsabbau) |

Dies entspricht dem **Modell-Routing-** Konzept aus Lektion 16 – mit dem Unterschied, dass eines der „Modelle“ nun Ihr eigener Rechner ist. Eine robuste Architektur wechselt auf lokal, wenn die Cloud nicht verfügbar ist, sodass die Qualität des Agenten abnimmt, statt dass er vollständig ausfällt.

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

Öffnen Sie [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) und arbeiten Sie die Schritte durch. Sie erstellen einen **lokalen Engineering-Assistenten** , der vollständig auf Ihrer Workstation läuft und Folgendes kann:

1. **Tools aufrufen** – über Qwen Function Calling mit Foundry Local.
2. **Lokale Dateioperationen ausführen** – Dateien in einem Projektverzeichnis auflisten und lesen.
3. **Code analysieren** – grundlegende Kennzahlen zu einer Quelldatei ausgeben.
4. **Dokumentation durchsuchen** – lokales RAG über einen Dokumentationsordner mit Chroma.
5. **MCP verwenden** – eine Verbindung zu einem lokalen MCP-Server herstellen (und den Schritt überspringen, falls keiner konfiguriert ist).

Es wird zu keinem Zeitpunkt Cloud-Inferenz verwendet.

### Schritt-für-Schritt-Anleitung

Der Assistent verbindet sich über den OpenAI-kompatiblen Endpunkt mit Foundry Local. Der Agent-Code sieht daher fast genauso aus wie in den Lektionen zur Cloud – nur der Client ändert sich:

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

Bei den Tools handelt es sich um gewöhnliche Python-Funktionen, die auf ein Projektverzeichnis beschränkt sind:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Beachten Sie die Sandbox-Prüfung – selbst lokal ist ein Tool, das beliebige Pfade lesen kann, ein Sicherheitsrisiko. Das Notebook beschränkt jedes Tool auf ein einzelnes Projektstammverzeichnis.

## Wissensüberprüfung

Überprüfen Sie Ihr Verständnis, bevor Sie mit der Aufgabe fortfahren.

**1. Nennen Sie zwei konkrete Gründe, einen Agenten lokal statt in der Cloud auszuführen.**

<details>
<summary>Antwort</summary>

Zwei beliebige davon: **Datenschutz** (Code und Daten verlassen niemals den Rechner), **Kosten** (keine Inferenzkosten pro Token)und **Offline-Fähigkeit** (funktioniert ohne Netzwerk – im Flugzeug, in einer sicheren Einrichtung oder während eines Ausfalls). Anforderungen an die Einhaltung gesetzlicher/Vorschriften, die das Senden von Daten außerhalb des Geräts untersagen, sind ein häufiger Grund für den Datenschutzaspekt.
</details>

**2. Wie sollten die Aufgaben zwischen einem SLM und seinen Tools in einem lokalen Agenten aufgeteilt werden, und warum?**

<details>
<summary>Antwort</summary>

Das SLM sollte **orchestrieren** (– entscheiden, welches Tool mit welchen Argumenten aufgerufen wird –) und die **Tools sollten die eigentliche Arbeit übernehmen** (– Dateien lesen, Dokumente abrufen und Ergebnisse berechnen. SLMs sind stark bei klar begrenzten Entscheidungen wie der Tool-Auswahl, aber weniger gut bei umfassendem Wissen und langem mehrstufigem Schlussfolgern. Tools zu nutzen, spielt daher ihre Stärken aus.).
</details>

**3. Was ermöglicht es, Cloud-Agenten-Code mit Foundry Local wiederzuverwenden?**

<details>
<summary>Antwort</summary>

Foundry Local stellt einen **mit OpenAI kompatiblen HTTP-Endpunkt**. bereit. Das OpenAI SDK und der OpenAI-Client des Agent Framework funktionieren damit, wenn Sie lediglich den `base_url` (ändern und einen lokalen Platzhalter-API-Schlüssel verwenden). Alles andere am Agenten-Code bleibt gleich.
</details>

**4. Warum verwenden wir gezielt ein Qwen-Modell für Function Calling statt irgendeines SLMs?**

<details>
<summary>Antwort</summary>

Weil ein Agent zuverlässige, korrekt formatierte **Tool-Aufrufe**. erzeugen muss. Viele SLMs können chatten, geben aber fehlerhafte oder uneinheitliche Tool-Aufrufstrukturen aus. Qwen-Modelle werden für Function Calling trainiert und erzeugen konsistente Tool-Aufrufe. Dadurch wird aus einem lokalen Chatmodell ein funktionierender lokaler Agent.
</details>

**5. Welche Komponenten der lokalen RAG-Pipeline laufen auf dem Rechner?**

<details>
<summary>Antwort</summary>

Alle: das Einbettungsmodell, die Vektordatenbank (Chroma auf der Festplatte), der Abrufschritt und das SLM. Dokumente werden lokal eingebettet, gespeichert und abgerufen und von einem lokalen Modell verarbeitet – keine Komponente greift auf die Cloud zu.
</details>

**6. Ein lokaler MCP-Server läuft auf Ihrem Rechner. Ist er deshalb automatisch sicher? Welche Vorsichtsmaßnahme sollten Sie dennoch treffen?**

<details>
<summary>Antwort</summary>

Nein. Ein lokaler MCP-Server läuft mit den Berechtigungen Ihres Benutzers und kann daher auf alles zugreifen, worauf Sie zugreifen können. Beschränken Sie ihn auf das, was er benötigt, (zum Beispiel auf ein einzelnes Projektverzeichnis statt auf Ihren gesamten Home-Ordner,) und behandeln Sie seine Ausgaben als Eingaben, die vor der Verwendung validiert werden müssen.
</details>

**7. Beschreiben Sie eine sinnvolle hybride Routing-Regel, die ein lokales Modell einbezieht.**

<details>
<summary>Antwort</summary>

Leiten Sie vertrauliche Anfragen oder Offline-Anfragen an das lokale SLM weiter; nutzen Sie das lokale SLM für einfache, klar abgegrenzte Aufgaben, um Zeit und Kosten zu sparen; leiten Sie komplexes mehrstufiges Schlussfolgern mit nicht vertraulichen Daten an ein Cloud-Modell weiter; und wechseln Sie bei Nichtverfügbarkeit der Cloud auf das lokale SLM, damit die Leistung des Agenten kontrolliert abnimmt, statt dass er ausfällt. Das ist Modell-Routing (aus Lektion 16) mit dem lokalen Rechner als einem der Modelle.
</details>

**8. Wie viel RAM ist mindestens realistisch, um den lokalen Agenten aus dieser Lektion auszuführen, und was bringt zusätzlicher RAM?**

<details>
<summary>Antwort</summary>

Etwa **8 GB** sind ein realistisches Minimum; mit 16 GB oder mehr sind Sie gut aufgestellt. Mehr RAM ermöglicht größere und leistungsfähigere Modelle sowie mehr Kontext im Arbeitsspeicher. Eine GPU oder NPU beschleunigt die Inferenz, ist aber nicht erforderlich – Foundry Local wählt einen CPU-Build aus, wenn kein Beschleuniger verfügbar ist.
</details>

## Aufgabe

Erweitern Sie den lokalen Engineering-Assistenten zu einem **lokalen Dokumentationsprüfer** für ein kleines Projekt Ihrer Wahl (verwenden Sie bei Bedarf einen der Lektionsordner dieses Repositorys).

Ihre Abgabe sollte Folgendes umfassen:

1. **Einen echten Dokumentations-/Code-Ordner** in Chroma indexieren (mit mindestens fünf Dateien).
2. **Fügen Sie ein `find_todos` Tool** das das Projekt nach `TODO`/`FIXME` Kommentaren durchsucht und sie mit Datei- und Zeilennummer zurückgibt – unter Beibehaltung derselben Sandbox-Prüfung wie `read_file`.
3. **Stellen Sie dem Agenten drei Fragen** bei denen er Tools kombinieren muss: eine reine RAG-Frage, eine, für die eine bestimmte Datei gelesen werden muss, und eine, bei der TODOs gefunden werden müssen.
4. **Messen Sie die Laufzeit**: Stoppen Sie die Zeit für jede der drei Antworten und halten Sie sie in einer Markdown-Zelle fest. Kommentieren Sie, ob die Latenz für Ihren vorgesehenen Arbeitsablauf akzeptabel ist.

Verfassen Sie anschließend einen kurzen Absatz darüber, **was Sie für diesen Reviewer in die Cloud verlagern und was Sie lokal behalten würden** und warum. Bewertet wird, ob die lokalen Komponenten korrekt miteinander verbunden sind und ob Ihre hybride Entscheidungsfindung fundiert ist – nicht die Modellqualität.

## Zusammenfassung

In dieser Lektion haben Sie einen Agenten erstellt, der vollständig auf Ihrem eigenen Rechner läuft:

- **SLMs** verzichten auf Breite zugunsten von Datenschutz, geringeren Kosten und Offline-Betrieb – und glänzen, wenn sie **Tools orchestrieren** anstatt selbst das gesamte Wissen bereitzustellen.
- **Foundry Local** stellt Modelle auf dem Gerät über einen **OpenAI-kompatiblen Endpunkt**, bereit, sodass sich Ihr Cloud-Agent-Code mit einer einzeiligen Änderung übertragen lässt.
- **Qwen-Modelle mit Funktionsaufruf** machen zuverlässige lokale Tool-Aufrufe – und damit lokale *Agenten* – möglich.
- **Lokales RAG** (Chroma) und **lokales MCP** geben dem Agenten Fähigkeiten, ohne dass er die Maschine verlassen muss.
- **Hybride Muster** ermöglichen eine Weiterleitung nach Sensibilität und Schwierigkeitsgrad, wobei die lokale Ausführung als nahtlose Ausweichlösung dient.

Damit ist der Bereitstellungsbogen abgeschlossen: In Lektion 16 haben Sie Agenten mit Microsoft Foundry skaliert, und in dieser Lektion haben Sie sie auf einen einzelnen Arbeitsplatzrechner verkleinert. In der nächsten Lektion geht es darum, bereitgestellte Agenten sicher zu halten.

## Zusätzliche Ressourcen

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Dokumentation zu Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentation zu Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Dokumentation zu Qwen-Funktionsaufrufen</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Chroma-Vektordatenbank</a>

## Vorherige Lektion

[Skalierbare Agenten bereitstellen](../16-deploying-scalable-agents/README.md)

## Nächste Lektion

[KI-Agenten absichern](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->