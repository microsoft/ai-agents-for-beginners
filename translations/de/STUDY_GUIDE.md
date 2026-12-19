# KI-Agenten für Einsteiger – Studienleitfaden

Verwenden Sie diesen Leitfaden als praktische Begleitung, während Sie den Kurs durcharbeiten. Er
soll die Lektionen nicht ersetzen. Er hilft Ihnen bei der Entscheidung, wo Sie beginnen, worauf Sie
in den einzelnen Lektionen achten und wie Sie die Ideen zu einer kleinen funktionierenden Agenten-
Demo verbinden können.

Wenn Sie zum ersten Mal hier sind, fangen Sie einfach an:

1. Lesen Sie die [Kurseinrichtung](./00-course-setup/README.md).
2. Arbeiten Sie die Lektionen 01–06 der Reihe nach durch.
3. Behalten Sie beim Lernen eine kleine Demo-Idee im Hinterkopf.
4. Fragen Sie sich nach jeder Lektion: „Was kann mein Agent jetzt, was er vorher
   nicht konnte?“

## Eine einfache Demo, die Sie im Hinterkopf behalten können

Eine gute Möglichkeit, Agenten kennenzulernen, besteht darin, eine Demo-Idee durch den ganzen Kurs zu verfolgen.

Beispiel für eine Demo: **ein Kursassistent-Agent**.

Der Nutzer fragt:

> „Ich möchte erfahren, wie Agenten Tools verwenden. Finde die passenden Lektionen, fasse zusammen, was
> ich zuerst lesen sollte, und gib mir eine kurze Übungsaufgabe.“

Ein gewöhnlicher Chatbot kann auf Grundlage seines bereits vorhandenen Wissens antworten. Ein Agent kann mehr:

1. **Kursdateien lesen oder durchsuchen** um die passenden Lektionen zu finden.
2. **Tools verwenden** um Links zu Lektionen, Beispiele oder ergänzende Materialien abzurufen.
3. **Planen** einen kurzen Lernpfad, statt eine einzige lange Antwort zu geben.
4. **Den Kontext nutzen** aus der aktuellen Unterhaltung, um sich auf das Ziel
   des Lernenden zu konzentrieren.
5. **Nützliche Präferenzen speichern** wenn die Anwendung das Speichern unterstützt.
6. **Abläufe, Quellenangaben oder Protokolle anzeigen** damit der Nutzer nachvollziehen kann, was passiert ist.
7. **Schutzvorkehrungen anwenden** bevor riskante Aktionen ausgeführt oder sensible Daten verwendet werden.

Kehren Sie beim Lernen jeder Lektion zu dieser Demo zurück und fragen Sie sich: Welche neue Fähigkeit
würde diese Lektion hinzufügen?

## Worauf Sie hinarbeiten

Am Ende des Kurses sollten Sie Agentensysteme erklären und entwickeln können,
die diese Komponenten kombinieren:

| Komponente | Bedeutung in einfachen Worten | In der Demo |
|------|------------------------|-------------|
| Modell | Die Denkmaschine, die die Anfrage des Nutzers interpretiert | Erkennt, dass der Lernende Lektionen zur Verwendung von Tools sucht |
| Tools | Funktionen, APIs, Dateien, Browser oder Dienste, die der Agent verwenden kann | Durchsucht das Repo oder ruft Lektioneninhalte ab |
| Wissen | Dokumente oder Daten, auf die sich die Antwort stützt | README-Dateien und Lektionenmaterial des Kurses |
| Kontext | Informationen, die in den nächsten Modellaufruf einfließen | Das Ziel des Nutzers und die Tool-Ergebnisse |
| Speicher | Informationen, die zur späteren Verwendung gespeichert werden | Der Lernende bevorzugt praxisnahe Python-Beispiele |
| Planung | Ein größeres Ziel in kleinere Schritte zerlegen | Lektionen finden, sie zusammenfassen und Übungen vorschlagen |
| Orchestrierung | Arbeit auf Tools, Schritte oder Agenten verteilen | Ein Planer ruft ein Such-Tool und anschließend einen Zusammenfasser auf |
| Vertrauen | Sicherheit, Schutz, Evaluierung und Beobachtbarkeit | Protokolliert Tool-Aufrufe und fragt vor Aktionen mit erheblichen Auswirkungen nach |

## Modelle, Anbieter und Anmeldung

