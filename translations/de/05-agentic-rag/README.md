[![Agentic RAG](../../../translated_images/de/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Klicken Sie oben auf das Bild, um das Video zu dieser Lektion anzusehen)_

# Agentic RAG

Diese Lektion bietet einen umfassenden Überblick über Agentic Retrieval-Augmented Generation (Agentic RAG), ein aufkommendes KI-Paradigma, bei dem große Sprachmodelle (LLMs) autonom ihre nächsten Schritte planen und dabei Informationen aus externen Quellen abrufen. Im Gegensatz zu statischen Mustern, bei denen erst abgerufen und dann gelesen wird, umfasst Agentic RAG iterative Aufrufe des LLM, unterbrochen von Tool- oder Funktionsaufrufen und strukturierten Ausgaben. Das System bewertet die Ergebnisse, präzisiert Abfragen, ruft bei Bedarf weitere Tools auf und setzt diesen Zyklus fort, bis eine zufriedenstellende Lösung erreicht ist.

## Einführung

Für das [Python-Notebook](./code_samples/05-python-agent-framework.ipynb), vervollständigen Sie die [Einrichtung des Foundry-Notebooks](../00-course-setup/README.md#verify-your-setup). Die Wissensdatenbank befindet sich im Arbeitsspeicher: Ein Azure AI Search-Dienst, ein Index oder ein Schlüssel ist nicht erforderlich.

In dieser Lektion geht es um

- **Agentic RAG verstehen:**  Das aufkommende KI-Paradigma kennenlernen, bei dem große Sprachmodelle (LLMs) autonom ihre nächsten Schritte planen und dabei Informationen aus externen Datenquellen abrufen.
- **Das iterative Maker-Checker-Prinzip verstehen:** Die Schleife iterativer Aufrufe des LLM verstehen, die von Tool- oder Funktionsaufrufen und strukturierten Ausgaben unterbrochen werden und die Korrektheit verbessern sowie fehlerhafte Abfragen bewältigen sollen.
- **Praktische Anwendungen erkunden:** Szenarien erkennen, in denen Agentic RAG besonders geeignet ist, etwa Umgebungen mit höchster Priorität auf Korrektheit, komplexe Datenbankinteraktionen und umfangreiche Workflows.

## Lernziele

Nach Abschluss dieser Lektion wissen Sie, wie Sie/verstehen:

- **Agentic RAG verstehen:** Das aufkommende KI-Paradigma kennenlernen, bei dem große Sprachmodelle (LLMs) autonom ihre nächsten Schritte planen und dabei Informationen aus externen Datenquellen abrufen.
- **Iteratives Maker-Checker-Prinzip:** Das Konzept einer Schleife iterativer Aufrufe des LLM verstehen, die von Tool- oder Funktionsaufrufen und strukturierten Ausgaben unterbrochen werden und die Korrektheit verbessern sowie fehlerhafte Abfragen bewältigen sollen.
- **Den Denkprozess selbst steuern:** Die Fähigkeit des Systems verstehen, seinen Denkprozess selbst zu steuern und Entscheidungen zur Problemlösung zu treffen, ohne auf vordefinierte Abläufe angewiesen zu sein.
- **Workflow:** Verstehen, wie ein agentisches Modell selbstständig entscheidet, Berichte zu Markttrends abzurufen, Wettbewerberdaten zu ermitteln, interne Vertriebskennzahlen abzugleichen, Erkenntnisse zusammenzufassen und die Strategie zu bewerten.
- **Iterative Schleifen, Toolintegration und Speicher:** Erfahren, wie sich das System auf ein iteratives Interaktionsmuster stützt und über mehrere Schritte hinweg Zustand und Speicher beibehält, um Wiederholungsschleifen zu vermeiden und fundierte Entscheidungen zu treffen.
- **Umgang mit Fehlerszenarien und Selbstkorrektur:** Die robusten Selbstkorrekturmechanismen des Systems erkunden, darunter Iterationen und erneute Abfragen, die Verwendung von Diagnosetools und die Möglichkeit, auf menschliche Aufsicht zurückzugreifen.
- **Grenzen der Autonomie:** Die Einschränkungen von Agentic RAG verstehen, insbesondere die domänenspezifische Autonomie, die Abhängigkeit von der Infrastruktur und die Einhaltung von Leitplanken.
- **Praktische Anwendungsfälle und Nutzen:** Szenarien erkennen, in denen Agentic RAG besonders geeignet ist, etwa Umgebungen mit höchster Priorität auf Korrektheit, komplexe Datenbankinteraktionen und umfangreiche Workflows.
- **Governance, Transparenz und Vertrauen:** Die Bedeutung von Governance und Transparenz kennenlernen, einschließlich nachvollziehbarer Schlussfolgerungen, Bias-Kontrolle und menschlicher Aufsicht.

## Was ist Agentic RAG?

Agentic Retrieval-Augmented Generation (Agentic RAG) ist ein aufkommendes KI-Paradigma, bei dem große Sprachmodelle (LLMs) autonom ihre nächsten Schritte planen und dabei Informationen aus externen Quellen abrufen. Im Gegensatz zu statischen Mustern, bei denen erst abgerufen und dann gelesen wird, umfasst Agentic RAG iterative Aufrufe des LLM, unterbrochen von Tool- oder Funktionsaufrufen und strukturierten Ausgaben. Das System bewertet die Ergebnisse, präzisiert Abfragen, ruft bei Bedarf weitere Tools auf und setzt diesen Zyklus fort, bis eine zufriedenstellende Lösung erreicht ist. Dieser iterative „Maker-Checker“-Ansatz verbessert die Korrektheit, bewältigt fehlerhafte Abfragen und sorgt für hochwertige Ergebnisse.

Das System steuert seinen Denkprozess aktiv selbst, formuliert fehlgeschlagene Abfragen neu, wählt andere Abrufmethoden und kombiniert mehrere Tools – etwa die Vektorsuche in Azure AI Search, SQL-Datenbanken oder benutzerdefinierte APIs –, bevor es seine Antwort fertigstellt. Das entscheidende Merkmal eines agentischen Systems ist seine Fähigkeit, den eigenen Denkprozess selbst zu steuern. Herkömmliche RAG-Implementierungen folgen vordefinierten Abläufen, während ein agentisches System die Abfolge der Schritte autonom anhand der Qualität der gefundenen Informationen bestimmt.

## Agentic Retrieval-Augmented Generation definieren (Agentic RAG)

Agentic Retrieval-Augmented Generation (Agentic RAG) ist ein aufkommendes Paradigma der KI-Entwicklung, bei dem LLMs nicht nur Informationen aus externen Datenquellen abrufen, sondern auch autonom ihre nächsten Schritte planen. Im Gegensatz zu statischen Mustern, bei denen erst abgerufen und dann gelesen wird, oder sorgfältig skriptgesteuerten Prompt-Sequenzen umfasst Agentic RAG eine Schleife iterativer Aufrufe des LLM, unterbrochen von Tool- oder Funktionsaufrufen und strukturierten Ausgaben. Bei jedem Schritt bewertet das System die erhaltenen Ergebnisse, entscheidet, ob es seine Abfragen präzisieren soll, ruft bei Bedarf weitere Tools auf und setzt diesen Zyklus fort, bis eine zufriedenstellende Lösung erreicht ist.

Dieser iterative „Maker-Checker“-Betriebsansatz soll die Korrektheit verbessern und fehlerhafte Abfragen an strukturierte Datenbanken bewältigen (z. B. NL2SQL), um ausgewogene und hochwertige Ergebnisse sicherzustellen. Statt sich ausschließlich auf sorgfältig entwickelte Prompt-Ketten zu verlassen, steuert das System seinen Denkprozess aktiv selbst. Es kann fehlgeschlagene Abfragen neu formulieren, andere Abrufmethoden auswählen und mehrere Tools – etwa die Vektorsuche in Azure AI Search, SQL-Datenbanken oder benutzerdefinierte APIs – kombinieren, bevor es seine Antwort fertigstellt. Dadurch entfällt die Notwendigkeit übermäßig komplexer Orchestrierungsframeworks. Stattdessen kann eine relativ einfache Schleife aus „LLM-Aufruf → Tool-Verwendung → LLM-Aufruf → …“ anspruchsvolle und gut fundierte Ausgaben hervorbringen.

![Zentrale Schleife von Agentic RAG](../../../translated_images/de/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Den Denkprozess selbst steuern

Das entscheidende Merkmal, das ein System „agentisch“ macht, ist seine Fähigkeit, den eigenen Denkprozess selbst zu steuern. Herkömmliche RAG-Implementierungen sind oft darauf angewiesen, dass Menschen dem Modell einen Ablauf vorgeben: eine Gedankenkette, die festlegt, was wann abgerufen werden soll.
Ein wirklich agentisches System entscheidet jedoch intern, wie es an ein Problem herangeht. Es führt nicht einfach ein Skript aus, sondern bestimmt autonom die Abfolge der Schritte anhand der Qualität der gefundenen Informationen.
Wenn es beispielsweise eine Produktmarketingstrategie erstellen soll, verlässt es sich nicht allein auf einen Prompt, der den gesamten Recherche- und Entscheidungsablauf vorgibt. Stattdessen entscheidet das agentische Modell selbstständig, Folgendes zu tun:

1. Aktuelle Berichte zu Markttrends mithilfe von Bing Web Grounding abrufen
2. Relevante Daten zu Wettbewerbern mithilfe von Azure AI Search ermitteln.
3.	Historische interne Vertriebskennzahlen mithilfe von Azure SQL Database abgleichen.
4. Die Erkenntnisse zu einer schlüssigen Strategie zusammenführen, orchestriert über Azure OpenAI Service.
5.	Die Strategie auf Lücken oder Widersprüche prüfen und bei Bedarf eine weitere Abrufrunde anstoßen.
Alle diese Schritte – Abfragen präzisieren, Quellen auswählen und so lange iterieren, bis die Antwort „zufriedenstellend“ ist – werden vom Modell bestimmt und nicht von einem Menschen vorab festgelegt.

## Iterative Schleifen, Toolintegration und Speicher

![Architektur der Toolintegration](../../../translated_images/de/tool-integration.0f569710b5c17c10.webp)

Ein agentisches System basiert auf einem iterativen Interaktionsmuster:

- **Erster Aufruf:** Das Ziel des Benutzers (auch bekannt als Benutzer-Prompt) wird dem LLM vorgelegt.
- **Toolaufruf:** Wenn das Modell fehlende Informationen oder mehrdeutige Anweisungen erkennt, wählt es ein Tool oder eine Abrufmethode aus – beispielsweise eine Abfrage an eine Vektordatenbank (z. B. Azure AI Search Hybrid Search über private Daten) oder einen strukturierten SQL-Aufruf –, um weiteren Kontext zu erfassen.
- **Bewertung und Verfeinerung:** Nach Prüfung der zurückgegebenen Daten entscheidet das Modell, ob die Informationen ausreichen. Falls nicht, präzisiert es die Abfrage, probiert ein anderes Tool aus oder passt sein Vorgehen an.
- **Bis zum Erreichen eines zufriedenstellenden Ergebnisses wiederholen:** Dieser Zyklus wird fortgesetzt, bis das Modell feststellt, dass genügend Klarheit und Belege für eine fundierte abschließende Antwort vorliegen.
- **Speicher und Zustand:** Da das System über mehrere Schritte hinweg Zustand und Speicher beibehält, kann es sich an frühere Versuche und deren Ergebnisse erinnern, Wiederholungsschleifen vermeiden und im weiteren Verlauf fundiertere Entscheidungen treffen.

Mit der Zeit entsteht so der Eindruck eines sich weiterentwickelnden Verständnisses, das es dem Modell ermöglicht, komplexe Aufgaben mit mehreren Schritten zu bewältigen, ohne dass ein Mensch ständig eingreifen oder den Prompt umgestalten muss.

## Umgang mit Fehlerszenarien und Selbstkorrektur

Zur Autonomie von Agentic RAG gehören auch robuste Selbstkorrekturmechanismen. Wenn das System in eine Sackgasse gerät – etwa irrelevante Dokumente abruft oder auf fehlerhafte Abfragen stößt –, kann es:

- **Iterieren und erneut abfragen:** Statt Antworten mit geringem Mehrwert zurückzugeben, versucht das Modell neue Suchstrategien, formuliert Datenbankabfragen um oder greift auf alternative Datensätze zurück.
- **Diagnosetools verwenden:** Das System kann zusätzliche Funktionen aufrufen, die beim Debuggen seiner Denkschritte oder beim Überprüfen der Korrektheit abgerufener Daten helfen. Tools wie Azure AI Tracing werden wichtig sein, um eine robuste Beobachtbarkeit und Überwachung zu ermöglichen.
- **Auf menschliche Aufsicht zurückgreifen:** Bei Szenarien mit hohem Risiko oder wiederholten Fehlschlägen kann das Modell auf Unsicherheiten hinweisen und menschliche Anleitung anfordern. Sobald der Mensch korrigierendes Feedback gibt, kann das Modell diese Erkenntnis künftig berücksichtigen.

Dieser iterative und dynamische Ansatz ermöglicht es dem Modell, sich kontinuierlich zu verbessern. So handelt es sich nicht nur um ein System mit einem einzigen Versuch, sondern um eines, das im Verlauf einer Sitzung aus seinen Fehlern lernt.

![Selbstkorrekturmechanismus](../../../translated_images/de/self-correction.da87f3783b7f174b.webp)

## Grenzen der Autonomie

Trotz seiner Autonomie innerhalb einer Aufgabe ist Agentic RAG nicht mit künstlicher allgemeiner Intelligenz gleichzusetzen. Seine „agentischen“ Fähigkeiten sind auf die Tools, Datenquellen und Richtlinien beschränkt, die von menschlichen Entwicklern bereitgestellt werden. Es kann keine eigenen Tools erfinden oder die festgelegten Domänengrenzen überschreiten. Seine Stärke liegt vielmehr darin, die verfügbaren Ressourcen dynamisch zu orchestrieren.
Zu den wesentlichen Unterschieden gegenüber fortgeschritteneren KI-Formen gehören:

1. **Domänenspezifische Autonomie:** Agentic-RAG-Systeme konzentrieren sich darauf, vom Benutzer vorgegebene Ziele innerhalb einer bekannten Domäne zu erreichen. Dabei setzen sie Strategien wie das Umschreiben von Abfragen oder die Auswahl von Tools ein, um bessere Ergebnisse zu erzielen.
2. **Abhängigkeit von der Infrastruktur:** Die Fähigkeiten des Systems hängen von den Tools und Daten ab, die Entwickler integrieren. Ohne menschliches Eingreifen kann es diese Grenzen nicht überwinden.
3. **Einhaltung von Leitplanken:** Ethische Richtlinien, Compliance-Regeln und Unternehmensrichtlinien bleiben sehr wichtig. Die Freiheit des Agenten ist stets durch Sicherheitsmaßnahmen und Aufsichtsmechanismen eingeschränkt (hoffentlich?)

## Praktische Anwendungsfälle und Nutzen

Agentic RAG eignet sich besonders für Szenarien, die iterative Verfeinerung und Präzision erfordern:

1. **Umgebungen mit höchster Priorität auf Korrektheit:** Bei Compliance-Prüfungen, regulatorischen Analysen oder juristischen Recherchen kann das agentische Modell Fakten wiederholt überprüfen, mehrere Quellen heranziehen und Abfragen umformulieren, bis es eine gründlich geprüfte Antwort liefert.
2. **Komplexe Datenbankinteraktionen:** Bei strukturierten Daten, für die Abfragen häufig fehlschlagen oder angepasst werden müssen, kann das System seine Abfragen autonom mithilfe von Azure SQL oder Microsoft Fabric OneLake verfeinern. So wird sichergestellt, dass der endgültige Abruf der Absicht des Benutzers entspricht.
3. **Umfangreiche Workflows:** Länger andauernde Sitzungen können sich weiterentwickeln, wenn neue Informationen verfügbar werden. Agentic RAG kann kontinuierlich neue Daten einbeziehen und seine Strategien anpassen, während es mehr über den Problemraum erfährt.

## Governance, Transparenz und Vertrauen

Wenn diese Systeme beim Schlussfolgern autonomer werden, sind Governance und Transparenz entscheidend:

- **Nachvollziehbare Schlussfolgerungen:** Das Modell kann einen Prüfpfad der durchgeführten Abfragen, der herangezogenen Quellen und der Denkschritte bereitstellen, die zur Schlussfolgerung geführt haben. Tools wie Azure AI Content Safety und Azure AI Tracing / GenAIOps können dazu beitragen, Transparenz zu wahren und Risiken zu mindern.
- **Bias-Kontrolle und ausgewogener Abruf:** Entwickler können Abrufstrategien so abstimmen, dass ausgewogene und repräsentative Datenquellen berücksichtigt werden, und Ausgaben regelmäßig auf Bias oder verzerrte Muster prüfen. Für fortgeschrittene Data-Science-Organisationen können dafür benutzerdefinierte Modelle mit Azure Machine Learning eingesetzt werden.
- **Menschliche Aufsicht und Compliance:** Bei sensiblen Aufgaben bleibt die menschliche Prüfung unverzichtbar. Agentic RAG ersetzt bei Entscheidungen mit hohem Risiko nicht das menschliche Urteilsvermögen, sondern ergänzt es durch gründlicher geprüfte Optionen.

Tools, die eine klare Aufzeichnung der Aktionen bereitstellen, sind unverzichtbar. Ohne sie kann das Debuggen eines mehrstufigen Prozesses sehr schwierig sein. Sehen Sie sich das folgende Beispiel eines Agentenlaufs von Literal AI an (dem Unternehmen hinter Chainlit) für einen Agentenlauf:

![Beispiel für einen AgentRun](../../../translated_images/de/AgentRunExample.471a94bc40cbdc0c.webp)

## Fazit

Agentic RAG stellt eine natürliche Weiterentwicklung im Umgang von KI-Systemen mit komplexen, datenintensiven Aufgaben dar. Durch ein iteratives Interaktionsmuster, die autonome Auswahl von Tools und die Verfeinerung von Abfragen bis zum Erreichen eines hochwertigen Ergebnisses entwickelt sich das System über die statische Befolgung von Prompts hinaus zu einem anpassungsfähigeren, kontextbewussten Entscheidungsträger. Obwohl diese agentischen Fähigkeiten weiterhin durch von Menschen definierte Infrastrukturen und ethische Richtlinien begrenzt sind, ermöglichen sie umfassendere, dynamischere und letztlich nützlichere KI-Interaktionen für Unternehmen und Endbenutzer.

### Noch Fragen zu Agentic RAG?

Treten Sie dem [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) bei, um andere Lernende kennenzulernen, an Sprechstunden teilzunehmen und Antworten auf Ihre Fragen zu KI-Agenten zu erhalten.

## Weitere Ressourcen

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Retrieval Augmented Generation implementieren (RAG) mit Azure OpenAI Service: Erfahren Sie, wie Sie Ihre eigenen Daten mit Azure OpenAI Service verwenden. Dieses Microsoft Learn-Modul bietet eine umfassende Anleitung zur Implementierung von RAG</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Evaluierung und Beobachtbarkeit in Microsoft Foundry</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Was ist Agentic RAG? | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentic RAG: Ein vollständiger Leitfaden zur agentenbasierten Retrieval-Augmented Generation – Neuigkeiten zur Generation RAG</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">Agentisches RAG: Mit Abfrageumformulierung und Selbstabfrage dein RAG auf Touren bringen! Hugging Face Cookbook für Open-Source-KI</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Agentische Ebenen zu RAG hinzufügen</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">Die Zukunft von Wissensassistenten: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Agentische RAG-Systeme entwickeln</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Mit Microsoft Foundry Agent Service deine KI-Agenten skalieren</a>

### Wissenschaftliche Arbeiten

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: Iterative Verfeinerung mit Selbst-Feedback</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: Sprachagenten mit verbalem bestärkendem Lernen</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: Große Sprachmodelle können sich mithilfe interaktiver Werkzeugkritik selbst korrigieren</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Agentische Retrieval-Augmented Generation: Ein Überblick über agentisches RAG</a>

## Smoke-Test für diesen Agenten (Optional)

Nachdem du gelernt hast, Agenten in [Lektion 16](../16-deploying-scalable-agents/README.md), kannst du den `TravelRAGAgent` – und dabei prüfen, ob seine Antworten in der Wissensdatenbank verankert bleiben – mit [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Siehe [`tests/README.md`](../tests/README.md) für eine Anleitung zur Ausführung.

## Vorherige Lektion

[Entwurfsmuster für Werkzeugnutzung](../04-tool-use/README.md)

## Nächste Lektion

[Vertrauenswürdige KI-Agenten entwickeln](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->