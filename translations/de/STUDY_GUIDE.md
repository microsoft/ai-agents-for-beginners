# KI-Agenten für Einsteiger – Studienleitfaden

Verwende diesen Leitfaden als praktischen Begleiter, während du den Kurs durcharbeitest. Er
soll die Lektionen nicht ersetzen. Er hilft dir bei der Entscheidung, wo du anfangen und worauf du
in jeder Lektion achten solltest und wie du die Ideen zu einer kleinen funktionierenden Agenten-
Demo verbinden kannst.

Wenn du zum ersten Mal hier bist, fang einfach an:

1. Lies die [Kurseinrichtung](./00-course-setup/README.md).
2. Bearbeite die Lektionen 01–06 der Reihe nach.
3. Behalte beim Lernen eine kleine Demo-Idee im Hinterkopf.
4. Frage dich nach jeder Lektion: „Was kann mein Agent jetzt, was er vorher
   noch nicht konnte?“

## Eine einfache Demo, die du im Hinterkopf behalten kannst

Eine gute Möglichkeit, Agenten kennenzulernen, besteht darin, während des gesamten Kurses einer Demo-Idee zu folgen.

Beispiel für eine Demo: **ein Kursassistent-Agent**.

Der Benutzer fragt:

> „Ich möchte lernen, wie Agenten Tools verwenden. Finde die passenden Lektionen, fasse zusammen, was
> ich zuerst lesen sollte, und gib mir eine kurze Übungsaufgabe.“

Ein gewöhnlicher Chatbot kann anhand seines bereits vorhandenen Wissens antworten. Ein Agent kann mehr:

1. **Kursdateien lesen oder durchsuchen**, um die passenden Lektionen zu finden.
2. **Tools verwenden**, um Links zu Lektionen, Beispiele oder ergänzendes Material abzurufen.
3. **Planen**, statt eine lange Antwort zu geben, einen kurzen Lernpfad.
4. **Kontext verwenden**, der aus dem aktuellen Gespräch stammt, um sich auf das Ziel des Lernenden
   zu konzentrieren.
5. **Nützliche Präferenzen speichern**, wenn die Anwendung Gedächtnis unterstützt.
6. **Abläufe, Quellenangaben oder Protokolle anzeigen**, damit der Benutzer nachvollziehen kann, was passiert ist.
7. **Schutzmaßnahmen anwenden**, bevor riskante Aktionen ausgeführt oder sensible Daten verwendet werden.

Kehre beim Lernen jeder Lektion zu dieser Demo zurück und frage dich: Welche neue Fähigkeit
würde diese Lektion hinzufügen?

## Worauf du hinarbeitest

Am Ende des Kurses solltest du in der Lage sein, Agentensysteme zu erklären und zu entwickeln,
die diese Bestandteile kombinieren:

| Bestandteil | Bedeutung in einfachen Worten | In der Demo |
|------|------------------------|-------------|
| Modell | Die Denkmaschine, die die Anfrage des Benutzers interpretiert | Versteht, dass der Lernende Lektionen zur Verwendung von Tools sucht |
| Tools | Funktionen, APIs, Dateien, Browser oder Dienste, die der Agent verwenden kann | Durchsucht das Repository oder ruft Inhalte von Lektionen ab |
| Wissen | Dokumente oder Daten, die die Antwort fundieren | README-Dateien des Kurses und Lektionenmaterial |
| Kontext | Informationen, die im nächsten Modellaufruf enthalten sind | Das Ziel des Benutzers und die Ergebnisse der Tools |
| Gedächtnis | Für die spätere Verwendung gespeicherte Informationen | Der Lernende bevorzugt praxisorientierte Python-Beispiele |
| Planung | Ein größeres Ziel in kleinere Schritte aufteilen | Lektionen finden, zusammenfassen und Übungen vorschlagen |
| Orchestrierung | Arbeit über Tools, Schritte oder Agenten hinweg koordinieren | Ein Planer ruft ein Suchtool und anschließend einen Zusammenfasser auf |
| Vertrauen | Sicherheit, Schutz, Evaluation und Beobachtbarkeit | Protokolliert Tool-Aufrufe und fragt vor Aktionen mit großen Auswirkungen nach |

## Modelle, Anbieter und Anmeldung

