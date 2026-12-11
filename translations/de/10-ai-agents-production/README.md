# KI-Agenten in der Produktion: Beobachtbarkeit und Evaluierung

[![KI-Agenten in der Produktion](../../../translated_images/de/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Wenn KI-Agenten von experimentellen Prototypen zu Anwendungen in der Praxis werden, gewinnt die Fähigkeit an Bedeutung, ihr Verhalten zu verstehen, ihre Leistung zu überwachen und ihre Ergebnisse systematisch zu bewerten.

## Lernziele

Nach Abschluss dieser Lektion wissen Sie, wie Sie/Folgendes verstehen:
- Grundlegende Konzepte der Beobachtbarkeit und Evaluierung von Agenten
- Techniken zur Verbesserung der Leistung, Kosten und Effektivität von Agenten
- Was Sie bei Ihren KI-Agenten systematisch bewerten sollten und wie
- Wie Sie die Kosten beim Einsatz von KI-Agenten in der Produktion kontrollieren
- Wie Sie mit dem Microsoft Agent Framework erstellte Agenten instrumentieren

Ziel ist es, Ihnen das Wissen zu vermitteln, mit dem Sie Ihre „Blackbox“-Agenten in transparente, verwaltbare und zuverlässige Systeme verwandeln können.

_**Hinweis:** Es ist wichtig, sichere und vertrauenswürdige KI-Agenten einzusetzen. Sehen Sie sich auch die Lektion [Vertrauenswürdige KI-Agenten erstellen](../06-building-trustworthy-agents/README.md) an._

## Traces und Spans

Beobachtbarkeitstools wie [Langfuse](https://langfuse.com/) oder [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) stellen Agentenläufe üblicherweise als Traces und Spans dar.

- **Trace** stellt eine vollständige Agentenaufgabe von Anfang bis Ende dar (zum Beispiel die Bearbeitung einer Benutzeranfrage).
- **Spans** sind einzelne Schritte innerhalb des Traces (zum Beispiel der Aufruf eines Sprachmodells oder das Abrufen von Daten).

![Trace-Baum in Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Ohne Beobachtbarkeit kann sich ein KI-Agent wie eine „Blackbox“ anfühlen – sein interner Zustand und seine Schlussfolgerungen sind undurchsichtig, sodass sich Probleme nur schwer diagnostizieren und die Leistung nur schwer optimieren lassen. Mit Beobachtbarkeit werden Agenten zu „Glasboxen“, die Transparenz bieten. Diese ist entscheidend, um Vertrauen aufzubauen und sicherzustellen, dass sie wie vorgesehen funktionieren. 

## Warum Beobachtbarkeit in Produktionsumgebungen wichtig ist

Der Übergang von KI-Agenten in Produktionsumgebungen bringt neue Herausforderungen und Anforderungen mit sich. Beobachtbarkeit ist kein „nettes Extra“ mehr, sondern eine entscheidende Fähigkeit:

*   **Debugging und Ursachenanalyse**: Wenn ein Agent fehlschlägt oder eine unerwartete Ausgabe erzeugt, liefern Beobachtbarkeitstools die Traces, die nötig sind, um die Fehlerquelle genau zu bestimmen. Dies ist besonders wichtig bei komplexen Agenten, die mehrere LLM-Aufrufe, Tool-Interaktionen und bedingte Logik umfassen können.
*   **Latenz- und Kostenmanagement**: KI-Agenten sind häufig auf LLMs und andere externe APIs angewiesen, deren Abrechnung pro Token oder Aufruf erfolgt. Beobachtbarkeit ermöglicht die genaue Erfassung dieser Aufrufe und hilft dabei, übermäßig langsame oder teure Vorgänge zu erkennen. So können Teams Prompts optimieren, effizientere Modelle auswählen oder Workflows neu gestalten, um Betriebskosten zu kontrollieren und eine gute Benutzererfahrung sicherzustellen.
*   **Vertrauen, Sicherheit und Compliance**: Bei vielen Anwendungen ist es wichtig sicherzustellen, dass sich Agenten sicher und ethisch verhalten. Beobachtbarkeit liefert einen Prüfpfad der Aktionen und Entscheidungen eines Agenten. Damit lassen sich Probleme wie Prompt-Injection, die Erzeugung schädlicher Inhalte oder der falsche Umgang mit personenbezogenen Daten (PII)erkennen und eindämmen. So können Sie beispielsweise Traces überprüfen, um nachzuvollziehen, warum ein Agent eine bestimmte Antwort gegeben oder ein bestimmtes Tool verwendet hat.
*   **Kontinuierliche Verbesserungszyklen**: Beobachtbarkeitsdaten bilden die Grundlage für einen iterativen Entwicklungsprozess. Indem Teams die Leistung von Agenten in der Praxis überwachen, können sie Verbesserungsmöglichkeiten erkennen, Daten für die Feinabstimmung von Modellen erfassen und die Auswirkungen von Änderungen überprüfen. So entsteht eine Feedbackschleife, in der Erkenntnisse aus der Online-Evaluierung in der Produktion Offline-Experimente und Optimierungen unterstützen, was zu einer kontinuierlich besseren Leistung der Agenten führt.

## Wichtige zu erfassende Metriken

Um das Verhalten von Agenten zu überwachen und zu verstehen, sollten verschiedene Metriken und Signale erfasst werden. Die konkreten Metriken können je nach Zweck des Agenten variieren, aber einige sind grundsätzlich wichtig.

Hier sind einige der häufigsten Metriken, die Beobachtbarkeitstools überwachen:

**Latenz:** Wie schnell antwortet der Agent? Lange Wartezeiten beeinträchtigen die Benutzererfahrung. Sie sollten die Latenz von Aufgaben und einzelnen Schritten messen, indem Sie Agentenläufe tracen. Ein Agent, der beispielsweise für alle Modellaufrufe 20 Sekunden benötigt, könnte durch den Einsatz eines schnelleren Modells oder die parallele Ausführung von Modellaufrufen beschleunigt werden.

**Kosten:** Wie hoch sind die Kosten pro Agentenlauf? KI-Agenten nutzen LLM-Aufrufe, die pro Token abgerechnet werden, oder externe APIs. Häufige Tool-Nutzung oder mehrere Prompts können die Kosten rasch erhöhen. Wenn ein Agent beispielsweise fünfmal ein LLM aufruft, um die Qualität nur geringfügig zu verbessern, müssen Sie prüfen, ob sich die Kosten rechtfertigen lassen oder ob Sie die Anzahl der Aufrufe reduzieren oder ein günstigeres Modell verwenden können. Die Echtzeitüberwachung kann auch helfen, unerwartete Spitzen zu erkennen (z. B. Fehler, die übermäßige API-Aufrufschleifen verursachen).

**Anfragefehler:** Bei wie vielen Anfragen ist der Agent fehlgeschlagen? Dazu können API-Fehler oder fehlgeschlagene Tool-Aufrufe gehören. Um Ihren Agenten in der Produktion widerstandsfähiger dagegen zu machen, können Sie Fallbacks oder Wiederholungsversuche einrichten. Wenn beispielsweise LLM-Anbieter A ausfällt, wechseln Sie als Ausweichlösung zu LLM-Anbieter B.

**Benutzerfeedback:** Direkte Bewertungen durch Benutzer liefern wertvolle Erkenntnisse. Dazu können ausdrückliche Bewertungen gehören (👍 Daumen hoch/👎 Daumen runter, ⭐ 1–5 Sterne) oder schriftliche Kommentare. Durchgehend negatives Feedback sollte Sie aufmerksam machen, denn es ist ein Zeichen dafür, dass der Agent nicht wie erwartet funktioniert. 

**Implizites Benutzerfeedback:** Das Verhalten der Benutzer liefert auch ohne ausdrückliche Bewertungen indirektes Feedback. Dazu können das unmittelbare Umformulieren einer Frage, wiederholte Anfragen oder das Klicken auf eine Schaltfläche zum erneuten Versuch gehören. Wenn Benutzer beispielsweise wiederholt dieselbe Frage stellen, ist das ein Zeichen dafür, dass der Agent nicht wie erwartet funktioniert.

**Genauigkeit:** Wie häufig erzeugt der Agent korrekte oder gewünschte Ausgaben? Die Definition von Genauigkeit variiert (z. B. Korrektheit bei der Problemlösung, Genauigkeit beim Informationsabruf, Benutzerzufriedenheit). Der erste Schritt besteht darin, zu definieren, woran Sie den Erfolg Ihres Agenten erkennen. Sie können die Genauigkeit mithilfe automatisierter Prüfungen, Evaluierungsbewertungen oder Kennzeichnungen zum Aufgabenabschluss erfassen. Sie können Traces beispielsweise als „erfolgreich“ oder „fehlgeschlagen“ markieren. 

**Automatisierte Evaluierungsmetriken:** Sie können auch automatisierte Evaluierungen einrichten. Beispielsweise können Sie ein LLM verwenden, um die Ausgabe des Agenten zu bewerten, etwa daraufhin, ob sie hilfreich und korrekt ist. Außerdem gibt es mehrere Open-Source-Bibliotheken, mit denen sich verschiedene Aspekte des Agenten bewerten lassen. Zum Beispiel [RAGAS](https://docs.ragas.io/) für RAG-Agenten oder [LLM Guard](https://github.com/protectai/llm-guard) zum Erkennen schädlicher Sprache oder von Prompt-Injection. 

In der Praxis bietet eine Kombination dieser Metriken den besten Überblick über den Zustand eines KI-Agenten. In diesem Kapitel zeigen wir im [Beispiel-Notebook](./code_samples/10-expense_claim-demo.ipynb)anhand konkreter Beispiele, wie diese Metriken aussehen. Zunächst erfahren wir jedoch, wie ein typischer Evaluierungs-Workflow abläuft.

## Instrumentieren Sie Ihren Agenten

Um Tracing-Daten zu erfassen, müssen Sie Ihren Code instrumentieren. Ziel ist es, den Agentencode so zu instrumentieren, dass er Traces und Metriken ausgibt, die von einer Beobachtbarkeitsplattform erfasst, verarbeitet und visualisiert werden können.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) hat sich als Branchenstandard für die Beobachtbarkeit von LLMs etabliert. Es stellt APIs, SDKs und Tools zum Erzeugen, Erfassen und Exportieren von Telemetriedaten bereit. 

Es gibt zahlreiche Instrumentierungsbibliotheken, die bestehende Agenten-Frameworks umhüllen und den Export von OpenTelemetry-Spans an ein Beobachtbarkeitstool erleichtern. Das Microsoft Agent Framework ist nativ in OpenTelemetry integriert. Im Folgenden sehen Sie ein Beispiel für die Instrumentierung eines MAF-Agenten:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Das [Beispiel-Notebook](./code_samples/10-expense_claim-demo.ipynb) in diesem Kapitel zeigt, wie Sie Ihren MAF-Agenten instrumentieren.

**Manuelles Erstellen von Spans:** Instrumentierungsbibliotheken bieten zwar eine gute Grundlage, doch oft benötigt man detailliertere oder benutzerdefinierte Informationen. Sie können manuell Spans erstellen, um benutzerdefinierte Anwendungslogik hinzuzufügen. Noch wichtiger ist, dass Sie damit automatisch oder manuell erstellte Spans mit benutzerdefinierten Attributen anreichern können (auch als Tags oder Metadaten bezeichnet). Diese Attribute können geschäftsspezifische Daten, Zwischenergebnisse oder beliebige Kontexte enthalten, die für das Debugging oder die Analyse nützlich sein könnten, wie etwa `user_id`, `session_id`, oder `model_version`.

Beispiel für das manuelle Erstellen von Traces und Spans mit dem [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Evaluierung von Agenten

Beobachtbarkeit liefert uns Metriken, während die Evaluierung darin besteht, diese Daten zu analysieren (und Tests durchzuführen) , um festzustellen, wie gut ein KI-Agent funktioniert und wie er verbessert werden kann. Anders gesagt: Wie nutzen Sie die erfassten Traces und Metriken, um den Agenten zu beurteilen und Entscheidungen zu treffen? 

Regelmäßige Evaluierungen sind wichtig, da KI-Agenten häufig nichtdeterministisch sind und sich weiterentwickeln können (etwa durch Aktualisierungen oder ein verändertes Modellverhalten) – ohne Evaluierung wüssten Sie nicht, ob Ihr „intelligenter Agent“ seine Aufgabe tatsächlich gut erfüllt oder ob seine Leistung nachgelassen hat.

Für KI-Agenten gibt es zwei Kategorien von Evaluierungen: **Online-Evaluierung** und **Offline-Evaluierung**. Beide sind wertvoll und ergänzen einander. Üblicherweise beginnen wir mit der Offline-Evaluierung, da sie der mindestens erforderliche Schritt vor der Bereitstellung eines Agenten ist.

### Offline-Evaluierung

![Datensatzelemente in Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Dabei wird der Agent in einer kontrollierten Umgebung evaluiert, üblicherweise anhand von Testdatensätzen und nicht mit Live-Anfragen von Benutzern. Sie verwenden kuratierte Datensätze, bei denen die erwartete Ausgabe oder das korrekte Verhalten bekannt ist, und führen den Agenten damit aus. 

Wenn Sie beispielsweise einen Agenten für mathematische Textaufgaben entwickelt haben, könnten Sie über einen [Testdatensatz](https://huggingface.co/datasets/openai/gsm8k) mit 100 Aufgaben und bekannten Lösungen verfügen. Die Offline-Evaluierung findet oft während der Entwicklung statt (und kann Teil von CI-/CD-Pipelines sein) , um Verbesserungen zu überprüfen oder Regressionen zu verhindern. Der Vorteil ist, dass sie **wiederholbar ist und klare Genauigkeitsmetriken liefert, da die erwarteten Ergebnisse bekannt sind**. Sie können außerdem Benutzeranfragen simulieren und die Antworten des Agenten anhand idealer Antworten messen oder wie oben beschrieben automatisierte Metriken verwenden. 

Die größte Herausforderung bei der Offline-Evaluierung besteht darin, sicherzustellen, dass der Testdatensatz umfassend und relevant bleibt – der Agent kann bei einem festen Testsatz gute Leistungen erbringen, in der Produktion jedoch auf ganz andere Anfragen treffen. Daher sollten Sie Testsätze mit neuen Sonderfällen und Beispielen aktualisieren, die reale Szenarien widerspiegeln. Eine Mischung aus kleinen „Smoke-Test“-Fällen und größeren Evaluierungssätzen ist sinnvoll: kleine Sätze für schnelle Prüfungen und größere für umfassendere Leistungsmetriken.

### Online-Evaluierung 

![Übersicht über Beobachtbarkeitsmetriken](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Dabei wird der Agent in einer realen Umgebung ausgewertet, also während der tatsächlichen Nutzung in der Produktion. Bei der Online-Evaluierung wird die Leistung des Agenten bei echten Benutzerinteraktionen überwacht und werden die Ergebnisse kontinuierlich analysiert. 

Sie könnten beispielsweise Erfolgsraten, Benutzerzufriedenheitswerte oder andere Metriken im Live-Betrieb erfassen. Der Vorteil der Online-Evaluierung ist, dass sie **Aspekte erfasst, die Sie in einer Testumgebung möglicherweise nicht vorhersehen** – so können Sie Modell-Drift im Lauf der Zeit beobachten (und erkennen, ob die Effektivität des Agenten nachlässt, wenn sich die Eingabemuster ändern) sowie unerwartete Anfragen oder Situationen erkennen, die in Ihren Testdaten nicht vorkamen. So erhalten Sie ein genaues Bild davon, wie sich der Agent im realen Einsatz verhält. 

Bei der Online-Evaluierung werden häufig, wie besprochen, implizites und ausdrückliches Benutzerfeedback erfasst und möglicherweise auch Shadow-Tests oder A/B-Tests durchgeführt (, bei denen eine neue Version des Agenten parallel ausgeführt und mit der alten verglichen wird). Eine Herausforderung besteht darin, verlässliche Kennzeichnungen oder Bewertungen für Live-Interaktionen zu erhalten – möglicherweise müssen Sie sich auf Benutzerfeedback oder nachgelagerte Metriken verlassen (wie etwa darauf, ob der Benutzer auf das Ergebnis geklickt hat). 

### Kombination beider Ansätze

Online- und Offline-Evaluierungen schließen einander nicht aus, sondern ergänzen sich hervorragend. Erkenntnisse aus der Online-Überwachung (z. B. neue Arten von Benutzeranfragen, bei denen der Agent schlecht abschneidet) können dazu verwendet werden, Offline-Testdatensätze zu erweitern und zu verbessern. Umgekehrt lassen sich Agenten, die bei Offline-Tests gut abschneiden, mit größerer Zuversicht bereitstellen und online überwachen. 

Tatsächlich setzen viele Teams auf einen Kreislauf: 

_offline evaluieren –> bereitstellen –> online überwachen –> neue Fehlerfälle erfassen –> dem Offline-Datensatz hinzufügen –> Agenten optimieren –> wiederholen_.

## Häufige Probleme

Beim Einsatz von KI-Agenten in der Produktion können verschiedene Herausforderungen auftreten. Hier finden Sie einige häufige Probleme und mögliche Lösungen:

| **Problem**    | **Mögliche Lösung**   |
| ------------- | ------------------ |
| Der KI-Agent führt Aufgaben nicht zuverlässig aus | – Den Prompt für den KI-Agenten überarbeiten und die Ziele klar formulieren.<br>– Ermitteln, ob sich die Aufgaben sinnvoll in Teilaufgaben aufteilen und von mehreren Agenten bearbeiten lassen. |
| Der KI-Agent gerät in Endlosschleifen  | – Klare Abbruchbedingungen festlegen, damit der Agent weiß, wann er den Prozess beenden soll.<br>– Bei komplexen Aufgaben, die Schlussfolgerungen und Planung erfordern, ein größeres Modell verwenden, das auf solche Aufgaben spezialisiert ist. |
| Die Tool-Aufrufe des KI-Agenten funktionieren nicht gut   | – Die Ausgabe des Tools außerhalb des Agentensystems testen und überprüfen.<br>– Die festgelegten Parameter, Prompts und Bezeichnungen der Tools überarbeiten.  |
| Das Multi-Agenten-System arbeitet nicht zuverlässig | – Die Prompts für die einzelnen Agenten überarbeiten und sicherstellen, dass sie spezifisch sind und sich voneinander unterscheiden.<br>– Ein hierarchisches System mit einem „Routing“- oder Steuerungsagenten aufbauen, der bestimmt, welcher Agent der richtige ist. |

Viele dieser Probleme lassen sich mit vorhandener Beobachtbarkeit leichter erkennen. Die zuvor besprochenen Traces und Metriken helfen dabei, genau zu bestimmen, an welcher Stelle im Agenten-Workflow Probleme auftreten. Dadurch werden Debugging und Optimierung deutlich effizienter.

## Kosten verwalten

Hier sind einige Strategien, um die Kosten für den Einsatz von KI-Agenten in der Produktion zu verwalten:

**Kleinere Modelle verwenden:** Kleine Sprachmodelle (SLMs) können sich bei bestimmten agentischen Anwendungsfällen gut bewähren und die Kosten erheblich senken. Wie bereits erwähnt, ist der Aufbau eines Evaluierungssystems, mit dem sich die Leistung im Vergleich zu größeren Modellen bestimmen und vergleichen lässt, der beste Weg, um herauszufinden, wie gut ein SLM für Ihren Anwendungsfall geeignet ist. Erwägen Sie, SLMs für einfachere Aufgaben wie die Klassifizierung von Absichten oder die Extraktion von Parametern zu verwenden, während Sie größere Modelle komplexen Schlussfolgerungen vorbehalten.

**Ein Routingmodell verwenden:** Eine ähnliche Strategie besteht darin, verschiedene Modelle und Größen zu verwenden. Sie können ein LLM/SLM oder eine serverlose Funktion verwenden, um Anfragen je nach Komplexität an die am besten geeigneten Modelle weiterzuleiten. So lassen sich auch die Kosten senken und gleichzeitig die Leistung bei den passenden Aufgaben sicherstellen. Leiten Sie beispielsweise einfache Anfragen an kleinere, schnellere Modelle weiter und verwenden Sie teure große Modelle nur für komplexe Schlussfolgerungsaufgaben.

**Antworten zwischenspeichern:** Eine gute Möglichkeit, die Anzahl ähnlicher Anfragen zu verringern, besteht darin, häufige Anfragen und Aufgaben zu identifizieren und die passenden Antworten bereitzustellen, bevor sie Ihr agentisches System durchlaufen. Sie können sogar einen Ablauf implementieren, der mithilfe einfacherer KI-Modelle ermittelt, wie ähnlich eine Anfrage Ihren zwischengespeicherten Anfragen ist. Diese Strategie kann die Kosten bei häufig gestellten Fragen oder gängigen Workflows erheblich senken.

## Sehen wir uns an, wie das in der Praxis funktioniert

Um das [Foundry-Evaluierungsnotizbuch](./code_samples/10-python-agent-framework.ipynb), schließen Sie die [Kurseinrichtung](../00-course-setup/README.md#verify-your-setup)ab. Der Evaluator verwendet dieselbe Model-Bereitstellung und benötigt keinen externen Telemetriedienst.

Im [Beispielnotizbuch dieses Abschnitts](./code_samples/10-expense_claim-demo.ipynb)sehen wir Beispiele dafür, wie wir Observability-Tools verwenden können, um unseren Agenten zu überwachen und zu evaluieren.


### Haben Sie noch Fragen zu KI-Agenten in der Produktion?

Treten Sie dem [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) bei, um andere Lernende kennenzulernen, an Sprechstunden teilzunehmen und Antworten auf Ihre Fragen zu KI-Agenten zu erhalten.

## Bereit für die Veröffentlichung?

Sie wissen jetzt, wie Sie einen Agenten mit Traces, Spans und Metriken beobachten und offline sowie online evaluieren können. Diese Konzepte bauen in späteren Lektionen aufeinander auf, darunter Lektion 16 zur Bereitstellung im großen Maßstab. Einen separaten, durchgängigen Kurs, der Produktionspraktiken anhand eines einzelnen Agenten zusammenführt, finden Sie hier:

**[KI-Agenten von Grund auf bis zur Produktionsreife entwickeln](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** ist so konzipiert, dass er der Reihe nach anhand eines Beispiels durchgearbeitet wird: eines **Agenten für das Entwickler-Onboarding**. Er führt diesen Agenten durch den gesamten Lebenszyklus:

- **Entwurf**, und anschließend **Implementierung** mit dem Microsoft Agent Framework.
- **Evaluierung** in Microsoft Foundry unter Anwendung der Offline- und Online-Evaluierungskonzepte aus dieser Lektion.
- **Bereitstellung** als gehosteten Agenten und Vorbereitung auf den Produktionseinsatz: Governance, Gedächtnis, eine Toolbox über MCP und A2A.

Dieser Kurs führt zwar in mehreren Lektionen Produktionskonzepte ein, Zero To Production führt sie jedoch in einem durchgängigen Lernpfad mit einem einzigen Agenten zusammen.

## Vorherige Lektion

[Metakognitives Entwurfsmuster](../09-metacognition/README.md)

## Nächste Lektion

[Agentenprotokolle](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->