[![Multi-Agenten-Design](../../../translated_images/de/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Klicken Sie auf das Bild oben, um das Video zu dieser Lektion anzusehen)_

# Multi-Agenten-Entwurfsmuster

Sobald Sie mit der Arbeit an einem Projekt beginnen, an dem mehrere Agenten beteiligt sind, müssen Sie das Multi-Agenten-Entwurfsmuster berücksichtigen. Es ist jedoch möglicherweise nicht sofort klar, wann Sie zu mehreren Agenten wechseln sollten und welche Vorteile das bietet.

## Einführung

Das [Multi-Agenten-Notebook](./code_samples/08-python-agent-framework.ipynb) verwendet eine Foundry-Bereitstellung für alle Agenten. Schließen Sie die [Kurseinrichtung](../00-course-setup/README.md#verify-your-setup) ab; für dieses Notebook ist keine Bing-Verbindung erforderlich.

In dieser Lektion möchten wir die folgenden Fragen beantworten:

- In welchen Szenarien sind mehrere Agenten sinnvoll?
- Welche Vorteile hat der Einsatz mehrerer Agenten gegenüber einem einzelnen Agenten, der mehrere Aufgaben erledigt?
- Aus welchen Bausteinen besteht die Implementierung des Multi-Agenten-Entwurfsmusters?
- Wie können wir nachvollziehen, wie die mehreren Agenten miteinander interagieren?

## Lernziele

Nach dieser Lektion sollten Sie Folgendes können:

- Szenarien erkennen, in denen mehrere Agenten sinnvoll sind
- Die Vorteile des Einsatzes mehrerer Agenten gegenüber einem einzelnen Agenten erkennen.
- Die Bausteine der Implementierung des Multi-Agenten-Entwurfsmusters verstehen.

Was ist der größere Zusammenhang?

*Multi-Agenten-Systeme sind ein Entwurfsmuster, bei dem mehrere Agenten zusammenarbeiten, um ein gemeinsames Ziel zu erreichen*.

Dieses Muster wird in vielen Bereichen eingesetzt, darunter Robotik, autonome Systeme und verteiltes Rechnen.

## Szenarien, in denen mehrere Agenten sinnvoll sind

In welchen Szenarien ist der Einsatz mehrerer Agenten also sinnvoll? Es gibt viele Szenarien, in denen der Einsatz mehrerer Agenten von Vorteil ist, insbesondere in den folgenden Fällen:

- **Große Arbeitslasten**: Große Arbeitslasten können in kleinere Aufgaben unterteilt und verschiedenen Agenten zugewiesen werden. So ist eine parallele Verarbeitung und ein schnellerer Abschluss möglich. Ein Beispiel dafür ist eine umfangreiche Datenverarbeitungsaufgabe.
- **Komplexe Aufgaben**: Komplexe Aufgaben können, ähnlich wie große Arbeitslasten, in kleinere Teilaufgaben unterteilt und verschiedenen Agenten zugewiesen werden, die sich jeweils auf einen bestimmten Aspekt der Aufgabe spezialisieren. Ein gutes Beispiel hierfür sind autonome Fahrzeuge, bei denen verschiedene Agenten Navigation, Hinderniserkennung und Kommunikation mit anderen Fahrzeugen übernehmen.
- **Vielfältiges Fachwissen**: Verschiedene Agenten können über unterschiedliches Fachwissen verfügen und dadurch verschiedene Aspekte einer Aufgabe effektiver bearbeiten als ein einzelner Agent. Ein gutes Beispiel hierfür ist das Gesundheitswesen, in dem Agenten Diagnosen, Behandlungspläne und die Patientenüberwachung übernehmen können.

## Vorteile mehrerer Agenten gegenüber einem einzelnen Agenten

Ein System mit einem einzelnen Agenten kann bei einfachen Aufgaben gut funktionieren, aber bei komplexeren Aufgaben bietet der Einsatz mehrerer Agenten einige Vorteile:

- **Spezialisierung**: Jeder Agent kann auf eine bestimmte Aufgabe spezialisiert sein. Fehlt einem einzelnen Agenten die Spezialisierung, kann er zwar alles erledigen, aber bei einer komplexen Aufgabe möglicherweise nicht wissen, was zu tun ist. So kann er beispielsweise eine Aufgabe übernehmen, für die er nicht am besten geeignet ist.
- **Skalierbarkeit**: Systeme lassen sich leichter skalieren, indem man weitere Agenten hinzufügt, anstatt einen einzelnen Agenten zu überlasten.
- **Fehlertoleranz**: Wenn ein Agent ausfällt, können die anderen weiterhin arbeiten und so die Zuverlässigkeit des Systems sicherstellen.

Nehmen wir als Beispiel die Buchung einer Reise für einen Benutzer. Ein System mit einem einzelnen Agenten müsste alle Aspekte des Buchungsprozesses abdecken, von der Suche nach Flügen bis zur Buchung von Hotels und Mietwagen. Dafür müsste der einzelne Agent über Werkzeuge zur Bearbeitung all dieser Aufgaben verfügen. Dies könnte zu einem komplexen, monolithischen System führen, das schwer zu warten und zu skalieren ist. Ein Multi-Agenten-System könnte dagegen verschiedene Agenten umfassen, die auf die Suche nach Flügen, die Buchung von Hotels und die Buchung von Mietwagen spezialisiert sind. Dadurch wäre das System modularer, leichter zu warten und skalierbar.

Vergleichen Sie dies mit einem Reisebüro, das als kleiner Familienbetrieb geführt wird, und einem Reisebüro, das als Franchiseunternehmen betrieben wird. Im kleinen Familienbetrieb würde ein einzelner Agent alle Aspekte des Buchungsprozesses übernehmen, während im Franchiseunternehmen verschiedene Agenten unterschiedliche Aspekte des Buchungsprozesses bearbeiten würden.

## Bausteine der Implementierung des Multi-Agenten-Entwurfsmusters

Bevor Sie das Multi-Agenten-Entwurfsmuster implementieren können, müssen Sie die Bausteine verstehen, aus denen das Muster besteht.

Konkretisieren wir das anhand des Beispiels, bei dem eine Reise für einen Benutzer gebucht wird. In diesem Fall gehören folgende Bausteine dazu:

- **Agentenkommunikation**: Die Agenten für die Suche nach Flügen, die Buchung von Hotels und die Buchung von Mietwagen müssen kommunizieren und Informationen über die Präferenzen und Einschränkungen des Benutzers austauschen. Sie müssen die Protokolle und Methoden für diese Kommunikation festlegen. Konkret bedeutet dies, dass der Agent für die Flugsuche mit dem Agenten für die Hotelbuchung kommunizieren muss, um sicherzustellen, dass das Hotel für dieselben Daten wie der Flug gebucht wird. Das bedeutet, dass die Agenten Informationen über die Reisedaten des Benutzers austauschen müssen. Sie müssen also festlegen, *welche Agenten Informationen austauschen und wie sie diese austauschen*.
- **Koordinierungsmechanismen**: Die Agenten müssen ihre Aktionen koordinieren, um sicherzustellen, dass die Präferenzen und Einschränkungen des Benutzers berücksichtigt werden. Eine Präferenz des Benutzers könnte sein, dass er ein Hotel in Flughafennähe möchte, während eine Einschränkung sein könnte, dass Mietwagen nur am Flughafen verfügbar sind. Das bedeutet, dass der Agent für die Hotelbuchung sich mit dem Agenten für die Mietwagenbuchung abstimmen muss, damit die Präferenzen und Einschränkungen des Benutzers berücksichtigt werden. Sie müssen also festlegen, *wie die Agenten ihre Aktionen koordinieren*.
- **Agentenarchitektur**: Die Agenten benötigen eine interne Struktur, die ihnen ermöglicht, Entscheidungen zu treffen und aus ihren Interaktionen mit dem Benutzer zu lernen. Das bedeutet, dass der Agent für die Flugsuche eine interne Struktur benötigt, um zu entscheiden, welche Flüge dem Benutzer empfohlen werden. Sie müssen also festlegen, *wie die Agenten Entscheidungen treffen und aus ihren Interaktionen mit dem Benutzer lernen*. Ein Beispiel dafür, wie ein Agent lernt und sich verbessert, wäre der Einsatz eines maschinellen Lernmodells durch den Agenten für die Flugsuche, um dem Benutzer anhand seiner bisherigen Präferenzen Flüge zu empfehlen.
- **Einblick in die Interaktionen mehrerer Agenten**: Sie müssen nachvollziehen können, wie die mehreren Agenten miteinander interagieren. Dazu benötigen Sie Werkzeuge und Techniken, mit denen sich die Aktivitäten und Interaktionen der Agenten verfolgen lassen. Dies kann in Form von Protokollierungs- und Überwachungswerkzeugen, Visualisierungswerkzeugen und Leistungskennzahlen geschehen.
- **Multi-Agenten-Muster**: Für die Implementierung von Multi-Agenten-Systemen gibt es verschiedene Muster, etwa zentralisierte, dezentralisierte und hybride Architekturen. Sie müssen das Muster auswählen, das am besten zu Ihrem Anwendungsfall passt.
- **Einbindung von Menschen**: In den meisten Fällen ist ein Mensch in den Prozess eingebunden. Sie müssen den Agenten mitteilen, wann sie menschliches Eingreifen anfordern sollen. Dies kann beispielsweise der Fall sein, wenn ein Benutzer ein bestimmtes Hotel oder einen bestimmten Flug anfordert, das bzw. den die Agenten nicht empfohlen haben, oder wenn vor der Buchung eines Flugs oder Hotels eine Bestätigung erforderlich ist.

## Einblick in die Interaktionen mehrerer Agenten

Es ist wichtig, nachvollziehen zu können, wie die mehreren Agenten miteinander interagieren. Dieser Einblick ist entscheidend für das Debugging, die Optimierung und die Sicherstellung der Wirksamkeit des Gesamtsystems. Dafür benötigen Sie Werkzeuge und Techniken, mit denen sich die Aktivitäten und Interaktionen der Agenten verfolgen lassen. Dies kann in Form von Protokollierungs- und Überwachungswerkzeugen, Visualisierungswerkzeugen und Leistungskennzahlen geschehen.

Wenn beispielsweise eine Reise für einen Benutzer gebucht wird, könnten Sie ein Dashboard verwenden, das den Status jedes Agenten, die Präferenzen und Einschränkungen des Benutzers sowie die Interaktionen zwischen den Agenten anzeigt. Dieses Dashboard könnte die Reisedaten des Benutzers, die vom Flugagenten empfohlenen Flüge, die vom Hotelagenten empfohlenen Hotels und die vom Mietwagenagenten empfohlenen Mietwagen anzeigen. So erhalten Sie einen klaren Überblick darüber, wie die Agenten miteinander interagieren und ob die Präferenzen und Einschränkungen des Benutzers berücksichtigt werden.

Sehen wir uns jeden dieser Aspekte genauer an.

- **Protokollierungs- und Überwachungswerkzeuge**: Für jede von einem Agenten ausgeführte Aktion sollte eine Protokollierung erfolgen. Ein Protokolleintrag könnte Informationen über den Agenten, der die Aktion ausgeführt hat, die ausgeführte Aktion, den Zeitpunkt der Ausführung und das Ergebnis enthalten. Diese Informationen können dann zum Debugging, zur Optimierung und für weitere Zwecke verwendet werden.

- **Visualisierungswerkzeuge**: Visualisierungswerkzeuge können helfen, die Interaktionen zwischen Agenten auf anschaulichere Weise darzustellen. Beispielsweise könnten Sie ein Diagramm verwenden, das den Informationsfluss zwischen Agenten zeigt. So lassen sich Engpässe, Ineffizienzen und andere Probleme im System erkennen.

- **Leistungskennzahlen**: Mithilfe von Leistungskennzahlen können Sie die Wirksamkeit des Multi-Agenten-Systems verfolgen. Beispielsweise könnten Sie die für den Abschluss einer Aufgabe benötigte Zeit, die Anzahl der pro Zeiteinheit abgeschlossenen Aufgaben und die Genauigkeit der Empfehlungen der Agenten erfassen. Diese Informationen helfen Ihnen, Verbesserungspotenziale zu erkennen und das System zu optimieren.

## Multi-Agenten-Muster

Sehen wir uns einige konkrete Muster an, mit denen sich Multi-Agenten-Anwendungen erstellen lassen. Hier sind einige interessante Muster, die es zu berücksichtigen gilt:

### Gruppenchat

Dieses Muster eignet sich, wenn Sie eine Gruppenchat-Anwendung erstellen möchten, in der mehrere Agenten miteinander kommunizieren können. Typische Anwendungsfälle für dieses Muster sind die Zusammenarbeit im Team, der Kundensupport und soziale Netzwerke.

Bei diesem Muster repräsentiert jeder Agent einen Benutzer im Gruppenchat, und Nachrichten werden mithilfe eines Nachrichtenprotokolls zwischen den Agenten ausgetauscht. Die Agenten können Nachrichten an den Gruppenchat senden, Nachrichten aus dem Gruppenchat empfangen und auf Nachrichten anderer Agenten antworten.

Dieses Muster kann mit einer zentralisierten Architektur implementiert werden, bei der alle Nachrichten über einen zentralen Server geleitet werden, oder mit einer dezentralisierten Architektur, bei der Nachrichten direkt ausgetauscht werden.

![Gruppenchat](../../../translated_images/de/multi-agent-group-chat.ec10f4cde556babd.webp)

### Übergabe

Dieses Muster eignet sich, wenn Sie eine Anwendung erstellen möchten, in der mehrere Agenten Aufgaben aneinander übergeben können.

Typische Anwendungsfälle für dieses Muster sind Kundensupport, Aufgabenverwaltung und Workflow-Automatisierung.

Bei diesem Muster repräsentiert jeder Agent eine Aufgabe oder einen Schritt in einem Workflow, und Agenten können Aufgaben anhand vordefinierter Regeln an andere Agenten übergeben.

![Übergabe](../../../translated_images/de/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Kollaboratives Filtern

Dieses Muster eignet sich, wenn Sie eine Anwendung erstellen möchten, in der mehrere Agenten zusammenarbeiten, um Benutzern Empfehlungen zu geben.

Der Grund für die Zusammenarbeit mehrerer Agenten ist, dass jeder Agent über unterschiedliches Fachwissen verfügen und auf unterschiedliche Weise zum Empfehlungsprozess beitragen kann.

Nehmen wir als Beispiel einen Benutzer, der eine Empfehlung für die beste Aktie zum Kauf an der Börse möchte.

- **Branchenexperte**:. Ein Agent könnte Experte in einer bestimmten Branche sein.
- **Technische Analyse**: Ein anderer Agent könnte Experte für technische Analyse sein.
- **Fundamentalanalyse**: Und ein weiterer Agent könnte Experte für Fundamentalanalyse sein. Durch ihre Zusammenarbeit können diese Agenten dem Benutzer eine umfassendere Empfehlung geben.

![Empfehlung](../../../translated_images/de/multi-agent-filtering.d959cb129dc9f608.webp)

## Szenario: Rückerstattungsprozess

Stellen Sie sich ein Szenario vor, in dem ein Kunde eine Rückerstattung für ein Produkt beantragt. An diesem Prozess können mehrere Agenten beteiligt sein. Teilen wir sie jedoch in Agenten auf, die speziell für diesen Prozess zuständig sind, und allgemeine Agenten, die auch in anderen Prozessen eingesetzt werden können.

**Agenten, die speziell für den Rückerstattungsprozess zuständig sind**:

Im Folgenden sind einige Agenten aufgeführt, die am Rückerstattungsprozess beteiligt sein könnten:

- **Kundenagent**: Dieser Agent repräsentiert den Kunden und ist für die Einleitung des Rückerstattungsprozesses verantwortlich.
- **Verkäuferagent**: Dieser Agent repräsentiert den Verkäufer und ist für die Bearbeitung der Rückerstattung verantwortlich.
- **Zahlungsagent**: Dieser Agent repräsentiert den Zahlungsvorgang und ist für die Rückerstattung der Zahlung des Kunden verantwortlich.
- **Lösungsagent**: Dieser Agent repräsentiert den Lösungsprozess und ist für die Behebung von Problemen verantwortlich, die während des Rückerstattungsprozesses auftreten.
- **Compliance-Agent**: Dieser Agent repräsentiert den Compliance-Prozess und ist dafür verantwortlich, sicherzustellen, dass der Rückerstattungsprozess den Vorschriften und Richtlinien entspricht.

**Allgemeine Agenten**:

Diese Agenten können auch in anderen Bereichen Ihres Unternehmens eingesetzt werden.

- **Versandagent**: Dieser Agent repräsentiert den Versandprozess und ist dafür verantwortlich, das Produkt an den Verkäufer zurückzusenden. Dieser Agent kann sowohl für den Rückerstattungsprozess als auch beispielsweise für den allgemeinen Versand eines Produkts nach einem Kauf eingesetzt werden.
- **Feedback-Agent**: Dieser Agent repräsentiert den Feedbackprozess und ist für das Einholen von Kundenfeedback verantwortlich. Feedback kann jederzeit eingeholt werden, nicht nur während des Rückerstattungsprozesses.
- **Eskalationsagent**: Dieser Agent repräsentiert den Eskalationsprozess und ist dafür verantwortlich, Probleme an eine höhere Supportebene weiterzuleiten. Sie können diese Art von Agent in jedem Prozess einsetzen, in dem ein Problem eskaliert werden muss.
- **Benachrichtigungsagent**: Dieser Agent repräsentiert den Benachrichtigungsprozess und ist dafür verantwortlich, den Kunden in verschiedenen Phasen des Rückerstattungsprozesses Benachrichtigungen zu senden.
- **Analyseagent**: Dieser Agent repräsentiert den Analyseprozess und ist für die Analyse von Daten zum Rückerstattungsprozess verantwortlich.
- **Audit-Agent**: Dieser Agent repräsentiert den Auditprozess und ist dafür verantwortlich, den Rückerstattungsprozess zu prüfen und sicherzustellen, dass er ordnungsgemäß durchgeführt wird.
- **Berichtsagent**: Dieser Agent repräsentiert den Berichtsprozess und ist für die Erstellung von Berichten zum Rückerstattungsprozess verantwortlich.
- **Wissensagent**: Dieser Agent repräsentiert den Wissensprozess und ist für die Pflege einer Wissensdatenbank mit Informationen zum Rückerstattungsprozess verantwortlich. Dieser Agent kann sowohl über Rückerstattungen als auch über andere Bereiche Ihres Unternehmens Bescheid wissen.
- **Sicherheitsagent**: Dieser Agent repräsentiert den Sicherheitsprozess und ist dafür verantwortlich, die Sicherheit des Rückerstattungsprozesses zu gewährleisten.
- **Qualitätsagent**: Dieser Agent repräsentiert den Qualitätsprozess und ist dafür verantwortlich, die Qualität des Rückerstattungsprozesses sicherzustellen.

Zuvor wurden etliche Agenten aufgeführt, sowohl für den speziellen Rückerstattungsprozess als auch für allgemeine Aufgaben in anderen Bereichen Ihres Unternehmens. Hoffentlich gibt Ihnen dies eine Vorstellung davon, wie Sie entscheiden können, welche Agenten Sie in Ihrem Multi-Agenten-System einsetzen.

## Aufgabe

Entwirf ein Multi-Agenten-System für einen Kundensupportprozess. Identifiziere die am Prozess beteiligten Agenten, ihre Rollen und Verantwortlichkeiten sowie ihre Interaktionen untereinander. Berücksichtige sowohl Agenten, die speziell für den Kundensupportprozess vorgesehen sind, als auch allgemeine Agenten, die in anderen Bereichen deines Unternehmens eingesetzt werden können.

> Denke erst einmal darüber nach, bevor du die folgende Lösung liest. Möglicherweise brauchst du mehr Agenten, als du denkst.

> TIPP: Denke an die verschiedenen Phasen des Kundensupportprozesses und berücksichtige auch Agenten, die für jedes System benötigt werden.

## Lösung

[Lösung](./solution/solution.md)

## Wissensüberprüfung

### Frage 1

Welches Szenario eignet sich am besten für ein Multi-Agenten-System?

- [ ] A1: Ein Support-Bot beantwortet häufig gestellte Fragen mithilfe einer Wissensdatenbank und einer kleinen Auswahl an Tools.
- [ ] A2: Für einen Erstattungsprozess werden separate Rollen für Betrugsprüfung, Zahlung und Compliance benötigt, jede mit eigenen Tools, und ihre Ergebnisse müssen koordiniert werden.
- [ ] A3: Dieselbe einfache Klassifizierungsanfrage geht jede Stunde tausende Male ein.

### Frage 2

Wann ist ein einzelner Agent normalerweise die bessere Wahl?

- [ ] A1: Die Aufgabe lässt sich mit einem einzigen Satz von Anweisungen und Tools ohne Übergaben an Spezialisten erledigen.
- [ ] A2: Der Agent hat Zugriff auf mehr als ein Tool.
- [ ] A3: Der Workflow erfordert separate Rollen mit unterschiedlichen Berechtigungen und unabhängigen Prüfpfaden.

[Lösungsquiz](./solution/solution-quiz.md)

## Zusammenfassung

In dieser Lektion haben wir uns mit dem Multi-Agenten-Entwurfsmuster befasst, einschließlich der Szenarien, in denen Multi-Agenten-Systeme geeignet sind, der Vorteile von Multi-Agenten-Systemen gegenüber einem einzelnen Agenten, der Bausteine zur Implementierung des Multi-Agenten-Entwurfsmusters und der Frage, wie sich die Interaktionen zwischen den mehreren Agenten nachvollziehen lassen.

### Noch Fragen zum Multi-Agenten-Entwurfsmuster?

Tritt dem [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) bei, um andere Lernende kennenzulernen, an Sprechstunden teilzunehmen und Antworten auf deine Fragen zu KI-Agenten zu erhalten.

## Zusätzliche Ressourcen

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Dokumentation zum Microsoft Agent Framework</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Agentische Entwurfsmuster</a>


## Vorherige Lektion

[Planungsentwurf](../07-planning-design/README.md)

## Nächste Lektion

[Metakognition in KI-Agenten](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->