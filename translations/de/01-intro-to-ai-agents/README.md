[![Einführung in KI-Agenten](../../../translated_images/de/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Klicke auf das Bild oben, um das Video zu dieser Lektion anzusehen)_

# Einführung in KI-Agenten und Anwendungsfälle für Agenten

Willkommen beim **AI Agents for Beginners** Kurs! Dieser Kurs vermittelt dir die grundlegenden Kenntnisse – und den funktionierenden Code –, mit denen du von Grund auf KI-Agenten entwickeln kannst.

Sag Hallo in der <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord Community</a> – dort gibt es viele Lernende und KI-Entwickler, die gerne Fragen beantworten.

Bevor wir mit dem Entwickeln beginnen, sollten wir sicherstellen, dass wir wirklich verstehen, was ein KI-Agent *ist* und wann es sinnvoll ist, einen einzusetzen.

---

## Einführung

In dieser Lektion geht es um Folgendes:

- Was KI-Agenten sind und welche verschiedenen Arten es gibt
- Für welche Arten von Aufgaben sich KI-Agenten am besten eignen
- Die grundlegenden Bausteine, die du beim Entwerfen einer agentischen Lösung verwendest

## Lernziele

Am Ende dieser Lektion solltest du Folgendes können:

- Erklären, was ein KI-Agent ist und worin er sich von einer herkömmlichen KI-Lösung unterscheidet
- Wissen, wann du einen KI-Agenten einsetzen solltest (und wann nicht)
- Einen grundlegenden Entwurf für eine agentische Lösung für ein reales Problem skizzieren

---

## Definition von KI-Agenten und Arten von KI-Agenten

### Was sind KI-Agenten?

Eine einfache Möglichkeit, es sich vorzustellen:

> **KI-Agenten sind Systeme, mit denen große Sprachmodelle (LLMs) tatsächlich *Dinge tun* können – indem man ihnen Werkzeuge und Wissen gibt, um in der Welt zu handeln, statt nur auf Prompts zu antworten.**

Schauen wir uns das genauer an:

- **System** – Ein KI-Agent ist nicht nur eine einzelne Sache. Er besteht aus mehreren Teilen, die zusammenarbeiten. Jeder Agent hat im Kern drei Bestandteile:
  - **Umgebung** – Der Bereich, in dem der Agent arbeitet. Bei einem Reisebuchungsagenten wäre das die Buchungsplattform selbst.
  - **Sensoren** – Damit erfasst der Agent den aktuellen Zustand seiner Umgebung. Unser Reiseagent könnte die Verfügbarkeit von Hotels oder Flugpreise prüfen.
  - **Aktoren** – Damit führt der Agent Aktionen aus. Der Reiseagent könnte ein Zimmer buchen, eine Bestätigung senden oder eine Reservierung stornieren.

![Was sind KI-Agenten?](../../../translated_images/de/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Große Sprachmodelle** – Agenten gab es schon vor LLMs, aber LLMs machen moderne Agenten so leistungsfähig. Sie können natürliche Sprache verstehen, den Kontext berücksichtigen und eine vage Anfrage eines Nutzers in einen konkreten Aktionsplan umwandeln.

- **Aktionen ausführen** – Ohne ein Agentensystem erzeugt ein LLM nur Text. In einem Agentensystem kann das LLM tatsächlich *Schritte ausführen* – etwa eine Datenbank durchsuchen, eine API aufrufen oder eine Nachricht senden.

- **Zugriff auf Werkzeuge** – Welche Werkzeuge der Agent verwenden kann, hängt davon ab, (1) in welcher Umgebung er ausgeführt wird und (2) welche Werkzeuge der Entwickler ihm zur Verfügung gestellt hat. Ein Reiseagent kann vielleicht Flüge suchen, aber keine Kundendatensätze bearbeiten – es kommt ganz darauf an, was du einrichtest.

- **Gedächtnis und Wissen** – Agenten können über ein Kurzzeitgedächtnis verfügen (für die aktuelle Unterhaltung) und ein Langzeitgedächtnis (etwa eine Kundendatenbank oder frühere Interaktionen). Der Reiseagent könnte sich beispielsweise „merken“, dass du Fensterplätze bevorzugst.

---

### Die verschiedenen Arten von KI-Agenten

Nicht alle Agenten sind gleich aufgebaut. Hier ein Überblick über die wichtigsten Arten anhand eines Reisebuchungsagenten als durchgängiges Beispiel:

| **Agententyp** | **Was er tut** | **Beispiel für einen Reiseagenten** |
|---|---|---|
| **Einfache Reflexagenten** | Befolgen fest programmierte Regeln – kein Gedächtnis, keine Planung. | Sieht eine Beschwerde-E-Mail → leitet sie an den Kundenservice weiter. Das war’s. |
| **Modellbasierte Reflexagenten** | Behalten ein internes Modell der Welt bei und aktualisieren es, wenn sich etwas ändert. | Verfolgt historische Flugpreise und weist auf Strecken hin, die plötzlich teuer sind. |
| **Zielbasierte Agenten** | Haben ein Ziel vor Augen und ermitteln Schritt für Schritt, wie sie es erreichen. | Bucht eine komplette Reise (mit Flügen, Mietwagen und Hotel) ausgehend von deinem aktuellen Standort, damit du dein Reiseziel erreichst. |
| **Nutzenbasierte Agenten** | Finden nicht einfach *eine* Lösung, sondern die *beste* Lösung, indem sie verschiedene Vor- und Nachteile abwägen. | Wägt Kosten und Komfort gegeneinander ab, um die Reise zu finden, die deinen Vorlieben am besten entspricht. |
| **Lernende Agenten** | Werden mit der Zeit besser, indem sie aus Feedback lernen. | Passen künftige Buchungsempfehlungen anhand der Ergebnisse von Umfragen nach der Reise an. |
| **Hierarchische Agenten** | Ein übergeordneter Agent zerlegt die Arbeit in Teilaufgaben und delegiert sie an untergeordnete Agenten. | Eine Anfrage wie „Reise stornieren“ wird aufgeteilt in Flug stornieren, Hotel stornieren und Mietwagen stornieren – jede Aufgabe wird von einem Unteragenten bearbeitet. |
| **Multi-Agenten-Systeme (MAS)** | Mehrere unabhängige Agenten arbeiten zusammen (oder konkurrieren miteinander). | Zusammenarbeit: Separate Agenten kümmern sich um Hotels, Flüge und Unterhaltung. Wettbewerb: Mehrere Agenten konkurrieren darum, Hotelzimmer zum besten Preis zu buchen. |

Microsoft-Plattformen unterscheiden Agenten außerdem danach, wer die Orchestrierung ausführt – also die Logik, die entscheidet, welcher Schritt als Nächstes erfolgt. Diese Plattformoptionen sind unabhängig von den oben genannten verhaltensbasierten Typen: Dein Reiseassistent könnte die Orchestrierung von Microsoft oder deinen eigenen Code verwenden. Vergleiche die Optionen unter [Microsoft-Agententypen auf einen Blick in Lektion 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Wann sollte man KI-Agenten einsetzen?

Nur weil du *einen KI-Agenten einsetzen* kannst, heißt das nicht, dass du es immer *solltest*. In diesen Situationen spielen Agenten ihre Stärken besonders aus:

![Wann sollte man KI-Agenten einsetzen?](../../../translated_images/de/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Offene Probleme** – Wenn sich die Lösungsschritte nicht im Voraus programmieren lassen. Das LLM muss den Lösungsweg dynamisch ermitteln.
- **Mehrstufige Prozesse** – Aufgaben, bei denen über mehrere Schritte hinweg Werkzeuge eingesetzt werden müssen und nicht nur eine einzelne Abfrage oder Generierung erforderlich ist.
- **Kontinuierliche Verbesserung** – Wenn das System anhand von Nutzerfeedback oder Umweltsignalen intelligenter werden soll.

Wir gehen später im Kurs genauer darauf ein, wann (und wann *nicht*) KI-Agenten eingesetzt werden sollten – in der Lektion **Vertrauenswürdige KI-Agenten entwickeln** .

---

## Grundlagen agentischer Lösungen

### Agentenentwicklung

Als Erstes legst du beim Entwickeln eines Agenten fest, *was er tun kann* – seine Werkzeuge, Aktionen und Verhaltensweisen.

In diesem Kurs verwenden wir den **Microsoft Foundry Agent Service** als unsere Hauptplattform. Sie unterstützt:

- Modelle von Anbietern wie OpenAI, Mistral und Meta (Llama)
- lizenzierte Daten von Anbietern wie Tripadvisor
- standardisierte OpenAPI-3.0-Werkzeugdefinitionen

### Agentische Muster

Du kommunizierst über Prompts mit LLMs. Bei Agenten kannst du nicht immer jeden Prompt manuell formulieren – der Agent muss über viele Schritte hinweg Aktionen ausführen. Hier kommen **agentische Muster** ins Spiel. Dabei handelt es sich um wiederverwendbare Strategien, mit denen LLMs skalierbarer und zuverlässiger angesteuert und orchestriert werden können.

Dieser Kurs ist nach den gängigsten und nützlichsten agentischen Mustern aufgebaut.

### Agentische Frameworks

Agentische Frameworks bieten Entwicklern fertige Vorlagen, Werkzeuge und Infrastruktur für die Entwicklung von Agenten. Damit lassen sich folgende Aufgaben einfacher erledigen:

- Werkzeuge und Funktionen einbinden
- Beobachten, was der Agent tut (und Fehler beheben, wenn etwas schiefgeht)
- Mit mehreren Agenten zusammenarbeiten

In diesem Kurs konzentrieren wir uns auf das **Microsoft Agent Framework (MAF)** für die Entwicklung produktionsreifer Agenten.

---

## Codebeispiele

Bevor du das Python-Notebook ausführst, erledige die [Kurseinrichtung und die Anmeldungsprüfungen](../00-course-setup/README.md#verify-your-setup). Ein persönliches Microsoft-Konto mit Zugriff auf das Foundry-Projekt ist ausreichend.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Fragen?

Tritt dem [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) bei, um dich mit anderen Lernenden auszutauschen, an Sprechstunden teilzunehmen und Antworten auf deine Fragen zu KI-Agenten von der Community zu erhalten.


---

## Diesen Agenten im Schnelltest überprüfen (Optional)

Sobald du gelernt hast, Agenten bereitzustellen – in [Lektion 16](../16-deploying-scalable-agents/README.md), kannst du für die Lektion eine schnelle Zustandsprüfung nach der Bereitstellung hinzufügen: `TravelAgent` mit dem vorgefertigten Katalog [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Weitere Informationen findest du unter [`tests/README.md`](../tests/README.md) , um zu erfahren, wie du ihn ausführst.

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