Die meisten Python-Beispiele für die Cloud verwenden das **Microsoft Agent Framework (MAF)** mit
`FoundryChatClient` und einer Modellbereitstellung in einem **Microsoft Foundry**-Projekt.
Der Agentencode und die Tools laufen in deiner Anwendung oder deinem Notebook-Kernel; ein Aufruf von
`as_agent()` erstellt keinen gespeicherten Foundry-Agenten. Einige Lektionen rufen Azure
OpenAI direkt über die Responses API auf, während Lektion 17 lokal mit
Foundry Local ausgeführt wird. Folge den Voraussetzungen der jeweiligen Lektion und der [Kurseinrichtung](./00-course-setup/README.md).

Melde dich für Foundry mit `az login` in derselben Umgebung wie dein Jupyter-
Kernel an. Ein persönliches Microsoft-Konto mit einem Azure-Abonnement wird unterstützt;
du benötigst weder ein Geschäfts- oder Schulkonto noch einen neuen Mandanten. Das Foundry-Projekt
muss sich im ausgewählten Mandanten und Abonnement befinden, und der angemeldete Benutzer benötigt
die Rolle **Foundry User** (früher **Azure AI User**) oder gleichwertige Data-Plane-
Berechtigungen für das Projekt. Die Kurseinrichtung erläutert die Auswahl des Mandanten, optionales
`AZURE_TENANT_ID`, die Rollenzuweisung und die Überprüfung der Einrichtung.

