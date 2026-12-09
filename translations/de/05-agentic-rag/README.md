[![Agentic RAG](../../../translated_images/de/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Klicke auf das obige Bild, um das Video zu dieser Lektion anzusehen)_

# Agentic RAG

Diese Lektion bietet einen umfassenden Überblick über Agentic Retrieval-Augmented Generation (Agentic RAG), ein neues KI-Paradigma, bei dem große Sprachmodelle (LLMs) ihre nächsten Schritte autonom planen und dabei Informationen aus externen Quellen abrufen. Anders als bei statischen Mustern nach dem Schema „Abrufen und dann lesen“ umfasst Agentic RAG iterative Aufrufe des LLM, durchsetzt mit Tool- oder Funktionsaufrufen und strukturierten Ausgaben. Das System bewertet die Ergebnisse, verfeinert Abfragen, ruft bei Bedarf zusätzliche Tools auf und setzt diesen Zyklus fort, bis eine zufriedenstellende Lösung erreicht ist.

## Einführung

Bearbeite für das [Python-Notebook](./code_samples/05-python-agent-framework.ipynb) die [Einrichtung des Foundry-Notebooks](../00-course-setup/README.md#verify-your-setup). Die Wissensdatenbank befindet sich im Speicher: Es werden weder ein Azure AI Search-Dienst noch ein Index oder Schlüssel benötigt.

Diese Lektion behandelt Folgendes:

- **Agentic RAG verstehen:** Erfahre mehr über das neue KI-Paradigma, bei dem große Sprachmodelle (LLMs) ihre nächsten Schritte autonom planen und dabei Informationen aus externen Datenquellen abrufen.
- **Den iterativen Maker-Prüfer-Ansatz begreifen:** Verstehe die Abfolge iterativer Aufrufe des LLM, durchsetzt mit Tool- oder Funktionsaufrufen und strukturierten Ausgaben, die darauf ausgelegt ist, die Korrektheit zu verbessern und fehlerhafte Abfragen zu verarbeiten.
- **Praktische Anwendungsfälle erkunden:** Ermittle Szenarien, in denen Agentic RAG besonders gut geeignet ist, etwa Umgebungen, in denen Korrektheit an erster Stelle steht, komplexe Datenbankinteraktionen und umfangreiche Workflows.

## Lernziele

Nach Abschluss dieser Lektion weißt du, wie du Folgendes umsetzen kannst bzw. verstehst Folgendes:

- **Agentic RAG verstehen:** Erfahre mehr über das neue KI-Paradigma, bei dem große Sprachmodelle (LLMs) ihre nächsten Schritte autonom planen und dabei Informationen aus externen Datenquellen abrufen.
- **Iterativer Maker-Prüfer-Ansatz:** Begreife das Konzept einer Abfolge iterativer Aufrufe des LLM, durchsetzt mit Tool- oder Funktionsaufrufen und strukturierten Ausgaben, die darauf ausgelegt ist, die Korrektheit zu verbessern und fehlerhafte Abfragen zu verarbeiten.
- **Den Reasoning-Prozess selbst steuern:** Verstehe, wie das System seinen Reasoning-Prozess selbst steuern und Entscheidungen darüber treffen kann, wie Probleme angegangen werden, ohne auf vordefinierte Abläufe angewiesen zu sein.
- **Workflow:** Verstehe, wie ein agentisches Modell selbstständig entscheidet, Berichte zu Markttrends abzurufen, Wettbewerberdaten zu ermitteln, interne Vertriebskennzahlen miteinander in Beziehung zu setzen, Ergebnisse zusammenzuführen und die Strategie zu bewerten.
- **Iterative Schleifen, Tool-Integration und Arbeitsspeicher:** Erfahre mehr über die Abhängigkeit des Systems von einem Interaktionsmuster in Schleifen, bei dem Zustand und Arbeitsspeicher über die einzelnen Schritte hinweg erhalten bleiben, um sich wiederholende Schleifen zu vermeiden und fundierte Entscheidungen zu treffen.
- **Umgang mit Fehlermodi und Selbstkorrektur:** Erkunde die robusten Selbstkorrekturmechanismen des Systems, darunter iterative Abfragen und erneute Abfragen, die Verwendung von Diagnosetools und die Möglichkeit, auf menschliche Aufsicht zurückzugreifen.
- **Grenzen der Autonomie:** Verstehe die Einschränkungen von Agentic RAG mit Fokus auf domänenspezifische Autonomie, Abhängigkeit von der Infrastruktur und die Einhaltung von Leitplanken.
- **Praktische Anwendungsfälle und Nutzen:** Ermittle Szenarien, in denen Agentic RAG besonders gut geeignet ist, etwa Umgebungen, in denen Korrektheit an erster Stelle steht, komplexe Datenbankinteraktionen und umfangreiche Workflows.
- **Governance, Transparenz und Vertrauen:** Erfahre mehr über die Bedeutung von Governance und Transparenz, einschließlich erklärbarem Reasoning, Bias-Kontrolle und menschlicher Aufsicht.

## Was ist Agentic RAG?

Agentic Retrieval-Augmented Generation (Agentic RAG) ist ein neues KI-Paradigma, bei dem große Sprachmodelle (LLMs) ihre nächsten Schritte autonom planen und dabei Informationen aus externen Quellen abrufen. Anders als bei statischen Mustern nach dem Schema „Abrufen und dann lesen“ umfasst Agentic RAG iterative Aufrufe des LLM, durchsetzt mit Tool- oder Funktionsaufrufen und strukturierten Ausgaben. Das System bewertet die Ergebnisse, verfeinert Abfragen, ruft bei Bedarf zusätzliche Tools auf und setzt diesen Zyklus fort, bis eine zufriedenstellende Lösung erreicht ist. Dieser iterative „Maker-Prüfer“-Ansatz verbessert die Korrektheit, verarbeitet fehlerhafte Abfragen und gewährleistet hochwertige Ergebnisse.

Das System steuert seinen Reasoning-Prozess aktiv selbst, indem es fehlgeschlagene Abfragen umformuliert, andere Abrufmethoden auswählt und mehrere Tools integriert – etwa die Vektorsuche in Azure AI Search, SQL-Datenbanken oder benutzerdefinierte APIs –, bevor es seine Antwort fertigstellt. Die besondere Eigenschaft eines agentischen Systems ist seine Fähigkeit, seinen Reasoning-Prozess selbst zu steuern. Herkömmliche RAG-Implementierungen stützen sich auf vordefinierte Abläufe, doch ein agentisches System bestimmt die Abfolge der Schritte autonom anhand der Qualität der gefundenen Informationen.

## Definition von Agentic Retrieval-Augmented Generation (Agentic RAG)

Agentic Retrieval-Augmented Generation (Agentic RAG) ist ein neues Paradigma in der KI-Entwicklung, bei dem LLMs nicht nur Informationen aus externen Datenquellen abrufen, sondern auch autonom ihre nächsten Schritte planen. Anders als bei statischen Mustern nach dem Schema „Abrufen und dann lesen“ oder sorgfältig ausgearbeiteten Prompt-Abfolgen umfasst Agentic RAG eine Schleife iterativer Aufrufe des LLM, durchsetzt mit Tool- oder Funktionsaufrufen und strukturierten Ausgaben. Bei jedem Schritt bewertet das System die erhaltenen Ergebnisse, entscheidet, ob es seine Abfragen verfeinern muss, ruft bei Bedarf zusätzliche Tools auf und setzt diesen Zyklus fort, bis es eine zufriedenstellende Lösung erreicht.

Dieser iterative „Maker-Prüfer“-Ansatz soll die Korrektheit verbessern, fehlerhafte Abfragen an strukturierte Datenbanken verarbeiten (z. B. NL2SQL) und ausgewogene, hochwertige Ergebnisse sicherstellen. Statt sich ausschließlich auf sorgfältig ausgearbeitete Prompt-Ketten zu verlassen, steuert das System seinen Reasoning-Prozess aktiv selbst. Es kann fehlgeschlagene Abfragen umformulieren, andere Abrufmethoden auswählen und mehrere Tools integrieren – etwa die Vektorsuche in Azure AI Search, SQL-Datenbanken oder benutzerdefinierte APIs –, bevor es seine Antwort fertigstellt. Dadurch entfällt die Notwendigkeit übermäßig komplexer Orchestrierungsframeworks. Stattdessen kann eine relativ einfache Schleife nach dem Muster „LLM-Aufruf → Tool-Nutzung → LLM-Aufruf → …“ anspruchsvolle und fundierte Ausgaben liefern.

![Agentic RAG-Kernschleife](../../../translated_images/de/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Den Reasoning-Prozess selbst steuern

Die besondere Eigenschaft, die ein System „agentisch“ macht, ist seine Fähigkeit, seinen Reasoning-Prozess selbst zu steuern. Herkömmliche RAG-Implementierungen sind oft darauf angewiesen, dass Menschen einen Ablauf für das Modell vordefinieren: eine Gedankenkette, die festlegt, was und wann abgerufen werden soll.
Doch ein wirklich agentisches System entscheidet selbst, wie es an ein Problem herangeht. Es führt nicht einfach ein Skript aus, sondern bestimmt autonom die Abfolge der Schritte anhand der Qualität der gefundenen Informationen.
Wenn es beispielsweise gebeten wird, eine Produkteinführungsstrategie zu erstellen, verlässt es sich nicht ausschließlich auf einen Prompt, der den gesamten Recherche- und Entscheidungsworkflow vorgibt. Stattdessen entscheidet das agentische Modell selbstständig, Folgendes zu tun:

1. Aktuelle Berichte zu Markttrends mithilfe von Bing Web Grounding abrufen
2. Relevante Wettbewerberdaten mithilfe von Azure AI Search ermitteln.
3.	Interne historische Vertriebskennzahlen mithilfe von Azure SQL Database miteinander in Beziehung setzen.
4. Die Ergebnisse zu einer schlüssigen, über Azure OpenAI Service orchestrierten Strategie zusammenführen.
5.	Die Strategie auf Lücken oder Widersprüche prüfen und bei Bedarf eine weitere Abrufrunde anstoßen.
Alle diese Schritte – Abfragen verfeinern, Quellen auswählen und so lange iterieren, bis das Modell mit der Antwort „zufrieden“ ist – werden vom Modell selbst entschieden und nicht von einem Menschen vorab skriptgesteuert.

## Iterative Schleifen, Tool-Integration und Arbeitsspeicher

![Architektur der Tool-Integration](../../../translated_images/de/tool-integration.0f569710b5c17c10.webp)

Ein agentisches System beruht auf einem Interaktionsmuster in Schleifen:

- **Erster Aufruf:** Das Ziel des Benutzers (auch Benutzerprompt genannt) wird dem LLM vorgelegt.
- **Tool-Aufruf:** Wenn das Modell fehlende Informationen oder mehrdeutige Anweisungen erkennt, wählt es ein Tool oder eine Abrufmethode aus – etwa eine Abfrage einer Vektordatenbank (z. B. eine hybride Suche in Azure AI Search über private Daten) oder einen strukturierten SQL-Aufruf –, um mehr Kontext zu erhalten.
- **Bewertung und Verfeinerung:** Nachdem das Modell die zurückgegebenen Daten geprüft hat, entscheidet es, ob die Informationen ausreichen. Wenn nicht, verfeinert es die Abfrage, probiert ein anderes Tool aus oder passt seine Vorgehensweise an.
- **Wiederholen, bis das Ziel erreicht ist:** Dieser Zyklus wird fortgesetzt, bis das Modell feststellt, dass es über genügend Klarheit und Belege verfügt, um eine abschließende, fundierte Antwort zu liefern.
- **Arbeitsspeicher und Zustand:** Da das System Zustand und Arbeitsspeicher über die einzelnen Schritte hinweg beibehält, kann es sich an frühere Versuche und deren Ergebnisse erinnern, sich wiederholende Schleifen vermeiden und im weiteren Verlauf fundiertere Entscheidungen treffen.

Mit der Zeit entsteht dadurch ein Gefühl für ein sich weiterentwickelndes Verständnis, das es dem Modell ermöglicht, komplexe Aufgaben mit mehreren Schritten zu bewältigen, ohne dass ein Mensch ständig eingreifen oder den Prompt umgestalten muss.

## Umgang mit Fehlermodi und Selbstkorrektur

Zur Autonomie von Agentic RAG gehören auch robuste Selbstkorrekturmechanismen. Wenn das System in eine Sackgasse gerät – etwa irrelevante Dokumente abruft oder auf fehlerhafte Abfragen stößt –, kann es:

- **Iterieren und erneut abfragen:** Statt Antworten mit geringem Mehrwert zurückzugeben, versucht das Modell neue Suchstrategien, formuliert Datenbankabfragen um oder betrachtet alternative Datensätze.
- **Diagnosetools verwenden:** Das System kann zusätzliche Funktionen aufrufen, die ihm beim Debuggen seiner Reasoning-Schritte oder beim Überprüfen der Korrektheit abgerufener Daten helfen. Tools wie Azure AI Tracing werden wichtig sein, um eine zuverlässige Beobachtbarkeit und Überwachung zu ermöglichen.
- **Auf menschliche Aufsicht zurückgreifen:** In kritischen Situationen oder bei wiederholten Fehlschlägen kann das Modell seine Unsicherheit kenntlich machen und um menschliche Unterstützung bitten. Sobald der Mensch korrigierendes Feedback gibt, kann das Modell diese Erkenntnis für die Zukunft berücksichtigen.

Dieser iterative und dynamische Ansatz ermöglicht es dem Modell, sich kontinuierlich zu verbessern. So ist es nicht nur ein Einmal-System, sondern lernt im Verlauf einer Sitzung auch aus seinen Fehlern.

![Selbstkorrekturmechanismus](../../../translated_images/de/self-correction.da87f3783b7f174b.webp)

## Grenzen der Autonomie

Trotz seiner Autonomie innerhalb einer Aufgabe ist Agentic RAG nicht mit künstlicher allgemeiner Intelligenz gleichzusetzen. Seine „agentischen“ Fähigkeiten sind auf die Tools, Datenquellen und Richtlinien beschränkt, die von menschlichen Entwicklern vorgegeben werden. Es kann keine eigenen Tools erfinden und die festgelegten Domänengrenzen nicht überschreiten. Stattdessen zeichnet es sich dadurch aus, die verfügbaren Ressourcen dynamisch zu orchestrieren.
Zu den wichtigsten Unterschieden gegenüber fortgeschritteneren KI-Formen gehören:

1. **Domänenspezifische Autonomie:** Agentic-RAG-Systeme konzentrieren sich darauf, von Benutzern definierte Ziele innerhalb einer bekannten Domäne zu erreichen. Dazu setzen sie Strategien wie das Umformulieren von Abfragen oder die Tool-Auswahl ein, um die Ergebnisse zu verbessern.
2. **Abhängigkeit von der Infrastruktur:** Die Fähigkeiten des Systems hängen von den Tools und Daten ab, die von Entwicklern integriert wurden. Ohne menschliches Eingreifen kann es diese Grenzen nicht überschreiten.
3. **Einhaltung von Leitplanken:** Ethische Richtlinien, Compliance-Vorgaben und Geschäftsrichtlinien bleiben sehr wichtig. Die Freiheiten des Agenten werden stets durch Sicherheitsmaßnahmen und Aufsichtsmechanismen eingeschränkt (hoffentlich?)

## Praktische Anwendungsfälle und Nutzen

Agentic RAG eignet sich besonders gut für Szenarien, die iterative Verfeinerung und Präzision erfordern:

1. **Umgebungen, in denen Korrektheit an erster Stelle steht:** Bei Compliance-Prüfungen, regulatorischen Analysen oder juristischen Recherchen kann das agentische Modell Fakten wiederholt überprüfen, mehrere Quellen heranziehen und Abfragen umformulieren, bis es eine gründlich geprüfte Antwort liefert.
2. **Komplexe Datenbankinteraktionen:** Bei strukturierten Daten, bei denen Abfragen häufig fehlschlagen oder angepasst werden müssen, kann das System seine Abfragen mithilfe von Azure SQL oder Microsoft Fabric OneLake autonom verfeinern. So wird sichergestellt, dass der abschließende Abruf der Absicht des Benutzers entspricht.
3. **Umfangreiche Workflows:** Länger andauernde Sitzungen können sich weiterentwickeln, wenn neue Informationen verfügbar werden. Agentic RAG kann fortlaufend neue Daten einbeziehen und seine Strategien anpassen, während es mehr über den Problemraum erfährt.

## Governance, Transparenz und Vertrauen

Je autonomer diese Systeme bei ihrem Reasoning werden, desto wichtiger sind Governance und Transparenz:

- **Erklärbares Reasoning:** Das Modell kann einen Prüfpfad zu den gestellten Abfragen, den herangezogenen Quellen und den Reasoning-Schritten bereitstellen, die zu seiner Schlussfolgerung geführt haben. Tools wie Azure AI Content Safety und Azure AI Tracing / GenAIOps können dazu beitragen, Transparenz zu wahren und Risiken zu mindern.
- **Bias-Kontrolle und ausgewogener Abruf:** Entwickler können Abrufstrategien so anpassen, dass ausgewogene und repräsentative Datenquellen berücksichtigt werden, und Ausgaben regelmäßig prüfen, um mithilfe benutzerdefinierter Modelle Verzerrungen oder verzerrte Muster zu erkennen. Das gilt für fortgeschrittene Data-Science-Organisationen, die Azure Machine Learning verwenden.
- **Menschliche Aufsicht und Compliance:** Bei sensiblen Aufgaben bleibt eine menschliche Überprüfung unerlässlich. Agentic RAG ersetzt bei Entscheidungen mit hohen Risiken nicht das menschliche Urteilsvermögen – es erweitert es, indem es gründlicher geprüfte Optionen bereitstellt.

Tools, die eine klare Aufzeichnung der Aktionen bereitstellen, sind unverzichtbar. Ohne sie kann das Debuggen eines mehrstufigen Prozesses sehr schwierig sein. Hier ist ein Beispiel für einen Agentenlauf von Literal AI (dem Unternehmen hinter Chainlit):

![Beispiel für einen Agentenlauf](../../../translated_images/de/AgentRunExample.471a94bc40cbdc0c.webp)

## Fazit

Agentic RAG ist eine natürliche Weiterentwicklung der Art und Weise, wie KI-Systeme komplexe, datenintensive Aufgaben bewältigen. Durch ein Interaktionsmuster in Schleifen, die autonome Auswahl von Tools und die Verfeinerung von Abfragen bis zum Erreichen eines hochwertigen Ergebnisses entwickelt sich das System über die statische Befolgung von Prompts hinaus zu einem anpassungsfähigeren, kontextbewussten Entscheidungsträger. Obwohl diese Fähigkeiten weiterhin durch von Menschen definierte Infrastrukturen und ethische Richtlinien begrenzt sind, ermöglichen sie umfassendere, dynamischere und letztlich nützlichere KI-Interaktionen für Unternehmen und Endbenutzer.

### Noch Fragen zu Agentic RAG?

Tritt dem [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) bei, um andere Lernende kennenzulernen, an Sprechstunden teilzunehmen und Antworten auf deine Fragen zu KI-Agents zu erhalten.

## Zusätzliche Ressourcen

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Implementierung von Retrieval-Augmented Generation (RAG) mit Azure OpenAI Service: Erfahre, wie du deine eigenen Daten mit Azure OpenAI Service nutzen kannst. Dieses Microsoft Learn-Modul bietet eine umfassende Anleitung zur Implementierung von RAG</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Evaluierung und Beobachtbarkeit in Microsoft Foundry</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Was ist Agentic RAG? | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentic RAG: Ein vollständiger Leitfaden zu agentenbasierter Retrieval-Augmented Generation – Neuigkeiten zu Generation RAG</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">Agentenbasiertes RAG: Bringen Sie Ihr RAG mit Abfrage-Neuformulierung und Self-Query auf Touren! Hugging Face Open-Source-AI-Kochbuch</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Agentenbasierte Ebenen zu RAG hinzufügen</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">Die Zukunft wissensbasierter Assistenten: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">So erstellen Sie agentenbasierte RAG-Systeme</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Microsoft Foundry Agent Service zum Skalieren Ihrer KI-Agenten verwenden</a>

### Wissenschaftliche Arbeiten

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: Iterative Verfeinerung mit Selbst-Feedback</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: Sprachagenten mit verbalem bestärkendem Lernen</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: Große Sprachmodelle können sich durch interaktive Werkzeugkritik selbst korrigieren</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Agentenbasierte Retrieval-Augmented Generation: Eine Übersicht über agentenbasiertes RAG</a>

## Smoke-Testen dieses Agenten (optional)

Nachdem Sie in [Lektion 16](../16-deploying-scalable-agents/README.md) gelernt haben, Agenten bereitzustellen, können Sie den `TravelRAGAgent` dieser Lektion mit [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) einem Smoke-Test unterziehen – und überprüfen, ob seine Antworten weiterhin auf der Wissensdatenbank basieren. Wie Sie ihn ausführen, erfahren Sie unter [`tests/README.md`](../tests/README.md).

## Vorherige Lektion

[Entwurfsmuster für den Werkzeugeinsatz](../04-tool-use/README.md)

## Nächste Lektion

[Vertrauenswürdige KI-Agenten entwickeln](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->