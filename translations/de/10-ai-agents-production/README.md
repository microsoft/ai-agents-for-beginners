# KI-Agenten in der Produktion: Beobachtbarkeit & Evaluierung

[![KI-Agenten in der Produktion](../../../translated_images/de/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Wenn KI-Agenten von experimentellen Prototypen zu realen Anwendungen übergehen, wird es wichtig, ihr Verhalten zu verstehen, ihre Leistung zu überwachen und ihre Ausgaben systematisch zu bewerten.

## Lernziele

Nach Abschluss dieser Lektion wissen Sie, wie Sie Folgendes umsetzen bzw. verstehen:
- Grundlegende Konzepte der Beobachtbarkeit und Evaluierung von Agenten
- Techniken zur Verbesserung der Leistung, Kosten und Effektivität von Agenten
- Was und wie Sie Ihre KI-Agenten systematisch evaluieren sollten
- Wie Sie die Kosten beim Einsatz von KI-Agenten in der Produktion kontrollieren
- Wie Sie mit Microsoft Agent Framework erstellte Agenten instrumentieren

Ziel ist es, Ihnen das Wissen zu vermitteln, mit dem Sie Ihre „Blackbox“-Agenten in transparente, verwaltbare und zuverlässige Systeme verwandeln können.

_**Hinweis:** Es ist wichtig, sichere und vertrauenswürdige KI-Agenten bereitzustellen. Sehen Sie sich auch die Lektion [Vertrauenswürdige KI-Agenten erstellen](../06-building-trustworthy-agents/README.md) an._

## Traces und Spans

Beobachtbarkeitstools wie [Langfuse](https://langfuse.com/) oder [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) stellen Agentenläufe üblicherweise als Traces und Spans dar.

- **Trace** steht für eine vollständige Agentenaufgabe vom Anfang bis zum Ende (z. B. die Bearbeitung einer Benutzeranfrage).
- **Spans** sind einzelne Schritte innerhalb des Traces (z. B. der Aufruf eines Sprachmodells oder das Abrufen von Daten).

![Trace-Baum in Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Ohne Beobachtbarkeit kann sich ein KI-Agent wie eine „Blackbox“ anfühlen – sein interner Zustand und seine Schlussfolgerungen sind undurchsichtig, was die Diagnose von Problemen oder die Optimierung der Leistung erschwert. Mit Beobachtbarkeit werden Agenten zu „Glasboxen“, die Transparenz bieten. Diese ist entscheidend, um Vertrauen aufzubauen und sicherzustellen, dass sie wie vorgesehen funktionieren. 

## Warum Beobachtbarkeit in Produktionsumgebungen wichtig ist

Der Übergang von KI-Agenten in Produktionsumgebungen bringt neue Herausforderungen und Anforderungen mit sich. Beobachtbarkeit ist kein „nettes Extra“ mehr, sondern eine entscheidende Fähigkeit:

*   **Debugging und Ursachenanalyse**: Wenn ein Agent ausfällt oder eine unerwartete Ausgabe erzeugt, liefern Beobachtbarkeitstools die erforderlichen Traces, um die Fehlerquelle genau zu bestimmen. Dies ist besonders wichtig bei komplexen Agenten, bei denen mehrere LLM-Aufrufe, Tool-Interaktionen und bedingte Logik eine Rolle spielen können.
*   **Latenz- und Kostenmanagement**: KI-Agenten sind häufig auf LLMs und andere externe APIs angewiesen, die pro Token oder Aufruf abgerechnet werden. Beobachtbarkeit ermöglicht die präzise Nachverfolgung dieser Aufrufe und hilft dabei, Vorgänge zu erkennen, die übermäßig langsam oder teuer sind. So können Teams Prompts optimieren, effizientere Modelle auswählen oder Workflows neu gestalten, um Betriebskosten zu steuern und eine gute Benutzererfahrung sicherzustellen.
*   **Vertrauen, Sicherheit und Compliance**: In vielen Anwendungen ist es wichtig sicherzustellen, dass sich Agenten sicher und ethisch verhalten. Beobachtbarkeit bietet einen Prüfpfad der Aktionen und Entscheidungen von Agenten. Damit lassen sich Probleme wie Prompt-Injection, die Erzeugung schädlicher Inhalte oder der unsachgemäße Umgang mit personenbezogenen Daten (PII) erkennen und beheben. Beispielsweise können Sie Traces überprüfen, um zu verstehen, warum ein Agent eine bestimmte Antwort gegeben oder ein bestimmtes Tool verwendet hat.
*   **Kontinuierliche Verbesserungsschleifen**: Beobachtbarkeitsdaten bilden die Grundlage eines iterativen Entwicklungsprozesses. Durch die Überwachung der Leistung von Agenten in der realen Welt können Teams Verbesserungsmöglichkeiten erkennen, Daten für die Feinabstimmung von Modellen sammeln und die Auswirkungen von Änderungen überprüfen. Dadurch entsteht eine Rückkopplungsschleife, in der Erkenntnisse aus der Online-Evaluierung in der Produktion die Offline-Experimente und -Verfeinerungen beeinflussen und so zu einer stetig besseren Agentenleistung führen.

## Wichtige nachzuverfolgende Metriken

Um das Verhalten von Agenten zu überwachen und zu verstehen, sollten verschiedene Metriken und Signale nachverfolgt werden. Die konkreten Metriken hängen zwar möglicherweise vom Zweck des Agenten ab, einige sind jedoch universell wichtig.

Hier sind einige der gängigsten Metriken, die Beobachtbarkeitstools überwachen:

**Latenz:** Wie schnell antwortet der Agent? Lange Wartezeiten beeinträchtigen die Benutzererfahrung. Sie sollten die Latenz für Aufgaben und einzelne Schritte messen, indem Sie Agentenläufe mit Traces nachverfolgen. Beispielsweise ließe sich ein Agent, der für alle Modellaufrufe 20 Sekunden benötigt, durch ein schnelleres Modell oder parallele Modellaufrufe beschleunigen.

**Kosten:** Wie hoch sind die Kosten pro Agentenlauf? KI-Agenten sind auf LLM-Aufrufe angewiesen, die pro Token abgerechnet werden, oder auf externe APIs. Häufige Tool-Nutzung oder mehrere Prompts können die Kosten rasch in die Höhe treiben. Wenn ein Agent beispielsweise fünfmal ein LLM aufruft, um die Qualität nur geringfügig zu verbessern, müssen Sie abwägen, ob die Kosten gerechtfertigt sind oder ob Sie die Anzahl der Aufrufe reduzieren oder ein günstigeres Modell verwenden könnten. Echtzeitüberwachung kann auch dabei helfen, unerwartete Spitzen zu erkennen (z. B. Fehler, die übermäßig viele API-Aufrufschleifen verursachen).

**Anfragefehler:** Bei wie vielen Anfragen ist der Agent fehlgeschlagen? Dazu können API-Fehler oder fehlgeschlagene Tool-Aufrufe gehören. Um Ihren Agenten in der Produktion robuster gegenüber solchen Fehlern zu machen, können Sie anschließend Fallbacks oder Wiederholungsversuche einrichten. Wenn beispielsweise LLM-Anbieter A nicht verfügbar ist, wechseln Sie als Ausweichlösung zu LLM-Anbieter B.

**Benutzerfeedback:** Direkte Benutzerbewertungen liefern wertvolle Erkenntnisse. Dazu können ausdrückliche Bewertungen (👍 Daumen hoch/👎 Daumen runter, ⭐ 1–5 Sterne) oder schriftliche Kommentare gehören. Durchgehend negatives Feedback sollte Sie aufhorchen lassen, denn es ist ein Zeichen dafür, dass der Agent nicht wie erwartet funktioniert. 

**Implizites Benutzerfeedback:** Das Verhalten der Benutzer liefert indirektes Feedback, auch ohne ausdrückliche Bewertungen. Dazu können sofortige Umformulierungen von Fragen, wiederholte Anfragen oder das Klicken auf eine Schaltfläche zum erneuten Versuch gehören. Wenn Sie beispielsweise feststellen, dass Benutzer wiederholt dieselbe Frage stellen, ist dies ein Zeichen dafür, dass der Agent nicht wie erwartet funktioniert.

**Genauigkeit:** Wie oft erzeugt der Agent korrekte oder erwünschte Ausgaben? Die Definition von Genauigkeit variiert (z. B. Korrektheit bei der Problemlösung, Genauigkeit beim Informationsabruf, Benutzerzufriedenheit). Der erste Schritt besteht darin, festzulegen, woran der Erfolg Ihres Agenten zu erkennen ist. Sie können die Genauigkeit mithilfe automatisierter Prüfungen, Evaluierungswerten oder Kennzeichnungen zum Aufgabenabschluss nachverfolgen. Beispielsweise können Traces als „erfolgreich“ oder „fehlgeschlagen“ markiert werden. 

**Metriken für automatisierte Evaluierungen:** Sie können auch automatisierte Evaluierungen einrichten. Beispielsweise können Sie ein LLM verwenden, um die Ausgabe des Agenten zu bewerten, etwa ob sie hilfreich, korrekt oder nicht hilfreich ist. Es gibt außerdem mehrere Open-Source-Bibliotheken, mit denen sich verschiedene Aspekte des Agenten bewerten lassen. Zum Beispiel [RAGAS](https://docs.ragas.io/) für RAG-Agenten oder [LLM Guard](https://github.com/protectai/llm-guard), um schädliche Sprache oder Prompt-Injection zu erkennen. 

In der Praxis bietet eine Kombination dieser Metriken den umfassendsten Überblick über den Zustand eines KI-Agenten. In diesem Kapitel zeigen wir Ihnen in einem [Beispielnotebook](./code_samples/10-expense_claim-demo.ipynb), wie diese Metriken in realen Beispielen aussehen. Zunächst lernen wir jedoch den typischen Ablauf einer Evaluierung kennen.

## Instrumentieren Sie Ihren Agenten

Um Tracing-Daten zu sammeln, müssen Sie Ihren Code instrumentieren. Ziel ist es, den Agentencode so zu instrumentieren, dass er Traces und Metriken ausgibt, die von einer Beobachtbarkeitsplattform erfasst, verarbeitet und visualisiert werden können.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) hat sich als Branchenstandard für die LLM-Beobachtbarkeit etabliert. Es stellt eine Reihe von APIs, SDKs und Tools zum Erzeugen, Erfassen und Exportieren von Telemetriedaten bereit. 

Es gibt viele Instrumentierungsbibliotheken, die bestehende Agentenframeworks umschließen und den Export von OpenTelemetry-Spans an ein Beobachtbarkeitstool erleichtern. Microsoft Agent Framework ist nativ in OpenTelemetry integriert. Unten sehen Sie ein Beispiel für die Instrumentierung eines MAF-Agenten:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Das [Beispielnotebook](./code_samples/10-expense_claim-demo.ipynb) in diesem Kapitel zeigt, wie Sie Ihren MAF-Agenten instrumentieren.

**Manuelle Span-Erstellung:** Instrumentierungsbibliotheken bieten zwar eine gute Grundlage, oft werden jedoch detailliertere oder benutzerdefinierte Informationen benötigt. Sie können manuell Spans erstellen, um eigene Anwendungslogik hinzuzufügen. Noch wichtiger ist, dass sie automatisch oder manuell erstellte Spans mit benutzerdefinierten Attributen (auch Tags oder Metadaten genannt) anreichern können. Diese Attribute können geschäftsspezifische Daten, Zwischenergebnisse oder beliebigen Kontext enthalten, der für das Debugging oder die Analyse hilfreich sein kann, z. B. `user_id`, `session_id` oder `model_version`.

Beispiel für die manuelle Erstellung von Traces und Spans mit dem [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Agentenevaluierung

Die Beobachtbarkeit liefert uns Metriken, doch bei der Evaluierung werden diese Daten analysiert (und Tests durchgeführt), um festzustellen, wie gut ein KI-Agent funktioniert und wie er verbessert werden kann. Mit anderen Worten: Wie nutzen Sie diese Traces und Metriken, um den Agenten zu beurteilen und Entscheidungen zu treffen? 

Regelmäßige Evaluierungen sind wichtig, weil KI-Agenten oft nichtdeterministisch sind und sich weiterentwickeln können (durch Aktualisierungen oder ein verändertes Modellverhalten). Ohne Evaluierungen wüssten Sie nicht, ob Ihr „intelligenter Agent“ seine Aufgabe tatsächlich gut erledigt oder ob seine Leistung nachgelassen hat.

Für KI-Agenten gibt es zwei Kategorien von Evaluierungen: **Online-Evaluierung** und **Offline-Evaluierung**. Beide sind wertvoll und ergänzen einander. Üblicherweise beginnen wir mit der Offline-Evaluierung, da sie der mindestens erforderliche Schritt vor der Bereitstellung eines Agenten ist.

### Offline-Evaluierung

![Datensatzeinträge in Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Dabei wird der Agent in einer kontrollierten Umgebung evaluiert, üblicherweise anhand von Testdatensätzen statt mit Live-Anfragen von Benutzern. Sie verwenden kuratierte Datensätze, bei denen Sie die erwartete Ausgabe oder das korrekte Verhalten kennen, und lassen Ihren Agenten dann diese Fälle bearbeiten. 

Wenn Sie beispielsweise einen Agenten für mathematische Textaufgaben entwickelt haben, könnten Sie einen [Testdatensatz](https://huggingface.co/datasets/openai/gsm8k) mit 100 Aufgaben und bekannten Antworten verwenden. Offline-Evaluierungen werden häufig während der Entwicklung durchgeführt (und können Teil von CI/CD-Pipelines sein), um Verbesserungen zu überprüfen oder Regressionen zu verhindern. Ihr Vorteil ist, dass sie **wiederholbar sind und eindeutige Genauigkeitsmetriken liefern, da Ihnen die Sollwerte bekannt sind**. Sie könnten außerdem Benutzeranfragen simulieren und die Antworten des Agenten mit idealen Antworten vergleichen oder wie oben beschrieben automatisierte Metriken verwenden. 

Die größte Herausforderung bei Offline-Evaluierungen besteht darin, sicherzustellen, dass Ihr Testdatensatz umfassend und aktuell bleibt. Der Agent kann bei einem festen Testsatz gut abschneiden, in der Produktion jedoch auf ganz andere Anfragen stoßen. Halten Sie Testdatensätze daher mit neuen Sonderfällen und Beispielen aktuell, die reale Szenarien widerspiegeln. Eine Mischung aus kleinen „Rauchtests“ und umfangreicheren Evaluierungssätzen ist nützlich: kleine Sätze für schnelle Prüfungen und größere Sätze für umfassendere Leistungsmetriken.

### Online-Evaluierung 

![Übersicht der Beobachtbarkeitsmetriken](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Damit ist die Evaluierung des Agenten in einer Live-Umgebung unter realen Bedingungen gemeint, also während der tatsächlichen Nutzung in der Produktion. Bei der Online-Evaluierung wird die Leistung des Agenten anhand realer Interaktionen mit Benutzern überwacht und werden die Ergebnisse kontinuierlich analysiert. 

Beispielsweise könnten Sie Erfolgsraten, Benutzerzufriedenheitswerte oder andere Metriken im Live-Traffic nachverfolgen. Der Vorteil der Online-Evaluierung ist, dass sie **Dinge erfasst, die Sie in einer Testumgebung vielleicht nicht vorhersehen** – Sie können eine Modellverschiebung im Laufe der Zeit beobachten (wenn die Effektivität des Agenten mit der Veränderung der Eingabemuster abnimmt) und unerwartete Anfragen oder Situationen erkennen, die nicht in Ihren Testdaten enthalten waren. So erhalten Sie ein wirklichkeitsgetreues Bild davon, wie sich der Agent in der Praxis verhält. 

Bei der Online-Evaluierung werden häufig implizites und ausdrückliches Benutzerfeedback gesammelt, wie bereits besprochen, und möglicherweise Schatten- oder A/B-Tests durchgeführt (bei denen eine neue Agentenversion parallel ausgeführt und mit der alten verglichen wird). Die Herausforderung besteht darin, dass es schwierig sein kann, zuverlässige Kennzeichnungen oder Bewertungen für Live-Interaktionen zu erhalten – möglicherweise sind Sie auf Benutzerfeedback oder nachgelagerte Metriken angewiesen (z. B. darauf, ob der Benutzer auf das Ergebnis geklickt hat). 

### Die beiden Evaluierungsarten kombinieren

Online- und Offline-Evaluierungen schließen einander nicht aus, sondern ergänzen sich sehr gut. Erkenntnisse aus der Online-Überwachung (z. B. neue Arten von Benutzeranfragen, bei denen der Agent schlecht abschneidet) können dazu verwendet werden, Offline-Testdatensätze zu erweitern und zu verbessern. Umgekehrt können Agenten, die bei Offline-Tests gut abschneiden, mit größerer Zuversicht bereitgestellt und online überwacht werden. 

Tatsächlich setzen viele Teams auf einen Kreislauf: 

_offline evaluieren -> bereitstellen -> online überwachen -> neue Fehlerfälle sammeln -> dem Offline-Datensatz hinzufügen -> Agent verfeinern -> wiederholen_.

## Häufige Probleme

Bei der Bereitstellung von KI-Agenten in der Produktion können verschiedene Herausforderungen auftreten. Hier sind einige häufige Probleme und mögliche Lösungen:

| **Problem**    | **Mögliche Lösung**   |
| ------------- | ------------------ |
| KI-Agent führt Aufgaben nicht konsistent aus | - Verfeinern Sie den Prompt für den KI-Agenten und formulieren Sie die Ziele klar.<br>- Ermitteln Sie, ob es hilfreich wäre, die Aufgaben in Teilaufgaben aufzuteilen und von mehreren Agenten bearbeiten zu lassen. |
| KI-Agent gerät in Endlosschleifen  | - Stellen Sie klare Abbruchbedingungen auf, damit der Agent weiß, wann er den Prozess beenden soll.<br>- Verwenden Sie für komplexe Aufgaben, die Schlussfolgerungen und Planung erfordern, ein größeres Modell, das auf Schlussfolgerungsaufgaben spezialisiert ist. |
| Tool-Aufrufe des KI-Agenten funktionieren nicht gut   | - Testen und überprüfen Sie die Ausgabe des Tools außerhalb des Agentensystems.<br>- Verfeinern Sie die definierten Parameter, Prompts und Namen der Tools.  |
| Multi-Agent-System funktioniert nicht konsistent | - Verfeinern Sie die Prompts für jeden Agenten, damit sie spezifisch sind und sich klar voneinander unterscheiden.<br>- Erstellen Sie ein hierarchisches System mit einem „Routing“- oder Controller-Agenten, der entscheidet, welcher Agent der richtige ist. |

Viele dieser Probleme lassen sich mit eingerichteter Beobachtbarkeit effektiver erkennen. Die zuvor besprochenen Traces und Metriken helfen dabei, genau festzustellen, an welcher Stelle im Agentenworkflow Probleme auftreten. Dadurch werden Debugging und Optimierung wesentlich effizienter.

## Kosten verwalten

Hier sind einige Strategien zur Verwaltung der Kosten für die Bereitstellung von KI-Agenten in der Produktion:

**Kleinere Modelle verwenden:** Kleine Sprachmodelle (SLMs) können sich bei bestimmten agentischen Anwendungsfällen gut bewähren und die Kosten erheblich senken. Wie bereits erwähnt, lässt sich am besten ermitteln, wie gut ein SLM für Ihren Anwendungsfall geeignet ist, indem Sie ein Evaluierungssystem aufbauen, mit dem Sie seine Leistung im Vergleich zu größeren Modellen bestimmen und vergleichen können. Erwägen Sie den Einsatz von SLMs für einfachere Aufgaben wie die Klassifizierung von Absichten oder die Extraktion von Parametern, während Sie größere Modelle komplexen Schlussfolgerungen vorbehalten.

**Ein Routing-Modell verwenden:** Eine ähnliche Strategie besteht darin, verschiedene Modelle und Größen einzusetzen. Sie können ein LLM/SLM oder eine serverlose Funktion verwenden, um Anfragen je nach Komplexität an die am besten geeigneten Modelle weiterzuleiten. So lassen sich die Kosten senken und gleichzeitig die Leistung bei den jeweiligen Aufgaben sicherstellen. Leiten Sie beispielsweise einfache Anfragen an kleinere, schnellere Modelle weiter und verwenden Sie teure große Modelle nur für komplexe Schlussfolgerungsaufgaben.

**Antworten zwischenspeichern:** Häufige Anfragen und Aufgaben zu ermitteln und die Antworten bereitzustellen, bevor sie Ihr agentisches System durchlaufen, ist eine gute Möglichkeit, die Anzahl ähnlicher Anfragen zu verringern. Sie können sogar einen Ablauf implementieren, der mithilfe einfacherer KI-Modelle ermittelt, wie ähnlich eine Anfrage den zwischengespeicherten Anfragen ist. Diese Strategie kann die Kosten bei häufig gestellten Fragen oder gängigen Workflows erheblich senken.

## Sehen wir uns an, wie das in der Praxis funktioniert

Um das [Foundry-Evaluierungsnotebook](./code_samples/10-python-agent-framework.ipynb) auszuführen, schließen Sie die [Kurseinrichtung](../00-course-setup/README.md#verify-your-setup) ab. Der Evaluator verwendet dieselbe Modellbereitstellung und benötigt keinen externen Telemetriedienst.

Im [Beispielnotebook dieses Abschnitts](./code_samples/10-expense_claim-demo.ipynb) sehen wir uns Beispiele dafür an, wie wir Beobachtbarkeitstools zum Überwachen und Evaluieren unseres Agenten einsetzen können.


### Haben Sie noch Fragen zu KI-Agenten in der Produktion?

Treten Sie dem [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) bei, um andere Lernende kennenzulernen, an Sprechstunden teilzunehmen und Antworten auf Ihre Fragen zu KI-Agenten zu erhalten.

## Vorherige Lektion

[Metakognitives Entwurfsmuster](../09-metacognition/README.md)

## Nächste Lektion

[Agentische Protokolle](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->