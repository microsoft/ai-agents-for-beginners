[![Multi-Agenten-Design](../../../translated_images/de/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Klicken Sie auf das Bild oben, um das Video zu dieser Lektion anzusehen)_

# Multi-Agenten-Entwurfsmuster

Sobald Sie an einem Projekt mit mehreren Agenten arbeiten, müssen Sie das Multi-Agenten-Entwurfsmuster berücksichtigen. Es ist jedoch möglicherweise nicht sofort klar, wann Sie zu mehreren Agenten wechseln sollten und welche Vorteile das mit sich bringt.

## Einführung

Das [Multi-Agenten-Notebook](./code_samples/08-python-agent-framework.ipynb) verwendet eine Foundry-Bereitstellung für alle Agenten. Führen Sie die [Kurseinrichtung](../00-course-setup/README.md#verify-your-setup)durch; für dieses Notebook ist keine Bing-Verbindung erforderlich.

In dieser Lektion möchten wir die folgenden Fragen beantworten:

- In welchen Szenarien eignen sich mehrere Agenten?
- Welche Vorteile bietet der Einsatz mehrerer Agenten gegenüber einem einzelnen Agenten, der mehrere Aufgaben übernimmt?
- Aus welchen Bausteinen besteht die Implementierung des Multi-Agenten-Entwurfsmusters?
- Wie können wir nachvollziehen, wie die verschiedenen Agenten miteinander interagieren?

## Lernziele

Nach dieser Lektion sollten Sie Folgendes können:

- Szenarien erkennen, in denen mehrere Agenten geeignet sind
- Die Vorteile des Einsatzes mehrerer Agenten gegenüber einem einzelnen Agenten erkennen.
- Die Bausteine der Implementierung des Multi-Agenten-Entwurfsmusters verstehen.

Was ist der größere Zusammenhang?

*Mehrere Agenten sind ein Entwurfsmuster, bei dem mehrere Agenten zusammenarbeiten, um ein gemeinsames Ziel zu erreichen*.

Dieses Muster wird in verschiedenen Bereichen eingesetzt, darunter Robotik, autonome Systeme und verteilte Datenverarbeitung.

## Szenarien, in denen mehrere Agenten geeignet sind

Für welche Szenarien bietet sich der Einsatz mehrerer Agenten an? Es gibt viele Szenarien, in denen der Einsatz mehrerer Agenten von Vorteil ist, insbesondere in den folgenden Fällen:

- **Große Arbeitslasten**: Große Arbeitslasten lassen sich in kleinere Aufgaben aufteilen und verschiedenen Agenten zuweisen. So ist eine parallele Verarbeitung und ein schnellerer Abschluss möglich. Ein Beispiel dafür ist eine umfangreiche Datenverarbeitungsaufgabe.
- **Komplexe Aufgaben**: Komplexe Aufgaben lassen sich ebenso wie große Arbeitslasten in kleinere Teilaufgaben zerlegen und verschiedenen Agenten zuweisen, die jeweils auf einen bestimmten Aspekt der Aufgabe spezialisiert sind. Ein gutes Beispiel sind autonome Fahrzeuge, bei denen verschiedene Agenten die Navigation, die Hinderniserkennung und die Kommunikation mit anderen Fahrzeugen übernehmen.
- **Vielfältige Fachkenntnisse**: Verschiedene Agenten können über unterschiedliche Fachkenntnisse verfügen und dadurch verschiedene Aspekte einer Aufgabe effektiver bearbeiten als ein einzelner Agent. Ein gutes Beispiel dafür ist das Gesundheitswesen, in dem Agenten Diagnosen, Behandlungspläne und die Patientenüberwachung übernehmen können.

## Vorteile mehrerer Agenten gegenüber einem einzelnen Agenten

Ein System mit nur einem Agenten kann für einfache Aufgaben gut funktionieren. Bei komplexeren Aufgaben bietet der Einsatz mehrerer Agenten jedoch einige Vorteile:

- **Spezialisierung**: Jeder Agent kann auf eine bestimmte Aufgabe spezialisiert sein. Fehlt einem einzelnen Agenten die Spezialisierung, kann er zwar alles erledigen, bei einer komplexen Aufgabe aber möglicherweise nicht wissen, was zu tun ist. So könnte er beispielsweise eine Aufgabe übernehmen, für die er nicht am besten geeignet ist.
- **Skalierbarkeit**: Systeme lassen sich einfacher skalieren, indem weitere Agenten hinzugefügt werden, anstatt einen einzelnen Agenten zu überlasten.
- **Fehlertoleranz**: Fällt ein Agent aus, können die anderen weiterarbeiten und so die Zuverlässigkeit des Systems gewährleisten.

Nehmen wir als Beispiel an, wir möchten für einen Benutzer eine Reise buchen. Ein System mit nur einem Agenten müsste alle Aspekte der Reisebuchung abdecken – von der Suche nach Flügen bis zur Buchung von Hotels und Mietwagen. Dafür müsste der Agent über Werkzeuge für all diese Aufgaben verfügen. Das könnte zu einem komplexen, monolithischen System führen, das schwer zu warten und zu skalieren ist. In einem System mit mehreren Agenten könnten dagegen verschiedene Agenten auf die Suche nach Flügen, die Buchung von Hotels und die Buchung von Mietwagen spezialisiert sein. Dadurch wäre das System modularer, einfacher zu warten und besser skalierbar.

Vergleichen wir das mit einem Reisebüro, das als kleiner Familienbetrieb geführt wird, und einem Reisebüro, das als Franchiseunternehmen betrieben wird. Im Familienbetrieb würde ein einzelner Agent alle Aspekte der Reisebuchung übernehmen, während im Franchiseunternehmen verschiedene Agenten für unterschiedliche Aspekte des Buchungsprozesses zuständig wären.

## Bausteine zur Implementierung des Multi-Agenten-Entwurfsmusters

Bevor Sie das Multi-Agenten-Entwurfsmuster implementieren können, müssen Sie die Bausteine verstehen, aus denen es besteht.

Machen wir das anhand des Beispiels der Buchung einer Reise für einen Benutzer konkreter. In diesem Fall gehören folgende Elemente zu den Bausteinen:

- **Agentenkommunikation**: Agenten für die Suche nach Flügen, die Buchung von Hotels und die Buchung von Mietwagen müssen miteinander kommunizieren und Informationen über die Vorlieben und Einschränkungen des Benutzers austauschen. Sie müssen die Protokolle und Methoden für diese Kommunikation festlegen. Konkret bedeutet das, dass der Agent für die Flugsuche mit dem Agenten für die Hotelbuchung kommunizieren muss, damit das Hotel für dieselben Tage wie der Flug gebucht wird. Dafür müssen die Agenten Informationen über die Reisedaten des Benutzers austauschen. Das bedeutet, dass Sie entscheiden müssen, *welche Agenten Informationen austauschen und wie sie diese austauschen*.
- **Koordinierungsmechanismen**: Agenten müssen ihre Aktionen koordinieren, um sicherzustellen, dass die Vorlieben und Einschränkungen des Benutzers berücksichtigt werden. Eine Vorliebe des Benutzers könnte sein, dass er ein Hotel in Flughafennähe möchte, während eine Einschränkung sein könnte, dass Mietwagen nur am Flughafen verfügbar sind. Daher muss der Agent für die Hotelbuchung sich mit dem Agenten für die Mietwagenbuchung abstimmen, damit die Vorlieben und Einschränkungen des Benutzers berücksichtigt werden. Das bedeutet, dass Sie festlegen müssen, *wie die Agenten ihre Aktionen koordinieren*.
- **Agentenarchitektur**: Agenten benötigen eine interne Struktur, mit der sie Entscheidungen treffen und aus ihren Interaktionen mit dem Benutzer lernen können. Das bedeutet, dass der Agent für die Flugsuche eine interne Struktur benötigt, um zu entscheiden, welche Flüge er dem Benutzer empfiehlt. Daher müssen Sie festlegen, *wie die Agenten Entscheidungen treffen und aus ihren Interaktionen mit dem Benutzer lernen*. Ein Beispiel dafür, wie ein Agent lernt und sich verbessert: Der Agent für die Flugsuche könnte ein Modell für maschinelles Lernen nutzen, um dem Benutzer anhand seiner bisherigen Vorlieben Flüge zu empfehlen.
- **Einblick in die Interaktionen zwischen mehreren Agenten**: Sie müssen nachvollziehen können, wie die verschiedenen Agenten miteinander interagieren. Dafür benötigen Sie Werkzeuge und Verfahren, mit denen sich die Aktivitäten und Interaktionen der Agenten verfolgen lassen. Dazu können Protokollierungs- und Überwachungswerkzeuge, Visualisierungswerkzeuge und Leistungskennzahlen gehören.
- **Multi-Agenten-Muster**: Für die Implementierung von Systemen mit mehreren Agenten gibt es verschiedene Muster, etwa zentralisierte, dezentrale und hybride Architekturen. Sie müssen entscheiden, welches Muster am besten zu Ihrem Anwendungsfall passt.
- **Einbindung eines Menschen**: In den meisten Fällen ist ein Mensch eingebunden. Sie müssen den Agenten Anweisungen geben, wann sie menschliche Unterstützung anfordern sollen. Das kann beispielsweise der Fall sein, wenn ein Benutzer ein bestimmtes Hotel oder einen bestimmten Flug wünscht, den die Agenten nicht empfohlen haben, oder wenn vor der Buchung eines Fluges oder Hotels eine Bestätigung erforderlich ist.

## Einblick in die Interaktionen zwischen mehreren Agenten

Es ist wichtig, dass Sie nachvollziehen können, wie die verschiedenen Agenten miteinander interagieren. Dieser Einblick ist entscheidend für die Fehlerbehebung und Optimierung sowie dafür, die Effektivität des Gesamtsystems sicherzustellen. Dazu benötigen Sie Werkzeuge und Verfahren, mit denen sich die Aktivitäten und Interaktionen der Agenten verfolgen lassen. Dazu können Protokollierungs- und Überwachungswerkzeuge, Visualisierungswerkzeuge und Leistungskennzahlen gehören.

Bei der Buchung einer Reise für einen Benutzer könnten Sie beispielsweise ein Dashboard verwenden, das den Status jedes Agenten, die Vorlieben und Einschränkungen des Benutzers sowie die Interaktionen zwischen den Agenten anzeigt. Dieses Dashboard könnte die Reisedaten des Benutzers, die vom Flugagenten empfohlenen Flüge, die vom Hotelagenten empfohlenen Hotels und die vom Mietwagenagenten empfohlenen Mietwagen darstellen. So erhalten Sie einen klaren Überblick darüber, wie die Agenten miteinander interagieren und ob die Vorlieben und Einschränkungen des Benutzers berücksichtigt werden.

Sehen wir uns diese Aspekte genauer an.

- **Protokollierungs- und Überwachungswerkzeuge**: Jede von einem Agenten ausgeführte Aktion sollte protokolliert werden. Ein Protokolleintrag könnte Informationen darüber enthalten, welcher Agent die Aktion ausgeführt hat, worin die Aktion bestand, wann sie ausgeführt wurde und welches Ergebnis sie hatte. Diese Informationen können anschließend zur Fehlerbehebung, Optimierung und für weitere Zwecke verwendet werden.

- **Visualisierungswerkzeuge**: Mit Visualisierungswerkzeugen können Sie die Interaktionen zwischen Agenten auf intuitivere Weise betrachten. Beispielsweise könnte ein Diagramm den Informationsfluss zwischen den Agenten darstellen. Dadurch lassen sich Engpässe, Ineffizienzen und andere Probleme im System erkennen.

- **Leistungskennzahlen**: Mit Leistungskennzahlen können Sie die Effektivität des Multi-Agenten-Systems verfolgen. Beispielsweise könnten Sie die Dauer der Aufgabenerledigung, die Anzahl der pro Zeiteinheit erledigten Aufgaben und die Genauigkeit der Empfehlungen der Agenten erfassen. Diese Informationen können Ihnen dabei helfen, Verbesserungsmöglichkeiten zu erkennen und das System zu optimieren.

## Multi-Agenten-Muster

Sehen wir uns einige konkrete Muster an, mit denen wir Multi-Agenten-Anwendungen erstellen können. Hier sind einige interessante Muster, die sich in Betracht zu ziehen lohnen:

### Gruppenchat

Dieses Muster eignet sich, wenn Sie eine Gruppenchat-Anwendung erstellen möchten, in der mehrere Agenten miteinander kommunizieren können. Typische Anwendungsfälle sind die Teamzusammenarbeit, der Kundensupport und soziale Netzwerke.

Bei diesem Muster repräsentiert jeder Agent einen Benutzer im Gruppenchat, und die Nachrichten werden mithilfe eines Nachrichtenprotokolls zwischen den Agenten ausgetauscht. Die Agenten können Nachrichten an den Gruppenchat senden, Nachrichten aus dem Gruppenchat empfangen und auf Nachrichten anderer Agenten antworten.

Dieses Muster lässt sich mit einer zentralisierten Architektur umsetzen, bei der alle Nachrichten über einen zentralen Server geleitet werden, oder mit einer dezentralen Architektur, bei der Nachrichten direkt ausgetauscht werden.

![Gruppenchat](../../../translated_images/de/multi-agent-group-chat.ec10f4cde556babd.webp)

### Übergabe

Dieses Muster eignet sich, wenn Sie eine Anwendung erstellen möchten, in der mehrere Agenten Aufgaben untereinander weitergeben können.

Typische Anwendungsfälle sind Kundensupport, Aufgabenverwaltung und Workflow-Automatisierung.

Bei diesem Muster repräsentiert jeder Agent eine Aufgabe oder einen Schritt in einem Workflow. Die Agenten können Aufgaben anhand vordefinierter Regeln an andere Agenten weitergeben.

![Übergabe](../../../translated_images/de/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Kollaboratives Filtern

Dieses Muster eignet sich, wenn Sie eine Anwendung erstellen möchten, in der mehrere Agenten zusammenarbeiten, um Benutzern Empfehlungen zu geben.

Der Vorteil der Zusammenarbeit mehrerer Agenten liegt darin, dass jeder Agent über andere Fachkenntnisse verfügen und auf unterschiedliche Weise zum Empfehlungsprozess beitragen kann.

Nehmen wir als Beispiel einen Benutzer, der eine Empfehlung dazu möchte, welche Aktie er am besten an der Börse kaufen sollte.

- **Branchenexperte**:. Ein Agent könnte auf eine bestimmte Branche spezialisiert sein.
- **Technische Analyse**: Ein weiterer Agent könnte auf technische Analyse spezialisiert sein.
- **Fundamentalanalyse**: und ein weiterer Agent auf Fundamentalanalyse. Durch die Zusammenarbeit können diese Agenten dem Benutzer eine umfassendere Empfehlung geben.

![Empfehlung](../../../translated_images/de/multi-agent-filtering.d959cb129dc9f608.webp)

## Szenario: Rückerstattungsprozess

Betrachten wir ein Szenario, in dem ein Kunde eine Rückerstattung für ein Produkt erhalten möchte. An diesem Prozess können mehrere Agenten beteiligt sein. Teilen wir sie jedoch in Agenten auf, die speziell für diesen Prozess vorgesehen sind, und allgemeine Agenten, die auch in anderen Prozessen verwendet werden können.

**Agenten speziell für den Rückerstattungsprozess**:

Folgende Agenten könnten am Rückerstattungsprozess beteiligt sein:

- **Kundenagent**: Dieser Agent repräsentiert den Kunden und ist für die Einleitung des Rückerstattungsprozesses zuständig.
- **Verkäuferagent**: Dieser Agent repräsentiert den Verkäufer und ist für die Bearbeitung der Rückerstattung zuständig.
- **Zahlungsagent**: Dieser Agent repräsentiert den Zahlungsvorgang und ist für die Rückerstattung der Zahlung des Kunden zuständig.
- **Lösungsagent**: Dieser Agent repräsentiert den Lösungsprozess und ist dafür zuständig, alle während des Rückerstattungsprozesses auftretenden Probleme zu lösen.
- **Compliance-Agent**: Dieser Agent repräsentiert den Compliance-Prozess und ist dafür zuständig, sicherzustellen, dass der Rückerstattungsprozess den Vorschriften und Richtlinien entspricht.

**Allgemeine Agenten**:

Diese Agenten können auch in anderen Bereichen Ihres Unternehmens eingesetzt werden.

- **Versandagent**: Dieser Agent repräsentiert den Versandprozess und ist dafür zuständig, das Produkt an den Verkäufer zurückzusenden. Dieser Agent kann sowohl für den Rückerstattungsprozess als auch beispielsweise für den allgemeinen Versand eines gekauften Produkts verwendet werden.
- **Feedback-Agent**: Dieser Agent repräsentiert den Feedbackprozess und ist dafür zuständig, Rückmeldungen des Kunden einzuholen. Feedback kann jederzeit eingeholt werden, nicht nur während des Rückerstattungsprozesses.
- **Eskalationsagent**: Dieser Agent repräsentiert den Eskalationsprozess und ist dafür zuständig, Probleme an eine höhere Supportebene weiterzuleiten. Diesen Agententyp können Sie bei jedem Prozess einsetzen, bei dem ein Problem eskaliert werden muss.
- **Benachrichtigungsagent**: Dieser Agent repräsentiert den Benachrichtigungsprozess und ist dafür zuständig, dem Kunden in verschiedenen Phasen des Rückerstattungsprozesses Benachrichtigungen zu senden.
- **Analyseagent**: Dieser Agent repräsentiert den Analyseprozess und ist dafür zuständig, Daten zum Rückerstattungsprozess auszuwerten.
- **Audit-Agent**: Dieser Agent repräsentiert den Auditprozess und ist dafür zuständig, den Rückerstattungsprozess zu prüfen und sicherzustellen, dass er korrekt durchgeführt wird.
- **Berichtsagent**: Dieser Agent repräsentiert den Berichtsprozess und ist dafür zuständig, Berichte zum Rückerstattungsprozess zu erstellen.
- **Wissensagent**: Dieser Agent repräsentiert den Wissensprozess und ist dafür zuständig, eine Wissensdatenbank mit Informationen zum Rückerstattungsprozess zu pflegen. Dieser Agent kann sowohl über Rückerstattungen als auch über andere Bereiche Ihres Unternehmens Bescheid wissen.
- **Sicherheitsagent**: Dieser Agent repräsentiert den Sicherheitsprozess und ist dafür zuständig, die Sicherheit des Rückerstattungsprozesses zu gewährleisten.
- **Qualitätsagent**: Dieser Agent repräsentiert den Qualitätsprozess und ist dafür zuständig, die Qualität des Rückerstattungsprozesses sicherzustellen.

Zuvor wurden zahlreiche Agenten aufgeführt, sowohl für den speziellen Rückerstattungsprozess als auch allgemeine Agenten, die in anderen Bereichen Ihres Unternehmens eingesetzt werden können. Hoffentlich vermittelt Ihnen das eine Vorstellung davon, wie Sie entscheiden können, welche Agenten Sie in Ihrem Multi-Agenten-System verwenden.

## Aufgabe

Entwirf ein Multi-Agenten-System für einen Kundensupport-Prozess. Ermittle, welche Agenten an diesem Prozess beteiligt sind, welche Rollen und Verantwortlichkeiten sie haben und wie sie miteinander interagieren. Berücksichtige sowohl Agenten, die speziell für den Kundensupport-Prozess vorgesehen sind, als auch allgemeine Agenten, die in anderen Bereichen deines Unternehmens eingesetzt werden können.

> Denk erst einmal darüber nach, bevor du dir die folgende Lösung ansiehst. Vielleicht brauchst du mehr Agenten, als du denkst.

> TIPP: Denk an die verschiedenen Phasen des Kundensupport-Prozesses und berücksichtige auch Agenten, die für jedes System benötigt werden.

## Lösung

[Lösung](./solution/solution.md)

## Wissensüberprüfung

### Frage 1

Welches Szenario eignet sich am besten für ein Multi-Agenten-System?

- [ ] A1: Ein Support-Bot beantwortet häufig gestellte Fragen mithilfe einer Wissensdatenbank und einer kleinen Auswahl an Tools.
- [ ] A2: Für einen Rückerstattungsprozess sind separate Rollen für Betrugsprüfung, Zahlungsabwicklung und Compliance erforderlich. Jede Rolle verfügt über eigene Tools, und die Ergebnisse müssen koordiniert werden.
- [ ] A3: Dieselbe einfache Klassifizierungsanfrage geht tausende Male pro Stunde ein.

### Frage 2

Wann ist ein einzelner Agent in der Regel die bessere Wahl?

- [ ] A1: Die Aufgabe lässt sich mit einem einzigen Satz an Anweisungen und Tools erledigen, ohne Übergaben an Spezialisten.
- [ ] A2: Der Agent hat Zugriff auf mehr als ein Tool.
- [ ] A3: Der Workflow erfordert separate Rollen mit unterschiedlichen Berechtigungen und unabhängigen Prüfpfaden.

[Lösung zum Quiz](./solution/solution-quiz.md)

## Zusammenfassung

In dieser Lektion haben wir uns mit dem Multi-Agenten-Entwurfsmuster beschäftigt, einschließlich der Szenarien, in denen Multi-Agenten-Systeme geeignet sind, der Vorteile von Multi-Agenten-Systemen gegenüber einem einzelnen Agenten, der Bausteine zur Implementierung des Multi-Agenten-Entwurfsmusters und der Frage, wie sich die Interaktionen zwischen den verschiedenen Agenten nachvollziehen lassen.

### Du hast noch Fragen zum Multi-Agenten-Entwurfsmuster?

Tritt dem [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) bei, um andere Lernende kennenzulernen, an Sprechstunden teilzunehmen und Antworten auf deine Fragen zu KI-Agenten zu erhalten.

## Zusätzliche Ressourcen

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Dokumentation zu Microsoft Agent Framework</a>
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