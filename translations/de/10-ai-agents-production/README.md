# KI-Agenten in der Produktion: Beobachtbarkeit und Evaluation

[![KI-Agenten in der Produktion](../../../translated_images/de/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Wenn KI-Agenten von experimentellen Prototypen zu Anwendungen in der Praxis werden, wird es wichtig, ihr Verhalten zu verstehen, ihre Leistung zu überwachen und ihre Ausgaben systematisch zu bewerten.

## Lernziele

Nach Abschluss dieser Lektion wissen Sie, wie Sie/Folgendes verstehen können:
- Grundlegende Konzepte der Beobachtbarkeit und Evaluation von Agenten
- Techniken zur Verbesserung der Leistung, der Kosten und der Effektivität von Agenten
- Was und wie Sie Ihre KI-Agenten systematisch bewerten
- Wie Sie die Kosten bei der Bereitstellung von KI-Agenten in der Produktion kontrollieren
- Wie Sie mit dem Microsoft Agent Framework erstellte Agenten instrumentieren

Ziel ist es, Ihnen das Wissen zu vermitteln, mit dem Sie Ihre „Blackbox“-Agenten in transparente, verwaltbare und zuverlässige Systeme verwandeln können.

_**Hinweis:** Es ist wichtig, sichere und vertrauenswürdige KI-Agenten bereitzustellen. Sehen Sie sich auch die Lektion [Vertrauenswürdige KI-Agenten erstellen](../06-building-trustworthy-agents/README.md) an._

## Traces und Spans

Beobachtbarkeitstools wie [Langfuse](https://langfuse.com/) oder [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) stellen Agentenläufe üblicherweise als Traces und Spans dar.

- **Trace** steht für eine vollständige Agentenaufgabe vom Anfang bis zum Ende (z. B. die Bearbeitung einer Nutzeranfrage).
- **Spans** sind einzelne Schritte innerhalb des Traces (z. B. ein Sprachmodell aufzurufen oder Daten abzurufen).

![Trace-Baum in Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Ohne Beobachtbarkeit kann ein KI-Agent wie eine „Blackbox“ wirken – sein interner Zustand und seine Schlussfolgerungen sind undurchsichtig, wodurch sich Probleme nur schwer diagnostizieren und die Leistung nur schwer optimieren lassen. Mit Beobachtbarkeit werden Agenten zu „Glasboxen“, die Transparenz bieten. Diese ist entscheidend, um Vertrauen aufzubauen und sicherzustellen, dass sie wie vorgesehen funktionieren. 

## Warum Beobachtbarkeit in Produktionsumgebungen wichtig ist

Die Überführung von KI-Agenten in Produktionsumgebungen bringt neue Herausforderungen und Anforderungen mit sich. Beobachtbarkeit ist kein „nettes Extra“ mehr, sondern eine entscheidende Fähigkeit:

*   **Debugging und Ursachenanalyse**: Wenn ein Agent fehlschlägt oder eine unerwartete Ausgabe erzeugt, liefern Beobachtbarkeitstools die Traces, die zum Auffinden der Fehlerquelle benötigt werden. Das ist besonders wichtig bei komplexen Agenten, bei denen mehrere LLM-Aufrufe, Tool-Interaktionen und bedingte Abläufe eine Rolle spielen können.
*   **Latenz- und Kostenmanagement**: KI-Agenten sind häufig auf LLMs und andere externe APIs angewiesen, deren Abrechnung pro Token oder Aufruf erfolgt. Beobachtbarkeit ermöglicht die präzise Erfassung dieser Aufrufe und hilft dabei, Vorgänge zu identifizieren, die übermäßig langsam oder teuer sind. So können Teams Prompts optimieren, effizientere Modelle auswählen oder Workflows neu gestalten, um Betriebskosten zu verwalten und eine gute Nutzererfahrung sicherzustellen.
*   **Vertrauen, Sicherheit und Compliance**: In vielen Anwendungen ist es wichtig, sicherzustellen, dass sich Agenten sicher und ethisch verhalten. Beobachtbarkeit stellt einen Prüfpfad der Aktionen und Entscheidungen eines Agenten bereit. Damit lassen sich Probleme wie Prompt-Injection, die Erzeugung schädlicher Inhalte oder der unsachgemäße Umgang mit personenbezogenen Daten (PII)erkennen und eindämmen. Sie können beispielsweise Traces prüfen, um nachzuvollziehen, warum ein Agent eine bestimmte Antwort gegeben oder ein bestimmtes Tool verwendet hat.
*   **Kontinuierliche Verbesserungszyklen**: Beobachtbarkeitsdaten bilden die Grundlage für einen iterativen Entwicklungsprozess. Indem Teams die Leistung von Agenten in der Praxis überwachen, können sie Verbesserungsmöglichkeiten erkennen, Daten zur Feinabstimmung von Modellen sammeln und die Auswirkungen von Änderungen überprüfen. So entsteht eine Feedbackschleife, in der Erkenntnisse aus der Produktion durch Online-Evaluation in Offline-Experimente und Verfeinerungen einfließen und die Leistung der Agenten schrittweise verbessern.

## Wichtige zu verfolgende Metriken

Um das Verhalten von Agenten zu überwachen und zu verstehen, sollten verschiedene Metriken und Signale erfasst werden. Welche Metriken relevant sind, hängt zwar möglicherweise vom Zweck des Agenten ab, einige sind jedoch allgemein wichtig.

Hier sind einige der häufigsten Metriken, die Beobachtbarkeitstools überwachen:

**Latenz:** Wie schnell antwortet der Agent? Lange Wartezeiten beeinträchtigen die Nutzererfahrung. Sie sollten die Latenz von Aufgaben und einzelnen Schritten messen, indem Sie Agentenläufe nachverfolgen. Ein Agent, der beispielsweise für alle Modellaufrufe 20 Sekunden benötigt, ließe sich durch ein schnelleres Modell oder parallele Modellaufrufe beschleunigen.

**Kosten:** Wie hoch sind die Kosten pro Agentenlauf? Für LLM-Aufrufe und externe APIs, auf die KI-Agenten angewiesen sind, wird pro Token oder Aufruf abgerechnet. Häufige Tool-Nutzung oder mehrere Prompts können die Kosten schnell in die Höhe treiben. Wenn ein Agent beispielsweise fünfmal ein LLM aufruft, um die Qualität nur geringfügig zu verbessern, müssen Sie prüfen, ob die Kosten gerechtfertigt sind oder ob Sie die Zahl der Aufrufe reduzieren oder ein günstigeres Modell verwenden könnten. Echtzeitüberwachung kann auch dabei helfen, unerwartete Spitzen zu erkennen (z. B. Fehler, die übermäßige API-Aufrufschleifen verursachen).

**Anfragefehler:** Wie viele Anfragen sind beim Agenten fehlgeschlagen? Dazu können API-Fehler oder fehlgeschlagene Tool-Aufrufe gehören. Um Ihren Agenten in der Produktion robuster gegen solche Fehler zu machen, können Sie Fallbacks oder Wiederholungsversuche einrichten. Wenn beispielsweise LLM-Anbieter A nicht verfügbar ist, wechseln Sie als Backup zu LLM-Anbieter B.

**Nutzerfeedback:** Direkte Nutzerbewertungen liefern wertvolle Erkenntnisse. Dazu können ausdrückliche Bewertungen gehören (👍 Daumen hoch/👎 Daumen runter, ⭐ 1–5 Sterne) oder textuelle Kommentare. Stetig negatives Feedback sollte Sie alarmieren, da es darauf hindeutet, dass der Agent nicht wie erwartet funktioniert. 

**Implizites Nutzerfeedback:** Das Verhalten von Nutzern liefert auch ohne ausdrückliche Bewertungen indirektes Feedback. Dazu können unmittelbar umformulierte Fragen, wiederholte Anfragen oder das Klicken auf eine Schaltfläche zum erneuten Versuch gehören. Wenn Nutzer beispielsweise wiederholt dieselbe Frage stellen, deutet dies darauf hin, dass der Agent nicht wie erwartet funktioniert.

**Genauigkeit:** Wie oft erzeugt der Agent korrekte oder erwünschte Ausgaben? Die Definition von Genauigkeit variiert (z. B. Korrektheit bei der Problemlösung, Genauigkeit beim Informationsabruf, Nutzerzufriedenheit). Der erste Schritt besteht darin, festzulegen, woran sich der Erfolg Ihres Agenten erkennen lässt. Sie können die Genauigkeit anhand automatisierter Prüfungen, Evaluationsbewertungen oder Kennzeichnungen zum Aufgabenabschluss verfolgen. Markieren Sie Traces beispielsweise als „erfolgreich“ oder „fehlgeschlagen“. 

**Automatisierte Evaluationsmetriken:** Sie können auch automatisierte Evaluationen einrichten. Beispielsweise können Sie ein LLM verwenden, um die Ausgabe des Agenten zu bewerten, etwa ob sie hilfreich und korrekt ist. Es gibt außerdem mehrere Open-Source-Bibliotheken, mit denen sich verschiedene Aspekte des Agenten bewerten lassen. Zum Beispiel [RAGAS](https://docs.ragas.io/) für RAG-Agenten oder [LLM Guard](https://github.com/protectai/llm-guard) zum Erkennen schädlicher Sprache oder von Prompt-Injection. 

In der Praxis deckt eine Kombination dieser Metriken den Zustand eines KI-Agenten am besten ab. In diesem Kapitel [Beispielnotizbuch](./code_samples/10-expense_claim-demo.ipynb)zeigen wir Ihnen anhand konkreter Beispiele, wie diese Metriken aussehen. Zunächst lernen wir jedoch den typischen Ablauf einer Evaluation kennen.

## Ihren Agenten instrumentieren

Um Tracing-Daten zu erfassen, müssen Sie Ihren Code instrumentieren. Ziel ist es, den Agentencode so zu instrumentieren, dass er Traces und Metriken ausgibt, die von einer Beobachtbarkeitsplattform erfasst, verarbeitet und visualisiert werden können.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) hat sich als Industriestandard für die Beobachtbarkeit von LLMs etabliert. Es stellt eine Reihe von APIs, SDKs und Tools zum Erzeugen, Sammeln und Exportieren von Telemetriedaten bereit. 

Es gibt viele Instrumentierungsbibliotheken, die bestehende Agenten-Frameworks umschließen und den Export von OpenTelemetry-Spans an ein Beobachtbarkeitstool erleichtern. Das Microsoft Agent Framework ist nativ in OpenTelemetry integriert. Im Folgenden sehen Sie ein Beispiel für die Instrumentierung eines MAF-Agenten:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Das [Beispielnotizbuch](./code_samples/10-expense_claim-demo.ipynb) in diesem Kapitel zeigt, wie Sie Ihren MAF-Agenten instrumentieren.

**Manuelle Span-Erstellung:** Instrumentierungsbibliotheken bieten zwar eine gute Grundlage, doch häufig werden detailliertere oder benutzerdefinierte Informationen benötigt. Sie können Spans manuell erstellen, um benutzerdefinierte Anwendungslogik hinzuzufügen. Noch wichtiger ist, dass Sie automatisch oder manuell erstellte Spans mit benutzerdefinierten Attributen anreichern können (auch als Tags oder Metadaten bezeichnet). Zu diesen Attributen können geschäftsspezifische Daten, Zwischenberechnungen oder beliebiger Kontext gehören, der für Debugging oder Analysen nützlich sein könnte, z. B. `user_id`, `session_id`oder `model_version`.

Beispiel für die manuelle Erstellung von Traces und Spans mit dem [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Agenten-Evaluation

Beobachtbarkeit liefert uns Metriken, aber Evaluation ist der Prozess, diese Daten zu analysieren (und Tests durchzuführen) um festzustellen, wie gut ein KI-Agent funktioniert und wie er verbessert werden kann. Anders gesagt: Wie verwenden Sie diese Traces und Metriken, um den Agenten zu beurteilen und Entscheidungen zu treffen? 

Regelmäßige Evaluation ist wichtig, weil KI-Agenten häufig nicht deterministisch sind und sich verändern können (etwa durch Updates oder ein driftendes Modellverhalten) – ohne Evaluation wüssten Sie nicht, ob Ihr „intelligenter Agent“ seine Aufgabe tatsächlich gut erfüllt oder ob seine Leistung nachgelassen hat.

Es gibt zwei Kategorien der Evaluation von KI-Agenten: **Online-Evaluation** und **Offline-Evaluation**. Beide sind wertvoll und ergänzen einander. Üblicherweise beginnen wir mit der Offline-Evaluation, da sie der notwendige Mindestschritt vor der Bereitstellung eines Agenten ist.

### Offline-Evaluation

![Datensatzeinträge in Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Dabei wird der Agent in einer kontrollierten Umgebung bewertet, üblicherweise anhand von Testdatensätzen und nicht anhand echter Nutzeranfragen. Sie verwenden kuratierte Datensätze, für die die erwartete Ausgabe oder das korrekte Verhalten bekannt ist, und führen den Agenten anschließend mit diesen Daten aus. 

Wenn Sie beispielsweise einen Agenten für mathematische Textaufgaben entwickelt haben, könnten Sie über einen [Testdatensatz](https://huggingface.co/datasets/openai/gsm8k) mit 100 Aufgaben und bekannten Antworten verfügen. Eine Offline-Evaluation wird häufig während der Entwicklung durchgeführt (und kann Teil von CI//CD-Pipelines sein) um Verbesserungen zu überprüfen oder Regressionen vorzubeugen. Der Vorteil ist, dass sie **wiederholbar ist und klare Genauigkeitsmetriken liefert, da die erwarteten Ergebnisse bekannt sind**. Sie können auch Nutzeranfragen simulieren und die Antworten des Agenten mit idealen Antworten vergleichen oder wie oben beschrieben automatisierte Metriken verwenden. 

Die größte Herausforderung bei der Offline-Evaluation besteht darin, sicherzustellen, dass der Testdatensatz umfassend und aktuell bleibt – der Agent kann bei einem festen Testsatz gut abschneiden, in der Produktion aber auf ganz andere Anfragen treffen. Deshalb sollten Sie Testsätze mit neuen Sonderfällen und Beispielen aus realen Szenarien auf dem neuesten Stand halten. Eine Mischung aus kleinen „Smoke-Test“-Fällen und umfangreicheren Evaluationssätzen ist sinnvoll: kleine Sätze für schnelle Prüfungen und größere für umfassendere Leistungsmetriken.

### Online-Evaluation 

![Übersicht über Beobachtbarkeitsmetriken](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Damit ist die Evaluation des Agenten in einer Live-Umgebung unter realen Bedingungen gemeint, also während der tatsächlichen Nutzung in der Produktion. Bei der Online-Evaluation wird die Leistung des Agenten bei echten Nutzerinteraktionen überwacht und werden die Ergebnisse kontinuierlich analysiert. 

Sie könnten beispielsweise Erfolgsquoten, Nutzerzufriedenheitswerte oder andere Metriken im Live-Traffic verfolgen. Der Vorteil der Online-Evaluation besteht darin, dass sie **Dinge erfasst, mit denen Sie in einer Testumgebung vielleicht nicht gerechnet hätten** – so können Sie im Laufe der Zeit Modell-Drift beobachten (wenn die Effektivität des Agenten aufgrund veränderter Eingabemuster nachlässt) und unerwartete Anfragen oder Situationen erkennen, die in Ihren Testdaten nicht vorkamen. So erhalten Sie ein realistisches Bild davon, wie sich der Agent in der Praxis verhält. 

Bei der Online-Evaluation werden häufig, wie besprochen, implizites und ausdrückliches Nutzerfeedback erfasst und möglicherweise Shadow-Tests oder A//B-Tests durchgeführt (bei denen eine neue Version des Agenten parallel ausgeführt und mit der alten verglichen wird). Die Herausforderung besteht darin, für Live-Interaktionen verlässliche Kennzeichnungen oder Bewertungen zu erhalten – möglicherweise müssen Sie sich auf Nutzerfeedback oder nachgelagerte Metriken stützen (etwa darauf, ob der Nutzer auf das Ergebnis geklickt hat). 

### Beide Ansätze kombinieren

Online- und Offline-Evaluation schließen einander nicht aus, sondern ergänzen sich hervorragend. Erkenntnisse aus der Online-Überwachung (z. B. neue Arten von Nutzeranfragen, bei denen der Agent schlecht abschneidet) können genutzt werden, um Offline-Testdatensätze zu erweitern und zu verbessern. Umgekehrt können Agenten, die bei Offline-Tests gut abschneiden, mit größerer Zuversicht bereitgestellt und online überwacht werden. 

Tatsächlich setzen viele Teams auf einen Kreislauf: 

_offline evaluieren –> bereitstellen –> online überwachen –> neue Fehlerfälle sammeln –> zum Offline-Datensatz hinzufügen –> Agenten verfeinern –> wiederholen_.

## Häufige Probleme

Bei der Bereitstellung von KI-Agenten in der Produktion können verschiedene Herausforderungen auftreten. Hier sind einige häufige Probleme und mögliche Lösungen:

| **Problem**    | **Mögliche Lösung**   |
| ------------- | ------------------ |
| Der KI-Agent führt Aufgaben nicht konsistent aus | - Den Prompt für den KI-Agenten verfeinern und die Ziele klar formulieren.<br>- Prüfen, ob es hilft, Aufgaben in Teilaufgaben aufzuteilen und von mehreren Agenten bearbeiten zu lassen. |
| Der KI-Agent gerät in Endlosschleifen  | - Klare Abbruchbedingungen festlegen, damit der Agent weiß, wann er den Vorgang beenden soll.<br>- Für komplexe Aufgaben, die Schlussfolgerungen und Planung erfordern, ein größeres Modell verwenden, das auf solche Aufgaben spezialisiert ist. |
| Die Tool-Aufrufe des KI-Agenten funktionieren nicht gut   | - Die Ausgabe des Tools außerhalb des Agentensystems testen und validieren.<br>- Die festgelegten Parameter, Prompts und Namen der Tools verfeinern.  |
| Das Multi-Agenten-System arbeitet nicht konsistent | - Die Prompts für die einzelnen Agenten verfeinern, damit sie spezifisch sind und sich klar voneinander unterscheiden.<br>- Ein hierarchisches System mit einem „Routing“- oder Controller-Agenten aufbauen, der den passenden Agenten bestimmt. |

Viele dieser Probleme lassen sich mit vorhandener Beobachtbarkeit leichter erkennen. Die zuvor besprochenen Traces und Metriken helfen dabei, genau festzustellen, an welcher Stelle im Agenten-Workflow Probleme auftreten, und machen Debugging und Optimierung deutlich effizienter.

## Kosten verwalten

Hier sind einige Strategien, um die Kosten für die Bereitstellung von KI-Agenten in der Produktion zu verwalten:

**Kleinere Modelle verwenden:** kleine Sprachmodelle (SLMs) können bei bestimmten agentischen Anwendungsfällen gute Ergebnisse erzielen und die Kosten erheblich senken. Wie bereits erwähnt, ist der Aufbau eines Evaluierungssystems zur Ermittlung und zum Vergleich der Leistung mit größeren Modellen der beste Weg, um zu verstehen, wie gut ein SLM für Ihren Anwendungsfall geeignet ist. Ziehen Sie SLMs für einfachere Aufgaben wie die Intent-Klassifizierung oder die Parameterextraktion in Betracht, während Sie größere Modelle komplexen Schlussfolgerungen vorbehalten.

**Ein Router-Modell verwenden:** Eine ähnliche Strategie besteht darin, verschiedene Modelle unterschiedlicher Größe zu verwenden. Sie können ein LLM/SLM oder eine serverlose Funktion verwenden, um Anfragen je nach Komplexität an die am besten geeigneten Modelle weiterzuleiten. Das senkt ebenfalls die Kosten und stellt zugleich die Leistung bei den passenden Aufgaben sicher. Leiten Sie beispielsweise einfache Abfragen an kleinere, schnellere Modelle weiter und verwenden Sie teure große Modelle nur für komplexe Schlussfolgerungsaufgaben.

**Antworten zwischenspeichern:** Häufige Anfragen und Aufgaben zu erkennen und die Antworten bereitzustellen, bevor sie Ihr agentisches System durchlaufen, ist eine gute Möglichkeit, die Anzahl ähnlicher Anfragen zu verringern. Sie können sogar einen Ablauf implementieren, der mithilfe einfacherer KI-Modelle ermittelt, wie ähnlich eine Anfrage Ihren zwischengespeicherten Anfragen ist. Diese Strategie kann die Kosten bei häufig gestellten Fragen oder gängigen Workflows erheblich senken.

## Sehen wir uns an, wie das in der Praxis funktioniert

Um das [Foundry-Evaluierungsnotizbuch](./code_samples/10-python-agent-framework.ipynb)auszuführen, schließen Sie die [Kurseinrichtung](../00-course-setup/README.md#verify-your-setup)ab. Der Evaluator verwendet dieselbe Modellbereitstellung und benötigt keinen externen Telemetriedienst.

Im [Beispielnotizbuch dieses Abschnitts](./code_samples/10-expense_claim-demo.ipynb)sehen wir Beispiele dafür, wie wir Beobachtbarkeitstools zur Überwachung und Evaluierung unseres Agenten einsetzen können.


### Weitere Fragen zu KI-Agenten in der Produktion?

Treten Sie dem [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) bei, um andere Lernende kennenzulernen, an Sprechstunden teilzunehmen und Antworten auf Ihre Fragen zu KI-Agenten zu erhalten.

## Bereit für den Einsatz?

Sie wissen nun, wie Sie einen Agenten mithilfe von Traces, Spans und Metriken beobachten und wie Sie ihn offline und online evaluieren. Diese Ideen werden in späteren Lektionen weiterentwickelt, darunter in Lektion 16 zur Bereitstellung in großem Maßstab. Einen separaten, durchgängigen Kurs, der Produktionspraktiken anhand eines einzelnen Agenten zusammenführt, finden Sie hier:

**[KI-Agenten von Grund auf bis zur Produktion entwickeln](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** ist darauf ausgelegt, der Reihe nach anhand eines Beispiels durchgearbeitet zu werden: eines **Agenten für das Entwickler-Onboarding**. Dieser Agent durchläuft den gesamten Lebenszyklus:

- **Entwurf**, und anschließend **Entwicklung** mit dem Microsoft Agent Framework.
- **Evaluierung** in Microsoft Foundry unter Anwendung der in dieser Lektion vorgestellten Ideen zur Offline- und Online-Evaluierung.
- **Bereitstellung** als gehosteter Agent und Vorbereitung für den Produktionseinsatz: Governance, Speicher, eine Toolbox über MCP und A2A.

Dieser Kurs stellt Produktionskonzepte in mehreren Lektionen vor; Zero To Production führt sie jedoch anhand eines einzelnen Agenten in einem durchgängigen Lernpfad zusammen.

## Vorherige Lektion

[Metakognitives Entwurfsmuster](../09-metacognition/README.md)

## Nächste Lektion

[Agentische Protokolle](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->