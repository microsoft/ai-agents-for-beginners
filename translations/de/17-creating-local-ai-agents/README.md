# Lokale KI-Agenten mit Microsoft Foundry Local und Qwen erstellen

![Lokale KI-Agenten erstellen](../../../translated_images/de/lesson-17-thumbnail.f86434c595a408fc.webp)

In der vorherigen Lektion wurden Agenten *hoch* in die Cloud skaliert. Diese Lektion bringt sie *herunter* auf einen einzelnen Rechner. Am Ende haben Sie einen funktionsfähigen Engineering-Assistenten, der Schlussfolgerungen zieht, Tools aufruft, Ihre Dateien liest und Ihre Dokumentation durchsucht — **ohne einen einzigen Inferenzaufruf in der Cloud.**

Warum sollten Sie das wollen? Drei Gründe, die in der alltäglichen Engineering-Arbeit ständig vorkommen:

- **Datenschutz.** Der Code und die Dokumente verlassen den Rechner nie. Kein Prompt, kein Ausschnitt und keine Kundendaten überschreiten die Netzwerkgrenze.
- **Kosten.** Für lokale Inferenz fallen keine Kosten pro Token an. Sie können den ganzen Tag zum Preis des Stroms iterieren.
- **Offline.** Im Flugzeug, in einer gesicherten Einrichtung oder während eines Ausfalls funktioniert der Agent weiterhin.

Der Haken ist, dass Sie ein Cloud-Modell der Spitzenklasse gegen ein **Small Language Model (SLM)** eintauschen, das auf Ihrer CPU, GPU oder NPU läuft. In dieser Lektion geht es darum, Agenten zu entwickeln, die innerhalb dieser Einschränkung *gut* funktionieren, anstatt so zu tun, als gäbe es diese Einschränkung nicht.

## Einführung

Diese Lektion behandelt:

- **Small Language Models (SLMs)** — was sie sind, worin sie glänzen und worin nicht.
- **Microsoft Foundry Local** — eine Laufzeitumgebung, die Modelle herunterlädt und auf dem Gerät über eine **OpenAI-kompatible API** bereitstellt.
- **Qwen-Modelle mit Function Calling** — SLMs, die zuverlässig Tool-Aufrufe erzeugen, wodurch lokale *Agenten* (und nicht nur lokale Chats) möglich werden.
- **Lokale Tools, lokales RAG und lokales MCP** — dem Agenten Fähigkeiten ohne Cloud bereitstellen.
- **Hybride Muster** — wann Sie alles lokal ausführen sollten und wann die Cloud sinnvoll ist.

## Lernziele

Nach Abschluss dieser Lektion wissen Sie, wie Sie:

- die Abwägungen bei SLMs erläutern und geeignete Anwendungsfälle für lokale Agenten auswählen.
- ein Qwen-Modell mit Foundry Local lokal bereitstellen und über den OpenAI-kompatiblen Endpunkt damit verbinden.
- einen Tool-aufrufenden Agenten erstellen, der vollständig auf Ihrer Workstation läuft.
- lokales RAG über Ihre eigenen Dokumente mit einer lokalen Vektordatenbank (Chroma) hinzufügen.
- den Agenten mit einem lokalen MCP-Server verbinden und hybride lokale/Cloud-Architekturen beurteilen.

## Voraussetzungen

In dieser Lektion wird vorausgesetzt, dass Sie die vorherigen Lektionen abgeschlossen haben und mit Folgendem vertraut sind:

- [Tool-Nutzung](../04-tool-use/README.md) (Lektion 4) und [Agentic RAG](../05-agentic-rag/README.md) (Lektion 5).
- [Agentenprotokolle / MCP](../11-agentic-protocols/README.md) (Lektion 11).
- Dem [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lektion 14).

Außerdem benötigen Sie:

- Eine Entwickler-Workstation. **8 GB RAM sind ein realistisches Minimum**; mit mindestens 16 GB sind Sie gut aufgestellt. Eine GPU oder NPU ist hilfreich, aber nicht erforderlich.
- Eine installierte **Microsoft Foundry Local**-Instanz (siehe den Einrichtungsabschnitt unten).
- Python 3.12+ und die Pakete im Repository [`requirements.txt`](../../../requirements.txt) sowie `foundry-local-sdk` (2.x), `openai` und `chromadb` für diese Lektion.

