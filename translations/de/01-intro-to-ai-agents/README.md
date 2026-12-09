[![Einführung in KI-Agenten](../../../translated_images/de/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Klicke auf das Bild oben, um das Video zu dieser Lektion anzusehen)_

# Einführung in KI-Agenten und Anwendungsfälle für Agenten

Willkommen zum Kurs **KI-Agenten für Einsteiger**! Dieser Kurs vermittelt dir die grundlegenden Kenntnisse — und echten, funktionierenden Code —, mit denen du KI-Agenten von Grund auf entwickeln kannst.

Komm vorbei und sag Hallo in der <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord Community</a> — dort findest du viele Lernende und KI-Entwickler, die gerne Fragen beantworten.

Bevor wir mit der Entwicklung loslegen, sollten wir sicherstellen, dass wir verstehen, was ein KI-Agent *ist* und wann es sinnvoll ist, einen einzusetzen.

---

## Einführung

Diese Lektion behandelt:

- Was KI-Agenten sind und welche verschiedenen Arten es gibt
- Für welche Arten von Aufgaben sich KI-Agenten am besten eignen
- Die grundlegenden Bausteine, die du beim Entwurf einer agentischen Lösung verwenden wirst

## Lernziele

Am Ende dieser Lektion solltest du Folgendes können:

- Erklären, was ein KI-Agent ist und wie er sich von einer regulären KI-Lösung unterscheidet
- Wissen, wann du einen KI-Agenten einsetzen solltest (und wann nicht)
- Einen grundlegenden Entwurf für eine agentische Lösung zu einem realen Problem skizzieren

---

## Definition von KI-Agenten und Arten von KI-Agenten

### Was sind KI-Agenten?

Eine einfache Erklärung:

> **KI-Agenten sind Systeme, mit denen Large Language Models (LLMs) tatsächlich *Dinge tun* können — indem sie ihnen Werkzeuge und Wissen an die Hand geben, um in der Welt zu handeln, statt nur auf Prompts zu reagieren.**

Sehen wir uns das etwas genauer an:

- **System** — Ein KI-Agent ist nicht nur eine einzelne Komponente. Er besteht aus mehreren Komponenten, die zusammenarbeiten. Im Kern hat jeder Agent drei Bestandteile:
  - **Umgebung** — Der Bereich, in dem der Agent arbeitet. Bei einem Reisebuchungsagenten wäre das die Buchungsplattform selbst.
  - **Sensoren** — So erfasst der Agent den aktuellen Zustand seiner Umgebung. Unser Reiseagent könnte die Verfügbarkeit von Hotels oder Flugpreise überprüfen.
  - **Aktoren** — So führt der Agent Aktionen aus. Der Reiseagent könnte ein Zimmer buchen, eine Bestätigung senden oder eine Reservierung stornieren.

![Was sind KI-Agenten?](../../../translated_images/de/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Large Language Models** — Agenten gab es bereits vor LLMs, aber LLMs machen moderne Agenten so leistungsfähig. Sie können natürliche Sprache verstehen, den Kontext berücksichtigen und eine vage Anfrage eines Nutzers in einen konkreten Handlungsplan umsetzen.

- **Aktionen ausführen** — Ohne ein Agentensystem erzeugt ein LLM lediglich Text. Innerhalb eines Agentensystems kann das LLM tatsächlich Schritte *ausführen* — eine Datenbank durchsuchen, eine API aufrufen oder eine Nachricht senden.

- **Zugriff auf Werkzeuge** — Welche Werkzeuge der Agent verwenden kann, hängt davon ab, (1) in welcher Umgebung er ausgeführt wird und (2) welche Werkzeuge der Entwickler ihm zur Verfügung gestellt hat. Ein Reiseagent kann möglicherweise Flüge suchen, aber keine Kundendatensätze bearbeiten — entscheidend ist, was du einrichtest.

- **Speicher + Wissen** — Agenten können über ein Kurzzeitgedächtnis (die aktuelle Unterhaltung) und ein Langzeitgedächtnis (eine Kundendatenbank, frühere Interaktionen) verfügen. Der Reiseagent könnte sich „merken“, dass du Fensterplätze bevorzugst.

---

### Die verschiedenen Arten von KI-Agenten

Nicht alle Agenten sind gleich aufgebaut. Hier ist eine Übersicht über die wichtigsten Arten am Beispiel eines Reisebuchungsagenten:

| **Agententyp** | **Was er tut** | **Beispiel für einen Reiseagenten** |
|---|---|---|
| **Einfache Reflexagenten** | Befolgen fest programmierte Regeln — ohne Gedächtnis und ohne Planung. | Erhält eine Beschwerde per E-Mail → leitet sie an den Kundendienst weiter. Mehr nicht. |
| **Modellbasierte Reflexagenten** | Führen ein internes Modell der Welt und aktualisieren es, wenn sich Dinge ändern. | Verfolgt historische Flugpreise und markiert Strecken, die plötzlich teuer sind. |
| **Zielbasierte Agenten** | Haben ein Ziel vor Augen und finden Schritt für Schritt heraus, wie sie es erreichen. | Bucht eine komplette Reise (Flüge, Mietwagen, Hotel) von deinem aktuellen Standort aus, damit du dein Ziel erreichst. |
| **Nutzenbasierte Agenten** | Finden nicht einfach *eine* Lösung, sondern die *beste*, indem sie verschiedene Abwägungen berücksichtigen. | Wägen Kosten und Komfort gegeneinander ab, um die Reise zu finden, die deinen Präferenzen am besten entspricht. |
| **Lernende Agenten** | Werden mit der Zeit besser, indem sie aus Feedback lernen. | Passen zukünftige Buchungsempfehlungen anhand der Ergebnisse von Umfragen nach der Reise an. |
| **Hierarchische Agenten** | Ein übergeordneter Agent zerlegt die Arbeit in Teilaufgaben und delegiert sie an untergeordnete Agenten. | Eine Anfrage zur Stornierung einer Reise wird aufgeteilt in: Flug stornieren, Hotel stornieren, Mietwagen stornieren — jeweils durch einen Unteragenten bearbeitet. |
| **Multi-Agenten-Systeme (MAS)** | Mehrere unabhängige Agenten arbeiten zusammen (oder konkurrieren miteinander). | Zusammenarbeit: Separate Agenten kümmern sich um Hotels, Flüge und Unterhaltung. Wettbewerb: Mehrere Agenten konkurrieren darum, Hotelzimmer zum besten Preis zu buchen. |

Microsoft-Plattformen klassifizieren Agenten auch danach, wer die Orchestrierung übernimmt — also die Logik, die entscheidet, welcher Schritt als Nächstes erfolgt. Diese Plattformoptionen sind unabhängig von den oben genannten, verhaltensbasierten Typen: Dein Reiseassistent könnte die Orchestrierung von Microsoft oder deinen eigenen Code verwenden. Vergleiche die Optionen unter [Microsoft-Agententypen auf einen Blick in Lektion 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Wann KI-Agenten eingesetzt werden sollten

Nur weil du einen KI-Agenten einsetzen *kannst*, heißt das nicht, dass du es immer *solltest*. In den folgenden Situationen spielen Agenten ihre Stärken besonders aus:

![Wann KI-Agenten einsetzen?](../../../translated_images/de/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Offene Probleme** — Wenn sich die Lösungsschritte nicht im Voraus programmieren lassen. Das LLM muss den Lösungsweg dynamisch bestimmen.
- **Mehrstufige Prozesse** — Aufgaben, bei denen über mehrere Interaktionen hinweg Werkzeuge verwendet werden müssen, statt nur eine einzelne Abfrage oder Generierung durchzuführen.
- **Verbesserung im Laufe der Zeit** — Wenn das System auf Grundlage von Nutzerfeedback oder Umweltsignalen intelligenter werden soll.

In der Lektion **Vertrauenswürdige KI-Agenten entwickeln** später im Kurs gehen wir genauer darauf ein, wann (und wann *nicht*) KI-Agenten eingesetzt werden sollten.

---

## Grundlagen agentischer Lösungen

### Agentenentwicklung

Als Erstes legst du bei der Entwicklung eines Agenten fest, *was er tun kann* — seine Werkzeuge, Aktionen und Verhaltensweisen.

In diesem Kurs verwenden wir den **Microsoft Foundry Agent Service** als unsere Hauptplattform. Er unterstützt:

- Modelle von Anbietern wie OpenAI, Mistral und Meta (Llama)
- Lizenzierte Daten von Anbietern wie Tripadvisor
- Standardisierte OpenAPI-3.0-Werkzeugdefinitionen

### Agentische Muster

Du kommunizierst mit LLMs über Prompts. Bei Agenten kannst du nicht immer jeden Prompt manuell formulieren — der Agent muss über viele Schritte hinweg Aktionen ausführen. Hier kommen **agentische Muster** ins Spiel. Es sind wiederverwendbare Strategien, um LLMs skalierbarer und zuverlässiger zu prompten und zu orchestrieren.

Dieser Kurs ist um die gängigsten und nützlichsten agentischen Muster herum aufgebaut.

### Agentische Frameworks

Agentische Frameworks bieten Entwicklern vorgefertigte Vorlagen, Werkzeuge und Infrastruktur für die Entwicklung von Agenten. Damit lassen sich folgende Aufgaben leichter erledigen:

- Werkzeuge und Funktionen einbinden
- Beobachten, was der Agent tut (und Fehler beheben, wenn etwas schiefgeht)
- Mit mehreren Agenten zusammenarbeiten

In diesem Kurs konzentrieren wir uns auf das **Microsoft Agent Framework (MAF)**, um produktionsreife Agenten zu entwickeln.

---

## Codebeispiele

Bevor du das Python-Notebook ausführst, schließe die [Kurseinrichtung und Anmeldeprüfungen](../00-course-setup/README.md#verify-your-setup) ab. Ein persönliches Microsoft-Konto mit Zugriff auf das Foundry-Projekt genügt.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Fragen?

Tritt dem [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) bei, um dich mit anderen Lernenden auszutauschen, an Sprechstunden teilzunehmen und Antworten auf deine Fragen zu KI-Agenten von der Community zu erhalten.


---

## Smoke-Test dieses Agenten (optional)

Sobald du in [Lektion 16](../16-deploying-scalable-agents/README.md) gelernt hast, Agenten bereitzustellen, kannst du für das `TravelAgent` dieser Lektion eine schnelle Zustandsprüfung nach der Bereitstellung mit dem vorgefertigten Katalog [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) hinzufügen. Unter [`tests/README.md`](../tests/README.md) erfährst du, wie du sie ausführst.

---

## Vorherige Lektion

[Kurseinrichtung](../00-course-setup/README.md)

## Nächste Lektion

[Agentische Frameworks erkunden](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->