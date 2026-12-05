[![Einführung in KI-Agenten](../../../translated_images/de/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Klicke auf das obige Bild, um das Video zu dieser Lektion anzusehen)_

# Einführung in KI-Agenten und Anwendungsfälle von Agenten

Willkommen im Kurs **KI-Agenten für Einsteiger**! Dieser Kurs vermittelt dir das grundlegende Wissen – und echten funktionierenden Code –, um KI-Agenten von Grund auf zu entwickeln.

Komm und sag Hallo in der <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord Community</a> – sie ist voller Lernender und KI-Entwickler, die gerne Fragen beantworten.

Bevor wir mit dem Bauen beginnen, stellen wir sicher, dass wir tatsächlich verstehen, was ein KI-Agent *ist* und wann es sinnvoll ist, einen zu verwenden.

---

## Einführung

Diese Lektion behandelt:

- Was KI-Agenten sind und welche verschiedenen Typen es gibt
- Für welche Arten von Aufgaben KI-Agenten am besten geeignet sind
- Die Kernbausteine, die du beim Entwerfen einer agentenbasierten Lösung verwenden wirst

## Lernziele

Am Ende dieser Lektion solltest du:

- Erklären können, was ein KI-Agent ist und wie er sich von einer normalen KI-Lösung unterscheidet
- Wissen, wann man einen KI-Agenten einsetzen sollte (und wann nicht)
- Ein einfaches Design für eine agentenbasierte Lösung für ein reales Problem skizzieren können

---

## Definition von KI-Agenten und Arten von KI-Agenten

### Was sind KI-Agenten?

Hier ist eine einfache Denkweise dazu:

> **KI-Agenten sind Systeme, die es großen Sprachmodellen (LLMs) ermöglichen, tatsächlich *Dinge zu tun* – indem sie ihnen Werkzeuge und Wissen geben, um in der Welt zu handeln, nicht nur auf Eingaben zu reagieren.**

Lass uns das etwas aufschlüsseln:

- **System** — Ein KI-Agent ist nicht nur eine Sache. Es ist eine Sammlung von Teilen, die zusammenarbeiten. Im Kern hat jeder Agent drei Komponenten:
  - **Umgebung** — Der Raum, in dem der Agent arbeitet. Für einen Reisebuchungsagenten wäre das die Buchungsplattform selbst.
  - **Sensoren** — Wie der Agent den aktuellen Zustand seiner Umgebung erfasst. Unser Reiseagent könnte z.B. die Verfügbarkeit von Hotels oder Flugpreise prüfen.
  - **Aktuatoren** — Wie der Agent handelt. Der Reiseagent könnte ein Zimmer buchen, eine Bestätigung senden oder eine Reservierung stornieren.

![Was sind KI-Agenten?](../../../translated_images/de/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Große Sprachmodelle** — Agenten gab es schon vor LLMs, aber LLMs machen moderne Agenten so mächtig. Sie können natürliche Sprache verstehen, Kontext erfassen und eine vage Benutzeranfrage in einen konkreten Handlungsplan umwandeln.

- **Handlungen ausführen** — Ohne ein Agentensystem generiert ein LLM nur Text. Innerhalb eines Agentensystems kann das LLM tatsächlich Schritte ausführen – eine Datenbank durchsuchen, eine API aufrufen, eine Nachricht senden.

- **Zugriff auf Werkzeuge** — Welche Werkzeuge der Agent nutzen kann, hängt von (1) der Umgebung, in der er läuft, und (2) davon ab, was der Entwickler ihm zur Verfügung stellt. Ein Reiseagent könnte Flüge suchen, aber keine Kundendaten bearbeiten – es kommt darauf an, was eingebunden ist.

- **Gedächtnis + Wissen** — Agenten können Kurzzeitgedächtnis (das aktuelle Gespräch) und Langzeitgedächtnis (eine Kundendatenbank, frühere Interaktionen) haben. Der Reiseagent könnte „merken“, dass du Fensterplätze bevorzugst.

---

### Die verschiedenen Arten von KI-Agenten

Nicht alle Agenten sind gleich gebaut. Hier eine Übersicht der Haupttypen, mit einem Reisebuchungsagenten als Beispiel:

| **Agententyp** | **Was er tut** | **Beispiel Reiseagent** |
|---|---|---|
| **Einfache Reflexagenten** | Folgen fest kodierten Regeln – kein Gedächtnis, keine Planung. | Sieht eine Beschwerde-E-Mail → leitet sie an den Kundenservice weiter. Das war's. |
| **Modellbasierte Reflexagenten** | Führt ein inneres Modell der Welt und aktualisiert es bei Veränderungen. | Verfolgt historische Flugpreise und markiert Routen, die plötzlich teuer sind. |
| **Zielorientierte Agenten** | Hat ein Ziel und findet Schritt für Schritt heraus, wie es erreicht wird. | Bucht eine komplette Reise (Flüge, Auto, Hotel) von deinem aktuellen Standort bis zum Ziel. |
| **Nutzenbasierte Agenten** | Findet nicht nur *eine* Lösung, sondern die *beste* unter Abwägung von Kompromissen. | Balanciert Kosten und Bequemlichkeit, um die Reise zu finden, die dir am besten passt. |
| **Lernende Agenten** | Verbessert sich über die Zeit durch lernbasiertes Feedback. | Passt zukünftige Buchungsempfehlungen basierend auf Umfrageergebnissen nach der Reise an. |
| **Hierarchische Agenten** | Ein übergeordneter Agent teilt die Arbeit in Unteraufgaben auf und delegiert an untergeordnete Agenten. | Eine „Reise stornieren“-Anfrage wird in: Flug stornieren, Hotel stornieren, Mietwagen stornieren aufgeteilt – jeder Teil von einem Unteragenten erledigt. |
| **Multi-Agenten-Systeme (MAS)** | Mehrere unabhängige Agenten arbeiten zusammen (oder konkurrieren). | Kooperativ: Getrennte Agenten verwalten Hotels, Flüge und Unterhaltung. Konkurren: Mehrere Agenten konkurrieren, um Hotelzimmer zum besten Preis zu füllen. |

Microsoft-Plattformen klassifizieren Agenten auch danach, wer die Orchestrierung übernimmt – die Logik, die entscheidet, welcher Schritt als nächstes passiert. Diese Plattformentscheidungen sind getrennt von den verhaltensbasierten Typen oben: Dein Reiseassistent könnte Microsofts Orchestrierung oder deinen eigenen Code verwenden. Vergleiche die Optionen in [Microsoft agent types at a glance in Lesson 02](../../../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Wann KI-Agenten verwenden

Nur weil du *kannst* einen KI-Agenten einsetzen, heißt das nicht, dass du es immer *solltest*. Hier sind Situationen, in denen Agenten wirklich glänzen:

![Wann KI-Agenten verwenden?](../../../translated_images/de/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Offene Probleme** — Wenn die Lösungswege nicht vorprogrammiert werden können. Das LLM muss den Pfad dynamisch finden.
- **Mehrschrittige Prozesse** — Aufgaben, die über mehrere Schritte Werkzeuge nutzen, nicht nur eine einzelne Abfrage oder Generierung.
- **Verbesserung über die Zeit** — Wenn das System durch Nutzerfeedback oder Umweltsignale intelligenter werden soll.

Wir gehen später im Kurs in der Lektion **Vertrauenswürdige KI-Agenten bauen** genauer darauf ein, wann (und wann *nicht*) Agenten sinnvoll sind.

---

## Grundlagen agentenbasierter Lösungen

### Agentenentwicklung

Das Erste, was du beim Bauen eines Agenten tust, ist zu definieren, *was er tun kann* — seine Werkzeuge, Aktionen und Verhaltensweisen.

In diesem Kurs verwenden wir den **Microsoft Foundry Agent Service** als Hauptplattform. Er unterstützt:

- Modelle von Anbietern wie OpenAI, Mistral und Meta (Llama)
- Lizenzierte Daten von Anbietern wie Tripadvisor
- Standardisierte OpenAPI 3.0 Werkzeugdefinitionen

### Agentenmuster

Du kommunizierst mit LLMs über Prompts. Bei Agenten kannst du nicht jeden Prompt manuell handcraften — der Agent muss über viele Schritte Aktionen ausführen. Hier kommen **Agentenmuster** ins Spiel. Das sind wiederverwendbare Strategien, um LLMs skalierbar und zuverlässig anzusteuern und zu orchestrieren.

Dieser Kurs ist um die häufigsten und nützlichsten Agentenmuster herum aufgebaut.

### Agenten-Frameworks

Agenten-Frameworks bieten Entwicklern fertige Vorlagen, Werkzeuge und Infrastruktur für den Agentenbau. Sie erleichtern:

- Das Verbinden von Werkzeugen und Fähigkeiten
- Das Beobachten dessen, was der Agent tut (und das Debuggen bei Fehlern)
- Die Zusammenarbeit mehrerer Agenten

In diesem Kurs fokussieren wir uns auf das **Microsoft Agent Framework (MAF)** zum Entwickeln von produktionsreifen Agenten.

---

## Codebeispiele

Bereit, es in Aktion zu sehen? Hier sind die Codebeispiele zu dieser Lektion:

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Hast du Fragen?

Tritt dem [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) bei, um dich mit anderen Lernenden zu vernetzen, an Sprechstunden teilzunehmen und Antworten auf deine Fragen zu KI-Agenten von der Community zu erhalten.


---

## Schneller Funktionstest dieses Agenten (optional)

Sobald du gelernt hast, Agenten in [Lektion 16](../16-deploying-scalable-agents/README.md) bereitzustellen, kannst du für die `TravelAgent` dieser Lektion einen schnellen Gesundheitscheck nach der Bereitstellung mit dem fertigen Katalog [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) hinzufügen. Siehe [`tests/README.md`](../tests/README.md) für wie man ihn ausführt.

---

## Vorherige Lektion

[Kurs-Einrichtung](../00-course-setup/README.md)

## Nächste Lektion

[Agenten-Frameworks erkunden](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->