Die Kernabhängigkeiten des SDKs für den Kurs sind in [`requirements.txt`](../../requirements.txt) festgelegt.
Für einige Lektionen gelten separate Voraussetzungen. Der Workflow in Lektion 11
demonstriert beispielsweise die Zusammenarbeit innerhalb eines Prozesses und erfordert nicht das A2A SDK; installiere
die separat festgelegten [optionalen A2A-Anforderungen](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
nur, wenn du eine Verbindung zu einem entfernten A2A-Agenten herstellst.

Wähle einen Anbieter entsprechend der Lektion und deiner Umgebung aus:

- **Microsoft Foundry** — der primäre Cloud-Weg für Notebooks mit Agent Framework.
- **Azure OpenAI** — wird von bestimmten Beispielen direkt verwendet; die Endpunkt- und Bereitstellungs-
  Einstellungen sind unabhängig von den Foundry-Projekteinstellungen.
- **Foundry Local** — führt Modelle über eine OpenAI-kompatible API auf dem Gerät aus,
  ohne Cloud-Projekt. Siehe [Kurseinrichtung](./00-course-setup/README.md).
- **MiniMax** — ein optionaler OpenAI-kompatibler Anbieter für ausgewählte Beispiele.

Die Kursbeispiele verwenden GitHub Models nicht mehr, da der Dienst im Juli 2026 eingestellt wurde und
die Responses API nicht unterstützt. In älteren Versionshinweisen wird die Migration möglicherweise noch erwähnt.


Um **Foundry-Prompt-Agenten**, **gehostete Agenten** und die optionale Laufzeit des
**Microsoft Copilot Harness** miteinander zu vergleichen, beginne mit der [Übersicht zu den Agententypen in
Lektion 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
Das Harness ist eine Laufzeitoption für einen Prompt-Agenten und kein eigener Agententyp;
es befindet sich weiterhin in der Vorschau und wird für Produktionsworkloads nicht empfohlen.

## Wähle deinen Lernpfad

Du kannst den vollständigen Kurs der Reihe nach absolvieren oder direkt zu einem Lernpfad springen, je nachdem, was du
entwickeln möchtest.

| Wenn dein Ziel ist, ... | Beginne mit | Lerne danach |
|-----------------------|------------|------------|
| zu verstehen, was Agenten sind | 01, 02, 03 | 04, 05, 06 |
| einen Agenten zu entwickeln, der Tools verwendet | 04 | 05, 07, 14 |
| einen RAG-basierten Agenten zu entwickeln | 05 | 04, 06, 12 |
| mehrstufige Workflows zu entwerfen | 07 | 08, 09, 14 |
| Multi-Agent-Systeme zu verstehen | 08 | 07, 09, 11 |
| Agenten für den Produktionseinsatz vorzubereiten | 06, 10 | 12, 13, 16, 18 |
| Agenten auf Foundry bereitzustellen und zu skalieren | 10, 16 | 06, 13, 18 |
| lokale / offlinefähige Agenten zu entwickeln | 17 | 04, 05, 11 |
| Protokolle und Browserautomatisierung kennenzulernen | 11, 15 | 10, 18 |

Tipp: Wenn du noch neu bei Agenten bist, überspringe die Lektionen 01–06 nicht. Sie vermitteln dir die
Begriffe, die du für den Rest des Kurses brauchst.

## Leitfaden zu den einzelnen Lektionen

| Lektion | Das lernst du | Probiere das nach der Lektion aus |
|--------|----------------|---------------------------|
| [01 - Einführung in KI-Agenten](./01-intro-to-ai-agents/README.md) | Was einen Agenten von einem einfachen Chatbot unterscheidet. | Erkläre deine Demo-Idee als Agent und nicht nur als Chat-App. |
| [02 - Agentenframeworks](./02-explore-agentic-frameworks/README.md) | Wie Frameworks bei Modellen, Tools, Zustand und Workflows helfen und worin sich die Agententypen von Microsoft unterscheiden. | Entscheide, ob deine Demo einen Agenten innerhalb eines Prozesses, einen gespeicherten Prompt-Agenten, die Vorschau-Laufzeit des Harness oder einen gehosteten Agenten benötigt. |
| [03 - Agentische Entwurfsmuster](./03-agentic-design-patterns/README.md) | Gängige Muster zum Entwerfen des Verhaltens von Agenten. | Skizziere den Ablauf für den Benutzer, bevor du Code schreibst. |
| [04 - Toolverwendung](./04-tool-use/README.md) | Wie Agenten Tools aufrufen, um Daten abzurufen oder Aktionen auszuführen. | Definiere ein Tool, das dein Demo-Agent benötigen würde. |
| [05 - Agentisches RAG](./05-agentic-rag/README.md) | Wie Retrieval die Antworten von Agenten in Dokumenten oder Daten verankert. | Entscheide, welche Wissensquelle deine Demo durchsuchen soll. |
| [06 - Vertrauenswürdige Agenten](./06-building-trustworthy-agents/README.md) | Wie Schutzmaßnahmen, Aufsicht und sichereres Verhalten hinzugefügt werden. | Füge eine Regel hinzu, wann der Agent zuerst den Benutzer fragen sollte. |
| [07 - Planungsdesign](./07-planning-design/README.md) | Wie Agenten größere Ziele in kleinere Schritte aufteilen. | Schreibe einen dreistufigen Plan für deine Demo-Anfrage. |
| [08 - Multi-Agent-Design](./08-multi-agent/README.md) | Wie sequenzielle Abhängigkeiten und parallele Fan-out-/Fan-in-Workflows spezialisierte Agenten koordinieren. | Entscheide, ob Agenten unabhängig arbeiten können oder ob einer die Ausgabe eines anderen erhalten muss. |
| [09 - Metakognition](./09-metacognition/README.md) | Wie Agenten ihre eigenen Ausgaben überprüfen und verbessern können. | Füge vor der Antwort des Agenten eine abschließende Selbstprüfung hinzu. |
| [10 - KI-Agenten in der Produktion](./10-ai-agents-production/README.md) | Was sich ändert, wenn ein Agent von der Demo in die Produktion übergeht. | Liste auf, was du überwachen würdest: Qualität, Kosten, Latenz, Fehler. |
| [11 - Agentische Protokolle](./11-agentic-protocols/README.md) | Wie MCP, A2A und NLWeb Agenten mit Tools, Daten und anderen Agenten verbinden. Die MCP-Beispiele verwenden das aktuelle Python SDK 2.x; der Workflow des Notebooks läuft innerhalb eines Prozesses, und Abhängigkeiten für entfernte A2A-Agenten sind optional. | Erkenne, wo ein Standardprotokoll die Integration vereinfachen könnte, und unterscheide die lokale Zusammenarbeit von der Kommunikation mit entfernten A2A-Agenten. |
| [12 - Kontextgestaltung](./12-context-engineering/README.md) | Wie Kontext ausgewählt, gekürzt, isoliert und verwaltet wird. | Entscheide, was in den Prompt gehört und was nicht. |
| [13 - Agentengedächtnis](./13-agent-memory/README.md) | Wie Agenten nützliche Informationen über mehrere Interaktionen hinweg speichern können. | Wähle eine sichere Präferenz, an die sich deine Demo erinnern könnte. |
| [14 - Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Frameworkspezifische Bausteine für Agenten und Workflows sowie das Hosten von LangChain-/LangGraph-Agenten auf Microsoft Foundry. | Ordne die Schritte deiner Demo den Frameworkkonzepten zu. |
| [15 - Agenten zur Computernutzung](./15-browser-use/README.md) | Wie Agenten mit Browser- oder UI-Oberflächen interagieren können, einschließlich praxisnaher Beispiele wie Microsoft Project Opal. | Wähle eine Browseraufgabe, für die weiterhin eine Bestätigung des Benutzers erforderlich sein sollte. |
| [16 - Skalierbare Agenten bereitstellen](./16-deploying-scalable-agents/README.md) | Wie ein Agent vom Prototyp zu einer skalierbaren, beobachtbaren Produktionsbereitstellung auf Microsoft Foundry gelangt (gehostete Agenten, Modell-Routing, Caching, Evaluierungsschranken, Smoke-Tests). | Liste die Produktionsanforderungen auf, die für deine Demo noch offen sind: Hosting, Routing, Kosten, Evaluierung. |
| [17 - Lokale KI-Agenten erstellen](./17-creating-local-ai-agents/README.md) | Wie du Local-First-Agenten erstellst, die vollständig auf deinem Rechner mit Foundry Local und Qwen laufen (lokale Tools, lokales RAG, lokales MCP). | Entscheide, welche Teile deiner Demo privat bleiben und lokal laufen sollten. |
| [18 - KI-Agenten sichern](./18-securing-ai-agents/README.md) | Wie Agentenaktionen besser überprüfbar und manipulationssicher gemacht werden. | Entscheide, welche Aktionen in deiner Demo protokolliert oder mit Belegen versehen werden sollten. |

## Bereitgestellte Agenten mit Smoke-Tests validieren

Wenn du einen Agenten bereitstellst (Lektion 16), ist ein **Smoke-Test** die kostengünstigste erste
Prüfung, ob die Bereitstellung tatsächlich antwortet. Dieses Repository enthält sofort ausführbare
Kataloge unter [tests/](./tests/README.md) für die bereitstellbaren Agenten in den Lektionen
01, 04, 05 und 16, die mit der GitHub-
[Action „AI Smoke Test“](https://github.com/marketplace/actions/ai-smoke-test) verbunden sind.
Führe sie nach der Bereitstellung des Agenten der Lektion im Tab **Actions** aus.
Smoke-Tests sind eine erste Prüfschranke — Offline- und Online-Evaluierung (Lektionen 10 und 16)
zeigen dir, *wie gut* der Agent ist.

## Wichtige Ideen in einfachen Worten

### Tools

Ein Tool ist etwas, das der Agent aufrufen kann, um außerhalb des Modells Arbeit zu erledigen. Ein gutes Tool
hat einen eindeutigen Namen, eine klar abgegrenzte Aufgabe, typisierte Eingaben, eine vorhersehbare Ausgabe und eine sichere Möglichkeit,
Fehler zu behandeln.

Für die Demo des Kursassistenten könnte ein Tool Folgendes sein:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG und Wissen

RAG hilft dem Agenten, anhand von Quellmaterial zu antworten, statt zu raten. In diesem
Kurs könnte dieses Quellmaterial aus README-Dateien der Lektionen, Codebeispielen oder externen
Ressourcen bestehen, auf die in den Lektionen verwiesen wird.

Verwende RAG, wenn die Antwort auf Dokumenten, Daten oder aktuellen
Projektdateien basieren soll.

### Planung

Planung ist hilfreich, wenn eine Anfrage mehr als einen Schritt umfasst. Halte Pläne kurz und
so sichtbar, dass ein Entwickler oder Benutzer sie überprüfen kann.

Für die Demo könnte ein Plan so aussehen:

1. Lektionen zur Toolverwendung finden.
2. Die relevantesten Lektionen zusammenfassen.
3. Eine Übungsaufgabe empfehlen.

### Kontext

Kontext bezeichnet das, was das Modell gerade sieht. Zu wenig Kontext kann dazu führen, dass der Agent
wichtige Details übersieht. Zu viel Kontext kann den Agenten langsamer und teurer machen
oder ihn leichter verwirren.

Gute Kontextgestaltung bedeutet, die passenden Informationen für den nächsten Modellaufruf
auszuwählen.

### Gedächtnis

Gedächtnis bezeichnet Informationen, die für später gespeichert werden. Speichere nicht alles. Speichere Informationen
nur dann, wenn sie nützlich und sicher sind und sich leicht aktualisieren oder löschen lassen.

So kann es beispielsweise nützlich sein, sich zu merken: „Der Lernende bevorzugt Python-Beispiele“.
Sensible personenbezogene Daten zu speichern, ist es in der Regel nicht.

### Evaluierung und Beobachtbarkeit

Bei der Evaluierung wird gefragt: Hat der Agent das Richtige getan?

Bei der Beobachtbarkeit wird gefragt: Können wir sehen, wie es dazu kam?

Bei Agenten im Produktivbetrieb solltest du Modellaufrufe, Tool-Aufrufe, abgerufenen Kontext,
Latenz, Kosten, Fehler und Nutzerfeedback nachverfolgen.

### Vertrauen und Sicherheit

Vertrauenswürdige Agenten brauchen mehr als einen hilfreichen Prompt. Verwende Tools mit den geringstmöglichen Berechtigungen,
menschliche Freigabe für Aktionen mit großen Auswirkungen, bei Bedarf Datenredaktion sowie Protokolle oder
Belege für Aktionen, die auditiert werden müssen.

## Eine 15-minütige Überprüfungsroutine

Verwende nach jeder Lektion diese Routine:

1. **Fasse die Lektion in einem Satz zusammen.**
2. **Benenne die neue Fähigkeit des Agenten.** Zum Beispiel: Tool-Nutzung, Retrieval,
   Planung, Gedächtnis, Beobachtbarkeit oder Sicherheit.
3. **Füge sie der Demo des Kursassistenten hinzu.** Was ändert sich nun an der Demo?
4. **Finde das Risiko.** Was könnte schiefgehen, wenn diese Fähigkeit missbraucht wird?
5. **Formuliere eine Testfrage.** Wie würdest du überprüfen, ob sich der Agent gut verhält?

## Kurzer Selbsttest

Bevor du weitermachst, versuche, diese Fragen zu beantworten:

1. Was kann ein Agent tun, was ein gewöhnlicher Chatbot nicht allein kann?
2. Welches Tool würde dein Agent zuerst benötigen und warum?
3. Welche Wissensquelle sollte die Antwort des Agenten fundieren?
4. Welcher Kontext sollte in den nächsten Modellaufruf aufgenommen werden?
5. Woran sollte sich der Agent erinnern, und was sollte er nicht speichern?
6. Wann sollte der Agent eine menschliche Freigabe einholen?
7. Welche Protokolle, Traces oder Belege würden dir helfen, den Agenten später zu debuggen oder zu auditieren?

## Vorgeschlagene Abschlussübung

Baue am Ende des Kurses einen kleinen Agenten, der Lernenden hilft, sich in diesem
Repository zurechtzufinden.

Mindestversion:

- Nimmt ein Thema von der nutzenden Person entgegen.
- Findet die relevantesten Lektionen.
- Fasst zusammen, was zuerst gelesen werden sollte.
- Schlägt eine praktische Übungsaufgabe vor.
- Zeigt, welche Lektionsdateien oder Links verwendet wurden.

Erweiterte Version:

- Merkt sich die bevorzugte Programmiersprache der lernenden Person.
- Verwendet vor der Antwort einen einfachen Plan.
- Fügt vor der endgültigen Antwort einen Selbsttest-Schritt hinzu.
- Protokolliert Tool-Aufrufe und abgerufene Quellen.
- Fragt vor Browser- oder UI-Automatisierungsaufgaben um Bestätigung.

So erhältst du eine kleine, aber realistische Möglichkeit, Tools, RAG, Planung,
Kontext, Gedächtnis, Beobachtbarkeit und Vertrauen in einem Projekt zu üben.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->