## Small Language Models: Das richtige Werkzeug für lokale Aufgaben

Ein Cloud-Modell der Spitzenklasse verfügt über Hunderte Milliarden Parameter und ein Rechenzentrum im Hintergrund. Ein SLM hat einige Milliarden Parameter und muss in den Arbeitsspeicher Ihres Laptops passen. Dieser Unterschied setzt klare Erwartungen.

**SLMs eignen sich gut für:**

- Strukturierte, klar begrenzte Aufgaben — Klassifizierung, Extraktion und Zusammenfassung eines bekannten Dokuments.
- **Tool-Aufrufe** — entscheiden, welche Funktion mit welchen Argumenten aufgerufen werden soll.
- Schnelles, kostengünstiges und privates Iterieren mit Ihren eigenen Daten.

**SLMs sind weniger gut bei:**

- Offenem, mehrstufigem Schlussfolgern über einen großen Kontext hinweg.
- Umfassendem Weltwissen (sie haben weniger gesehen und vergessen mehr).

Die erfolgversprechende Strategie für lokale Agenten lautet daher: **Lassen Sie das SLM orchestrieren und die Tools die schwere Arbeit erledigen.** Das Modell muss Ihre Codebasis nicht *kennen* — es muss wissen, wann es `read_file` und `search_docs` aufrufen soll. Das spielt die Stärken eines SLM direkt aus.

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

**Microsoft Foundry Local** ist eine leichtgewichtige Laufzeitumgebung, die Modelle vollständig auf Ihrem Rechner herunterlädt, verwaltet und bereitstellt. Für uns ist ihr wichtigstes Merkmal, dass sie einen **OpenAI-kompatiblen HTTP-Endpunkt** bereitstellt — dadurch funktionieren das OpenAI SDK und der OpenAI-Client des Microsoft Agent Framework damit, wenn Sie lediglich `base_url` ändern. Alles, was Sie über die Entwicklung von Agenten gelernt haben, lässt sich direkt übertragen; nur der Endpunkt wechselt von der Cloud zu `localhost`.

Foundry Local wählt außerdem automatisch den am besten geeigneten Build eines Modells für Ihre Hardware aus — einen CPU-, CUDA/GPU- oder NPU-Build — sodass Sie nicht für jeden Rechner manuell optimieren müssen.

### Einrichtung