Die meisten Cloud-Beispiele in Python verwenden das **Microsoft Agent Framework (MAF)** mit
`FoundryChatClient` und einer Modelbereitstellung in einem **Microsoft Foundry** Projekt.
Der Agentencode und die Tools laufen in Ihrer Anwendung oder Ihrem Notebook-Kernel; ein Aufruf von
`as_agent()` erstellt keinen gespeicherten Foundry-Agenten. Einige Lektionen greifen direkt über die Responses API auf Azure
OpenAI zu, während Lektion 17 lokal mit Foundry Local ausgeführt wird. Beachten Sie die Voraussetzungen der jeweiligen Lektion und die
Kurseinrichtung [Kurseinrichtung](./00-course-setup/README.md).

Melden Sie sich für Foundry mit `az login` in derselben Umgebung wie Ihr Jupyter-
Kernel an. Ein persönliches Microsoft-Konto mit einem Azure-Abonnement wird unterstützt;
Sie benötigen weder ein Geschäfts- oder Schulkonto noch einen neuen Mandanten. Das Foundry-Projekt
muss sich im ausgewählten Mandanten und Abonnement befinden, und der angemeldete Benutzer benötigt die
Rolle **Foundry User** Rolle (früher **Azure AI User**) oder entsprechende Datenebenenberechtigungen für das Projekt. Die Kurseinrichtung erläutert die Auswahl des Mandanten, die optionale
Rollenzuweisung und die Überprüfung der Einrichtung.
`AZURE_TENANT_ID`Rollenzuweisung und die Überprüfung der Einrichtung.