Installieren Sie Foundry Local (Informationen zu Ihrem Betriebssystem finden Sie in der [Dokumentation](https://learn.microsoft.com/azure/foundry-local/get-started)) und überprüfen Sie anschließend, ob es funktioniert:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Sobald der Dienst läuft, steht Ihnen ein lokaler, OpenAI-kompatibler Endpunkt zur Verfügung (normalerweise `http://localhost:PORT/v1`). Das Notebook verwendet das `foundry-local-sdk`, um das Modell herunterzuladen und zu laden sowie den Endpunkt selbst zu starten. Anschließend liest es die URL aus dem SDK aus, sodass Sie den Port nicht fest codieren müssen.

## Qwen Function Calling: Warum es wichtig ist

Ein Agent ist nur dann ein Agent, wenn er Tools aufrufen kann. Viele SLMs können chatten, erzeugen aber unzuverlässige oder fehlerhafte Tool-Aufrufe. **Qwen**-Modelle werden auf Function Calling trainiert und erzeugen durchgehend wohlgeformte Tool-Aufrufstrukturen — genau dadurch wird aus einem lokalen Chatmodell ein lokaler *Agent*.

Der Ablauf entspricht der üblichen Tool-Aufruf-Schleife, die Sie bereits kennen, läuft aber direkt auf dem Gerät:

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

Bei der Dokumentationssuche zeigen lokale Agenten, was sie können. Statt darauf zu hoffen, dass sich das SLM die Dokumentation Ihres Frameworks eingeprägt hat, betten Sie diese Dokumentation in eine **lokale Vektordatenbank** ein und lassen den Agenten bei Bedarf die relevanten Abschnitte abrufen.

Wir verwenden **Chroma**, einen eingebetteten Vektorspeicher, der im Prozess läuft und keinen zu verwaltenden Server benötigt. Die gesamte Pipeline ist lokal: lokales Einbettungsmodell → lokale Vektoren → lokaler Abruf → lokales SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Dies ist dasselbe Agentic-RAG-Muster wie in Lektion 5 — der einzige Unterschied besteht darin, dass jede Komponente auf Ihrem Rechner läuft.

## Lokale MCP-Server

[MCP](../11-agentic-protocols/README.md) ist ein Transportprotokoll und kein Cloud-Dienst. Ein MCP-Server kann als lokaler Prozess auf `stdio` laufen und Ihrem Agenten über das Standardprotokoll Tools bereitstellen. So können Sie das wachsende Ökosystem der MCP-Server — Dateisystemzugriff, Git-Operationen, Datenbankabfragen — vollständig offline wiederverwenden.

Die Sicherheitslage unterscheidet sich von der Cloud, aber es gibt weiterhin Sicherheitsrisiken: Ein lokaler MCP-Server läuft nach wie vor mit den Berechtigungen Ihres Benutzers. Beschränken Sie daher, worauf er zugreifen darf (auf ein Projektverzeichnis statt auf Ihren gesamten Benutzerordner), und behandeln Sie seine Ausgaben als Eingaben, die überprüft werden müssen.

## Hybride Muster aus Cloud und lokaler Ausführung

„Local-first“ bedeutet nicht „nur lokal“. Ausgereifte Systeme leiten Anfragen nach Sensibilität und Schwierigkeit weiter:

| Situation | Ausführungsort |
| --- | --- |
| Sensibler Code / sensible Daten oder Offlinebetrieb | **Lokales SLM** |
| Einfache, klar begrenzte Aufgabe | **Lokales SLM** (günstig, schnell) |
| Schwieriges mehrstufiges Schlussfolgern mit nicht sensiblen Daten | **Cloud-Modell** |
| Alles während eines Ausfalls | **Lokales SLM** (eleganter Ausweichbetrieb) |

Dies entspricht der Idee des **Model-Routings** aus Lektion 16 — nur dass nun einer der „Modelle“ Ihr eigener Rechner ist. Ein robustes Design greift auf die lokale Ausführung zurück, wenn die Cloud nicht verfügbar ist, sodass die Qualität des Agenten sinkt, statt dass er vollständig ausfällt.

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

Öffnen Sie [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) und arbeiten Sie es durch. Sie erstellen einen **lokalen Engineering-Assistenten**, der vollständig auf Ihrer Workstation läuft und Folgendes kann:

1. **Tools aufrufen** — über Qwen Function Calling mit Foundry Local.
2. **Lokale Dateioperationen ausführen** — Dateien in einem Projektverzeichnis auflisten und lesen.
3. **Code analysieren** — einfache Kennzahlen zu einer Quelldatei ausgeben.
4. **Dokumentation durchsuchen** — lokales RAG über einen Dokumentationsordner mit Chroma.
5. **MCP verwenden** — eine Verbindung zu einem lokalen MCP-Server herstellen (mit elegantem Überspringen, wenn keiner konfiguriert ist).

Zu keinem Zeitpunkt wird Cloud-Inferenz verwendet.

### Schritt-für-Schritt-Anleitung

Der Assistent verbindet sich über den OpenAI-kompatiblen Endpunkt mit Foundry Local. Daher sieht der Agentencode fast genauso aus wie in den Cloud-Lektionen — nur der Client ändert sich:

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

Beachten Sie die Sandbox-Prüfung — auch lokal ist ein Tool, das beliebige Pfade liest, ein Risiko. Im Notebook ist jedes Tool auf ein einzelnes Projektstammverzeichnis beschränkt.

## Wissensüberprüfung

Überprüfen Sie Ihr Verständnis, bevor Sie mit der Aufgabe fortfahren.

**1. Nennen Sie zwei konkrete Gründe, einen Agenten lokal statt in der Cloud auszuführen.**

<details>
<summary>Antwort</summary>

Beliebige zwei der folgenden Gründe: **Datenschutz** (Code und Daten verlassen den Rechner nie), **Kosten** (keine Inferenzkosten pro Token) und **Offlinefähigkeit** (funktioniert ohne Netzwerk — im Flugzeug, in einer gesicherten Einrichtung oder während eines Ausfalls). Regulatorische oder Compliance-Vorgaben, die das Senden von Daten außerhalb des Geräts verbieten, sind ein häufiger Grund für den Datenschutzaspekt.
</details>

**2. Wie sollte die Arbeit zwischen einem SLM und seinen Tools in einem lokalen Agenten aufgeteilt werden, und warum?**

<details>
<summary>Antwort</summary>

Lassen Sie das SLM **orchestrieren** (entscheiden, welches Tool mit welchen Argumenten aufgerufen wird) und die **Tools die schwere Arbeit erledigen** (Dateien lesen, Dokumente abrufen, Ergebnisse berechnen). SLMs sind stark bei begrenzten Entscheidungen wie der Tool-Auswahl, aber weniger stark bei umfassendem Wissen und langem mehrstufigem Schlussfolgern. Sich auf Tools zu stützen, spielt daher ihre Stärken aus.
</details>

**3. Was ermöglicht die Wiederverwendung von Cloud-Agentencode mit Foundry Local?**

<details>
<summary>Antwort</summary>

Foundry Local stellt einen **OpenAI-kompatiblen HTTP-Endpunkt** bereit. Das OpenAI SDK und der OpenAI-Client des Agent Framework funktionieren damit, wenn Sie nur `base_url` ändern (und einen lokalen Platzhalter-API-Schlüssel verwenden). Der übrige Agentencode bleibt unverändert.
</details>

**4. Warum verwenden wir speziell ein Qwen-Modell mit Function Calling statt irgendeines SLMs?**

<details>
<summary>Antwort</summary>

Weil ein Agent zuverlässige, wohlgeformte **Tool-Aufrufe** erzeugen muss. Viele SLMs können chatten, geben aber fehlerhafte oder uneinheitliche Tool-Aufrufstrukturen aus. Qwen-Modelle werden auf Function Calling trainiert und erzeugen konsistente Tool-Aufrufe. Genau dadurch wird aus einem lokalen Chatmodell ein funktionsfähiger lokaler Agent.
</details>

**5. Welche Komponenten der lokalen RAG-Pipeline laufen auf dem Rechner?**

<details>
<summary>Antwort</summary>

Alle: das Einbettungsmodell, die Vektordatenbank (Chroma auf der Festplatte), der Abrufschritt und das SLM. Dokumente werden lokal eingebettet, lokal gespeichert und lokal abgerufen; ein lokales Modell zieht Schlussfolgerungen daraus — keine Komponente greift auf die Cloud zu.
</details>

**6. Ein lokaler MCP-Server läuft auf Ihrem Rechner. Ist er dadurch automatisch sicher? Welche Vorsichtsmaßnahme sollten Sie dennoch treffen?**

<details>
<summary>Antwort</summary>

Nein. Ein lokaler MCP-Server läuft mit den Berechtigungen Ihres Benutzers und kann daher auf alles zugreifen, worauf auch Sie zugreifen können. Beschränken Sie ihn auf das, was er benötigt (beispielsweise auf ein einzelnes Projektverzeichnis statt auf Ihren gesamten Benutzerordner), und behandeln Sie seine Ausgaben als Eingaben, die vor ihrer Verwendung überprüft werden müssen.
</details>

**7. Beschreiben Sie eine sinnvolle hybride Routing-Regel, die ein lokales Modell einbezieht.**

<details>
<summary>Antwort</summary>

Leiten Sie sensible Anfragen oder Offlineanfragen an das lokale SLM weiter; einfache, klar begrenzte Aufgaben an das lokale SLM, um Geschwindigkeit und Kosten zu optimieren; schwierige mehrstufige Schlussfolgerungen mit nicht sensiblen Daten an ein Cloud-Modell; und greifen Sie auf das lokale SLM zurück, wenn die Cloud nicht verfügbar ist, damit die Qualität des Agenten elegant sinkt, statt dass er ausfällt. Das ist Model-Routing (Lektion 16), wobei der lokale Rechner eines der Modelle ist.
</details>

**8. Wie viel RAM ist realistisch mindestens erforderlich, um den lokalen Agenten aus dieser Lektion auszuführen, und welchen Vorteil bietet mehr RAM?**

<details>
<summary>Antwort</summary>

Rund **8 GB** sind ein realistisches Minimum; mit mindestens 16 GB sind Sie gut aufgestellt. Mehr RAM ermöglicht es Ihnen, größere und leistungsfähigere Modelle auszuführen und mehr Kontext im Speicher zu halten. Eine GPU oder NPU beschleunigt die Inferenz, ist aber nicht erforderlich — Foundry Local wählt einen CPU-Build aus, wenn kein Beschleuniger verfügbar ist.
</details>

## Aufgabe

Erweitern Sie den lokalen Engineering-Assistenten zu einem **lokalen Dokumentationsprüfer** für ein kleines Projekt Ihrer Wahl (Sie können dafür auch einen der Lektionenordner dieses Repositories verwenden).

Ihre Abgabe sollte:

1. **Einen echten Dokumentations-/Codeordner** in Chroma indizieren (mindestens fünf Dateien).
2. **Füge ein `find_todos`-Tool hinzu**, das das Projekt nach `TODO`/`FIXME`-Kommentaren durchsucht und sie mit Datei- und Zeilennummer zurückgibt — unter Beibehaltung derselben Sandbox-Prüfung wie bei `read_file`.
3. **Stelle dem Agenten drei Fragen**, die ihn dazu zwingen, Tools zu kombinieren: eine reine RAG-Frage, eine, für die eine bestimmte Datei gelesen werden muss, und eine, für die TODOs gefunden werden müssen.
4. **Miss die Zeit**: Stoppe die Zeit für jede der drei Antworten und notiere sie in einer Markdown-Zelle. Kommentiere, ob die Latenz für deinen vorgesehenen Arbeitsablauf akzeptabel ist.

Schreibe anschließend einen kurzen Absatz darüber, **was du für diesen Reviewer in die Cloud verlagern und was du lokal behalten würdest** und warum. Bewertet wird, ob die lokalen Komponenten korrekt miteinander verbunden sind und ob deine hybride Abwägung stichhaltig ist — nicht die Modellqualität.

## Zusammenfassung

In dieser Lektion hast du einen Agenten erstellt, der vollständig auf deinem eigenen Rechner läuft:

- **SLMs** tauschen Reichweite gegen Datenschutz, Kosten und Offline-Betrieb ein — und spielen ihre Stärken aus, wenn sie **Tools orchestrieren**, statt selbst das gesamte Wissen bereitzustellen.
- **Foundry Local** stellt Modelle auf dem Gerät über einen **OpenAI-kompatiblen Endpunkt** bereit, sodass sich dein Cloud-Agentencode mit einer Änderung in einer Zeile übertragen lässt.
- **Qwen-Modelle mit Function Calling** ermöglichen zuverlässige lokale Tool-Aufrufe — und damit lokale *Agenten*.
- **Lokales RAG** (Chroma) und **lokales MCP** geben dem Agenten Fähigkeiten, ohne die Maschine zu verlassen.
- **Hybride Muster** ermöglichen das Routing nach Sensibilität und Schwierigkeit, wobei lokal als nahtlose Ausweichlösung dient.

Damit ist der Bereitstellungsbogen abgeschlossen: Lektion 16 skalierte Agenten mit Microsoft Foundry nach oben, und diese Lektion brachte sie auf eine einzelne Arbeitsstation. In der nächsten Lektion geht es darum, bereitgestellte Agenten sicher zu halten.

## Zusätzliche Ressourcen

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Dokumentation zu Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentation zu Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Dokumentation zu Qwen Function Calling</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Vektordatenbank Chroma</a>

## Vorherige Lektion

[Skalierbare Agenten bereitstellen](../16-deploying-scalable-agents/README.md)

## Nächste Lektion

[KI-Agenten absichern](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->