Der Kurs legt die Versionen seiner zentralen SDK-Abhängigkeiten in [`requirements.txt`](../../requirements.txt).
Einige Lektionen haben separate Voraussetzungen. Der Workflow aus Lektion 11
demonstriert beispielsweise die Zusammenarbeit innerhalb eines Prozesses und erfordert nicht das A2A SDK; installieren Sie
die separat versionierten [optionalen A2A-Anforderungen](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
nur, wenn Sie eine Verbindung zu einem entfernten A2A-Agenten herstellen.

Wählen Sie den Anbieter passend zur Lektion und Ihrer Umgebung aus:

- **Microsoft Foundry** – der primäre Cloud-Pfad für Notebooks mit dem Agent Framework.
- **Azure OpenAI** – wird direkt in bestimmten Beispielen verwendet; die Einstellungen für Endpunkt und Bereitstellung
  sind unabhängig von den Foundry-Projekteinstellungen.
- **Foundry Local** – führt Modelle auf dem Gerät über eine OpenAI-kompatible API aus,
  ohne Cloud-Projekt. Siehe [Kurseinrichtung](./00-course-setup/README.md).
- **MiniMax** – ein optionaler OpenAI-kompatibler Anbieter für ausgewählte Beispiele.

Die Kursbeispiele verwenden GitHub Models nicht mehr. Der Dienst wurde im Juli 2026 eingestellt und
unterstützt die Responses API nicht. In historischen Versionshinweisen wird die
Migration möglicherweise noch erwähnt.

Um **Foundry-Prompt-Agenten**, **gehostete Agenten**, und die optionale
**Microsoft Copilot-Harness-** Laufzeit zu vergleichen, beginnen Sie mit [der Übersicht über Agententypen in Lektion 02
Übersicht](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
Das Harness ist eine Laufzeitoption für einen Prompt-Agenten und kein separater Agententyp;
es ist weiterhin eine Vorschau und wird nicht für Produktionsumgebungen empfohlen.

## Wählen Sie Ihren Lernpfad

Sie können den gesamten Kurs der Reihe nach durcharbeiten oder direkt zu einem Lernpfad springen, je nachdem, was Sie
entwickeln möchten.

| Wenn Ihr Ziel ist, ... | Beginnen Sie mit | Vertiefen Sie anschließend |
|-----------------------|------------|------------|
| zu verstehen, was Agenten sind | 01, 02, 03 | 04, 05, 06 |
| einen Agenten zu entwickeln, der Tools verwendet | 04 | 05, 07, 14 |
| einen RAG-basierten Agenten zu entwickeln | 05 | 04, 06, 12 |
| mehrstufige Workflows zu entwerfen | 07 | 08, 09, 14 |
| Multi-Agenten-Systeme zu verstehen | 08 | 07, 09, 11 |
| Agenten für den Produktionseinsatz vorzubereiten | 06, 10 | 12, 13, 16, 18 |
| Agenten auf Foundry bereitzustellen und zu skalieren | 10, 16 | 06, 13, 18 |
| lokale / Offline-first-Agenten zu entwickeln | 17 | 04, 05, 11 |
| Protokolle und Browserautomatisierung kennenzulernen | 11, 15 | 10, 18 |

Tipp: Wenn Sie noch keine Erfahrung mit Agenten haben, überspringen Sie die Lektionen 01–06 nicht. Sie vermitteln Ihnen die
Begriffe, die Sie für den restlichen Kurs benötigen.

## Leitfaden zu den einzelnen Lektionen

| Lektion | Lerninhalte | Das können Sie nach der Lektion ausprobieren |
|--------|----------------|---------------------------|
| [01 – Einführung in KI-Agenten](./01-intro-to-ai-agents/README.md) | Was einen Agenten von einem einfachen Chatbot unterscheidet. | Beschreiben Sie Ihre Demo-Idee als Agent und nicht nur als Chat-App. |
| [02 – Agenten-Frameworks](./02-explore-agentic-frameworks/README.md) | Wie Frameworks bei Modellen, Tools, Zustand und Workflows helfen und worin sich die Agententypen von Microsoft unterscheiden. | Entscheiden Sie, ob Ihre Demo einen prozessinternen Agenten, einen gespeicherten Prompt-Agenten, die Vorschau-Harness-Laufzeit oder einen gehosteten Agenten benötigt. |
| [03 – Entwurfsmuster für Agenten](./03-agentic-design-patterns/README.md) | Gängige Muster zum Entwerfen des Agentenverhaltens. | Skizzieren Sie die Nutzerreise, bevor Sie Code schreiben. |
| [04 – Tool-Nutzung](./04-tool-use/README.md) | Wie Agenten Tools aufrufen, um Daten abzurufen oder Aktionen auszuführen. | Definieren Sie ein Tool, das Ihr Demo-Agent benötigen würde. |
| [05 – Agentic RAG](./05-agentic-rag/README.md) | Wie Retrieval die Antworten von Agenten auf Dokumente oder Daten stützt. | Entscheiden Sie, welche Wissensquelle Ihre Demo durchsuchen soll. |
| [06 – Vertrauenswürdige Agenten](./06-building-trustworthy-agents/README.md) | Wie sich Schutzvorkehrungen, Aufsicht und sichereres Verhalten hinzufügen lassen. | Fügen Sie eine Regel hinzu, nach der der Agent zuerst den Nutzer fragen soll. |
| [07 – Entwurf von Planung](./07-planning-design/README.md) | Wie Agenten größere Ziele in kleinere Schritte zerlegen. | Schreiben Sie einen dreistufigen Plan für Ihre Demo-Anfrage. |
| [08 – Multi-Agenten-Entwurf](./08-multi-agent/README.md) | Wie sequenzielle Abhängigkeiten und nebenläufige Fan-out-/Fan-in-Workflows spezialisierte Agenten koordinieren. | Entscheiden Sie, ob Agenten unabhängig arbeiten können oder ob einer die Ausgabe eines anderen erhalten muss. |
| [09 – Metakognition](./09-metacognition/README.md) | Wie Agenten ihre eigene Ausgabe überprüfen und verbessern können. | Fügen Sie vor der Antwort des Agenten eine abschließende Selbstprüfung hinzu. |
| [10 – KI-Agenten in der Produktion](./10-ai-agents-production/README.md) | Was sich ändert, wenn ein Agent von der Demo in den Produktionseinsatz wechselt. | Notieren Sie, was Sie überwachen würden: Qualität, Kosten, Latenz und Fehler. |
| [11 – Agentenprotokolle](./11-agentic-protocols/README.md) | Wie MCP, A2A und NLWeb Agenten mit Tools, Daten und anderen Agenten verbinden. Die MCP-Beispiele verwenden das aktuelle Python SDK 2.x; der Workflow im Notebook läuft innerhalb eines Prozesses, und die Abhängigkeiten für A2A-Verbindungen zu entfernten Agenten sind optional. | Ermitteln Sie, wo ein Standardprotokoll die Integration vereinfachen könnte, und unterscheiden Sie die lokale Zusammenarbeit von der Kommunikation mit entfernten A2A-Agenten. |
| [12 – Kontext-Engineering](./12-context-engineering/README.md) | Wie sich Kontext auswählen, kürzen, isolieren und verwalten lässt. | Entscheiden Sie, was in den Prompt gehört und was nicht. |
| [13 – Agentenspeicher](./13-agent-memory/README.md) | Wie Agenten nützliche Informationen über mehrere Interaktionen hinweg speichern können. | Wählen Sie eine sichere Präferenz aus, die sich Ihre Demo merken könnte. |
| [14 – Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Framework-spezifische Bausteine für Agenten und Workflows sowie das Hosten von LangChain-/und LangGraph-Agenten auf Microsoft Foundry. | Ordnen Sie die Schritte Ihrer Demo den Konzepten des Frameworks zu. |
| [15 – Agenten zur Computerbedienung](./15-browser-use/README.md) | Wie Agenten mit Browser- oder Benutzeroberflächen interagieren können, einschließlich Praxisbeispielen wie Microsoft Project Opal. | Wählen Sie eine Browseraufgabe aus, für die weiterhin eine Bestätigung des Nutzers erforderlich sein sollte. |
| [16 – Bereitstellung skalierbarer Agenten](./16-deploying-scalable-agents/README.md) | Wie ein Agent vom Prototyp zu einer skalierbaren, beobachtbaren Produktionsbereitstellung auf Microsoft Foundry wird (gehostete Agenten, Modellrouting, Caching, Evaluierungsschranken, Rauchtests). | Notieren Sie, welche Aspekte für den Produktionseinsatz Ihrer Demo noch berücksichtigt werden müssen: Hosting, Routing, Kosten und Evaluierung. |
| [17 – Lokale KI-Agenten erstellen](./17-creating-local-ai-agents/README.md) | Wie sich lokale Agenten entwickeln lassen, die vollständig auf Ihrem Rechner mit Foundry Local und Qwen ausgeführt werden (lokale Tools, lokales RAG, lokales MCP). | Entscheiden Sie, welche Teile Ihrer Demo privat bleiben und lokal ausgeführt werden sollten. |
| [18 – KI-Agenten absichern](./18-securing-ai-agents/README.md) | Wie sich Aktionen von Agenten besser prüfbar und manipulationssicher gestalten lassen. | Entscheiden Sie, welche Aktionen Ihrer Demo protokolliert oder quittiert werden sollten. |

## Bereitgestellte Agenten mit Rauchtests überprüfen

Wenn Sie einen Agenten bereitstellen (Lektion 16), ist ein **Rauchtest** die kostengünstigste erste
Prüfung, ob die Bereitstellung tatsächlich antwortet. Dieses Repo enthält sofort ausführbare
Kataloge unter [tests/](./tests/README.md) für die bereitstellbaren Agenten aus den Lektionen
01, 04, 05 und 16, die mit der
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub
Action verbunden sind. Führen Sie sie nach der Bereitstellung des Agenten aus der Lektion über die Registerkarte **Actions** aus.
Rauchtests sind ein erster Prüfpunkt – Offline- und Online-Evaluierung in (den Lektionen 10 und 16)
zeigen Ihnen, wie *gut* der Agent ist.

## Wichtige Ideen einfach erklärt

### Tools

Ein Tool ist etwas, das der Agent aufrufen kann, um außerhalb des Modells Arbeit zu erledigen. Ein gutes Tool
hat einen eindeutigen Namen, eine klar abgegrenzte Aufgabe, typisierte Eingaben, eine vorhersehbare Ausgabe und eine sichere Möglichkeit,
Fehler zu behandeln.

Für die Kursassistent-Demo könnte ein Tool beispielsweise Folgendes leisten:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG und Wissen

Mit RAG kann der Agent Antworten anhand von Quellmaterial geben, statt zu raten. In diesem
Kurs könnten dazu README-Dateien der Lektionen, Codebeispiele oder externe
Ressourcen gehören, auf die in den Lektionen verwiesen wird.

Verwenden Sie RAG, wenn die Antwort auf Dokumenten, Daten oder aktuellen
Projektdateien basieren soll.

### Planung

Planung ist nützlich, wenn eine Anfrage mehrere Schritte umfasst. Halten Sie Pläne kurz und
so übersichtlich, dass Entwickler oder Nutzer sie prüfen können.

Für die Demo könnte ein Plan beispielsweise so aussehen:

1. Lektionen zur Verwendung von Tools finden.
2. Die relevantesten Lektionen zusammenfassen.
3. Eine Übungsaufgabe empfehlen.

### Kontext

Kontext ist das, was das Modell gerade sieht. Zu wenig Kontext kann dazu führen, dass der Agent
wichtige Details übersieht. Zu viel Kontext kann den Agenten langsamer und teurer machen
oder leichter verwirren.

Gutes Kontext-Engineering bedeutet, die passenden Informationen für den nächsten Modell-
aufruf auszuwählen.

### Speicher

Speicher enthält Informationen, die für später gesichert werden. Speichern Sie nicht alles. Speichern Sie Informationen
nur dann, wenn sie nützlich und sicher sind und sich leicht aktualisieren oder löschen lassen.

Nützlich sein könnte zum Beispiel die Erinnerung: „Der Lernende bevorzugt Python-Beispiele.“
Sensible personenbezogene Daten muss man sich in der Regel nicht merken.

### Evaluierung und Observability

Bei der Evaluierung geht es um die Frage: Hat der Agent das Richtige getan?

Bei der Observability geht es um die Frage: Können wir sehen, wie es dazu kam?

Behalten Sie bei Agenten in der Produktion Modellaufrufe, Tool-Aufrufe und abgerufenen Kontext im Blick,
ebenso wie Latenz, Kosten, Fehler und Nutzerfeedback.

### Vertrauen und Sicherheit

Vertrauenswürdige Agenten brauchen mehr als einen hilfreichen Prompt. Verwenden Sie Tools mit den geringstmöglichen Berechtigungen,
holen Sie bei Aktionen mit großer Wirkung die Zustimmung eines Menschen ein, schwärzen Sie bei Bedarf Daten und erstellen Sie Protokolle oder
Belege für Aktionen, die nachvollziehbar sein müssen.

## Eine 15-minütige Wiederholungsroutine

Wenden Sie nach jeder Lektion diese Routine an:

1. **Fassen Sie die Lektion in einem Satz zusammen.**
2. **Benennen Sie die neue Fähigkeit des Agenten.** Zum Beispiel: Tool-Nutzung, Retrieval,
   Planung, Gedächtnis, Observability oder Sicherheit.
3. **Ergänzen Sie sie in der Demo des Kursassistenten.** Was ändert sich dadurch jetzt in der Demo?
4. **Ermitteln Sie das Risiko.** Was könnte schiefgehen, wenn diese Fähigkeit missbraucht wird?
5. **Formulieren Sie eine Testfrage.** Wie würden Sie überprüfen, ob sich der Agent angemessen verhält?

## Kurzer Selbsttest

Beantworten Sie vor dem Weitermachen diese Fragen:

1. Was kann ein Agent, was ein gewöhnlicher Chatbot nicht selbstständig kann?
2. Welches Tool braucht Ihr Agent zuerst und warum?
3. Welche Wissensquelle sollte die Antwort des Agenten untermauern?
4. Welcher Kontext sollte in den nächsten Modellaufruf aufgenommen werden?
5. Woran sollte sich der Agent erinnern und was sollte er nicht speichern?
6. Wann sollte der Agent die Zustimmung eines Menschen einholen?
7. Welche Protokolle, Traces oder Belege würden Ihnen später beim Debuggen oder Überprüfen des Agenten helfen?

## Vorgeschlagene Abschlussübung

Bauen Sie am Ende des Kurses einen kleinen Agenten, der Lernenden dabei hilft, sich in diesem
Repository zurechtzufinden.

Mindestversion:

- Ein Thema von der Nutzerin oder dem Nutzer entgegennehmen.
- Die relevantesten Lektionen finden.
- Zusammenfassen, was zuerst gelesen werden sollte.
- Eine praktische Übungsaufgabe vorschlagen.
- Anzeigen, welche Lektiondateien oder Links verwendet wurden.

Erweiterte Version:

- Die bevorzugte Programmiersprache der lernenden Person speichern.
- Vor der Antwort einen einfachen Plan verwenden.
- Vor der endgültigen Antwort einen Selbsttest durchführen.
- Tool-Aufrufe und abgerufene Quellen protokollieren.
- Vor dem Öffnen des Browsers oder dem Ausführen von UI-Automatisierungsaufgaben um Bestätigung bitten.

So erhalten Sie eine kleine, aber realistische Möglichkeit, Tools, RAG, Planung,
Kontext, Gedächtnis, Observability und Vertrauen in einem Projekt praktisch anzuwenden.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->