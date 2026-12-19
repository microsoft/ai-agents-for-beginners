# Agentische Protokolle verwenden (MCP, A2A und NLWeb)

[![Agentische Protokolle](../../../translated_images/de/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Klicken Sie auf das Bild oben, um das Video zu dieser Lektion anzusehen)_

Mit der zunehmenden Nutzung von KI-Agenten wächst auch der Bedarf an Protokollen, die Standardisierung und Sicherheit gewährleisten und offene Innovation unterstützen. In dieser Lektion behandeln wir drei Protokolle, die diesem Bedarf gerecht werden sollen: das Model Context Protocol (MCP), Agent-to-Agent (A2A) und das Natural Language Web (NLWeb).

## Einführung

In dieser Lektion behandeln wir:

• Wie **MCP** KI-Agenten den Zugriff auf externe Tools und Daten ermöglicht, um Aufgaben für Nutzer zu erledigen.

• Wie **A2A** Kommunikation und Zusammenarbeit zwischen verschiedenen KI-Agenten ermöglicht.

• Wie **NLWeb** natürlichsprachliche Schnittstellen auf jede Website bringt, sodass KI-Agenten deren Inhalte entdecken und mit ihnen interagieren können.

## Lernziele

• **Erkennen** des Kernzwecks und der Vorteile von MCP, A2A und NLWeb im Kontext von KI-Agenten.

• **Erklären** wie jedes Protokoll die Kommunikation und Interaktion zwischen LLMs, Tools und anderen Agenten ermöglicht.

• **Erkennen** der unterschiedlichen Rollen, die jedes Protokoll beim Aufbau komplexer agentischer Systeme spielt.

## Model Context Protocol

Das **Model Context Protocol (MCP)** ist ein offener Standard, der Anwendungen eine standardisierte Möglichkeit bietet, LLMs Kontext und Tools bereitzustellen. Dadurch entsteht ein „universeller Adapter“ für verschiedene Datenquellen und Tools, mit denen sich KI-Agenten auf einheitliche Weise verbinden können.

Sehen wir uns die Komponenten von MCP, seine Vorteile gegenüber der direkten Verwendung von APIs und ein Beispiel dafür an, wie KI-Agenten einen MCP-Server nutzen könnten.

### MCP-Kernkomponenten

MCP basiert auf einer **Client-Server-Architektur** mit den folgenden Kernkomponenten:

• **Hosts** sind LLM-Anwendungen (zum Beispiel ein Code-Editor wie VSCode,) die Verbindungen zu einem MCP-Server herstellen.

• **Clients** sind Komponenten innerhalb der Host-Anwendung, die Einzelverbindungen zu Servern aufrechterhalten.

• **Server** sind schlanke Programme, die bestimmte Funktionen bereitstellen.

Das Protokoll umfasst drei grundlegende Primitive, also die Funktionen eines MCP-Servers:

• **Tools**: Dies sind einzelne Aktionen oder Funktionen, die ein KI-Agent aufrufen kann, um eine Aktion auszuführen. Ein Wetterdienst könnte beispielsweise ein Tool „get weather“ oder ein E-Commerce-Server ein Tool „purchase product“ bereitstellen. MCP-Server geben in ihrer Funktionsübersicht den Namen und die Beschreibung jedes Tools sowie dessen Eingabe-/und Ausgabeschema an.

• **Ressourcen**: Dies sind schreibgeschützte Datenelemente oder Dokumente, die ein MCP-Server bereitstellen kann und die Clients bei Bedarf abrufen können. Beispiele sind Dateiinhalte, Datenbankeinträge oder Protokolldateien. Ressourcen können Text sein, (wie Code oder JSON,) oder Binärdaten, (wie Bilder oder PDFs.).

• **Prompts**: Dies sind vordefinierte Vorlagen mit vorgeschlagenen Prompts, die komplexere Workflows ermöglichen.

### Vorteile von MCP

MCP bietet erhebliche Vorteile für KI-Agenten:

• **Dynamische Tool-Erkennung**: Agenten können dynamisch eine Liste der verfügbaren Tools eines Servers samt Beschreibungen ihrer Funktionen abrufen. Im Gegensatz dazu erfordern herkömmliche APIs oft eine statische Programmierung der Integrationen. Jede API-Änderung macht dann Codeaktualisierungen erforderlich. MCP bietet einen Ansatz nach dem Motto „einmal integrieren“, der die Anpassungsfähigkeit erhöht.

• **Interoperabilität zwischen LLMs**: MCP funktioniert mit verschiedenen LLMs und ermöglicht es, Kernmodelle flexibel zu wechseln, um ihre Leistung zu vergleichen.

• **Standardisierte Sicherheit**: MCP umfasst eine standardisierte Authentifizierungsmethode, die die Skalierbarkeit beim Hinzufügen des Zugriffs auf weitere MCP-Server verbessert. Das ist einfacher, als unterschiedliche Schlüssel und Authentifizierungsmethoden für verschiedene herkömmliche APIs zu verwalten.

### MCP-Beispiel

![MCP-Diagramm](../../../translated_images/de/mcp-diagram.e4ca1cbd551444a1.webp)

Stellen Sie sich vor, ein Nutzer möchte mithilfe eines MCP-basierten KI-Assistenten einen Flug buchen.

1. **Verbindung**: Der KI-Assistent (der MCP-Client) stellt eine Verbindung zu einem von einer Fluggesellschaft bereitgestellten MCP-Server her.

2. **Tool-Erkennung**: Der Client fragt den MCP-Server der Fluggesellschaft: „Welche Tools stehen zur Verfügung?“ Der Server antwortet mit Tools wie „search flights“ und „book flights“.

3. **Tool-Aufruf**: Anschließend bitten Sie den KI-Assistenten: „Bitte suche einen Flug von Portland nach Honolulu.“ Der KI-Assistent erkennt mithilfe seines LLM, dass er das Tool „search flights“ aufrufen muss, und übergibt die entsprechenden Parameter, (Abflugort, Zielort,) an den MCP-Server.

4. **Ausführung und Antwort**: Der MCP-Server fungiert als Wrapper und tätigt den eigentlichen Aufruf an die interne Buchungs-API der Fluggesellschaft. Anschließend empfängt er die Fluginformationen, (z. B. JSON-Daten,) und sendet sie an den KI-Assistenten zurück.

5. **Weitere Interaktion**: Der KI-Assistent zeigt die Flugoptionen an. Sobald Sie einen Flug auswählen, kann der Assistent das Tool „book flight“ auf demselben MCP-Server aufrufen und so die Buchung abschließen.

## Agent-to-Agent-Protokoll (A2A)

Während MCP sich auf die Verbindung von LLMs mit Tools konzentriert, geht das **Agent-to-Agent- (A2A-) Protokoll** einen Schritt weiter, indem es Kommunikation und Zusammenarbeit zwischen verschiedenen KI-Agenten ermöglicht. A2A verbindet KI-Agenten über verschiedene Organisationen, Umgebungen und Technologie-Stacks hinweg, damit sie eine gemeinsame Aufgabe erledigen können.

Wir betrachten die Komponenten und Vorteile von A2A sowie ein Beispiel für den Einsatz in unserer Reiseanwendung.

Das [travel-agent-Notebook](./code_samples/11-a2a-agent-framework.ipynb) übermittelt Nachrichten zwischen Agenten innerhalb eines Python-Prozesses. Es verwendet die [standardmäßige Kurseinrichtung](../00-course-setup/README.md), keinen A2A-Client oder -Server.

Um stattdessen eine Verbindung zu einem entfernten A2A-Agenten herzustellen, installieren Sie die [optionalen A2A-Anforderungen](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) in derselben Umgebung. Führen Sie im Stammverzeichnis des Repositorys `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`aus. Dadurch wird die Vorschauversion des `agent-framework-a2a` Adapters von Microsoft und die kompatible `a2a-sdk` Protokollbibliothek installiert. Siehe [Verbindung mit einem A2A-Agenten herstellen](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) für ein Client-Beispiel.

### A2A-Kernkomponenten

A2A ermöglicht die Kommunikation zwischen Agenten und ihre Zusammenarbeit, um eine Teilaufgabe des Nutzers zu erledigen. Jede Protokollkomponente trägt dazu bei:

#### Agent Card

Ähnlich wie ein MCP-Server eine Liste mit Tools bereitstellt, enthält eine Agent Card:
- Den Namen des Agenten.
- Eine **Beschreibung der allgemeinen Aufgaben,** die er erledigt.
- Eine **Liste bestimmter Fähigkeiten** mit Beschreibungen, die anderen Agenten (oder sogar menschlichen Nutzern) helfen zu verstehen, wann und warum sie diesen Agenten aufrufen möchten.
- Die **aktuelle Endpoint-URL** des Agenten
- Die **Version** und **Funktionen** des Agenten, etwa Streaming-Antworten und Push-Benachrichtigungen.

#### Agent Executor

Der Agent Executor ist dafür verantwortlich, **den Kontext des Nutzer-Chats an den entfernten Agenten weiterzugeben.**, Der entfernte Agent benötigt diesen Kontext, um die zu erledigende Aufgabe zu verstehen. Auf einem A2A-Server verwendet ein Agent sein eigenes Large Language Model, (LLM,) um eingehende Anfragen zu verarbeiten und Aufgaben mit seinen eigenen internen Tools auszuführen.

#### Artefakt

Sobald ein entfernter Agent die angeforderte Aufgabe erledigt hat, wird das Arbeitsergebnis als Artefakt erstellt. Ein Artefakt **enthält das Ergebnis der Arbeit des Agenten,**, eine **Beschreibung der erledigten Aufgabe**, und den **Textkontext,** der über das Protokoll übermittelt wird. Nach dem Senden des Artefakts wird die Verbindung zum entfernten Agenten geschlossen, bis sie wieder benötigt wird.

#### Ereigniswarteschlange

Diese Komponente dient dazu, **Aktualisierungen zu verarbeiten und Nachrichten weiterzugeben.**. In Produktionsumgebungen ist sie für agentische Systeme besonders wichtig, um zu verhindern, dass die Verbindung zwischen Agenten beendet wird, bevor eine Aufgabe abgeschlossen ist – insbesondere, wenn dies länger dauern kann.

### Vorteile von A2A

• **Verbesserte Zusammenarbeit**: Agenten verschiedener Anbieter und Plattformen können miteinander interagieren, Kontext austauschen und zusammenarbeiten. Dies ermöglicht nahtlose Automatisierung über Systeme hinweg, die traditionell nicht miteinander verbunden sind.

• **Flexibilität bei der Modellauswahl**: Jeder A2A-Agent kann selbst entscheiden, welches LLM er zur Bearbeitung seiner Anfragen einsetzt. Dadurch lassen sich die Modelle für jeden Agenten optimieren oder feinabstimmen – anders als bei manchen MCP-Szenarien mit einer einzelnen LLM-Verbindung.

• **Integrierte Authentifizierung**: Die Authentifizierung ist direkt in das A2A-Protokoll integriert und bietet einen robusten Sicherheitsrahmen für die Interaktion zwischen Agenten.

### A2A-Beispiel

![A2A-Diagramm](../../../translated_images/de/A2A-Diagram.8666928d648acc26.webp)

Sehen wir uns das Beispiel der Reisebuchung noch einmal an, diesmal mit A2A.

1. **Nutzeranfrage an mehrere Agenten**: Ein Nutzer interagiert mit einem A2A-Client namens „Travel Agent“,/vielleicht mit der Bitte: „Bitte buche für nächste Woche eine komplette Reise nach Honolulu, einschließlich Flügen, Hotel und Mietwagen.“

2. **Koordination durch den Travel Agent**: Der Travel Agent empfängt diese komplexe Anfrage. Mithilfe seines LLM analysiert er die Aufgabe und entscheidet, dass er mit anderen spezialisierten Agenten interagieren muss.

3. **Kommunikation zwischen Agenten**: Der Travel Agent verwendet dann das A2A-Protokoll, um eine Verbindung zu nachgelagerten Agenten herzustellen, etwa zu einem „Airline Agent“, einem „Hotel Agent“ und einem „Car Rental Agent“, die von verschiedenen Unternehmen erstellt wurden.

4. **Delegierte Aufgabenausführung**: Der Travel Agent sendet bestimmte Aufgaben an diese spezialisierten Agenten, (z. B. „Flüge nach Honolulu finden“, „Ein Hotel buchen“ oder „Ein Auto mieten“.)Jeder dieser spezialisierten Agenten verwendet sein eigenes LLM und seine eigenen Tools (bei denen es sich auch um MCP-Server handeln könnte,)und erledigt seinen jeweiligen Teil der Buchung.

5. **Zusammengefasste Antwort**: Sobald alle nachgelagerten Agenten ihre Aufgaben erledigt haben, fasst der Travel Agent die Ergebnisse zusammen, (also Flugdaten, Hotelbestätigung und Mietwagenbuchung,) und sendet dem Nutzer eine umfassende Antwort im Chat-Stil.

## Natural Language Web (NLWeb)

Websites sind seit Langem der wichtigste Weg für Nutzer, auf Informationen und Daten im Internet zuzugreifen.

Sehen wir uns die verschiedenen Komponenten und Vorteile von NLWeb sowie ein Beispiel dafür an, wie NLWeb funktioniert, anhand unserer Reiseanwendung.

### NLWeb-Komponenten

- **NLWeb-Anwendung (Kern-Servicecode)**: Das System, das natürlichsprachliche Fragen verarbeitet. Es verbindet die verschiedenen Teile der Plattform, um Antworten zu erstellen. Man kann es sich als **Motor für die natürlichsprachlichen Funktionen** einer Website vorstellen.

- **NLWeb-Protokoll**: Dies ist ein **grundlegender Regelsatz für die Interaktion in natürlicher Sprache** mit einer Website. Es gibt Antworten im JSON-Format zurück, (oft unter Verwendung von Schema.org.)Ziel ist es, eine einfache Grundlage für das „KI-Web“ zu schaffen – so wie HTML das Teilen von Dokumenten im Internet ermöglicht hat.

- **MCP-Server (Model Context Protocol-Endpunkt)**: Jede NLWeb-Implementierung funktioniert auch als **MCP-Server.**. Das bedeutet, sie kann **Tools (wie eine „ask“-Methode) und Daten** mit anderen KI-Systemen teilen. In der Praxis können KI-Agenten dadurch die Inhalte und Funktionen der Website nutzen, sodass die Website Teil des umfassenderen „Agentenökosystems“ wird.

- **Einbettungsmodelle**: Diese Modelle werden verwendet, um **Website-Inhalte in numerische Darstellungen, sogenannte Vektoren, umzuwandeln.** (Einbettungen). Diese Vektoren erfassen Bedeutungen so, dass Computer sie vergleichen und durchsuchen können. Sie werden in einer speziellen Datenbank gespeichert, und Nutzer können auswählen, welches Einbettungsmodell sie verwenden möchten.

- **Vektordatenbank (Abrufmechanismus)**: Diese Datenbank **speichert die Einbettungen der Website-Inhalte.**. Wenn jemand eine Frage stellt, durchsucht NLWeb die Vektordatenbank, um schnell die relevantesten Informationen zu finden. Die Ergebnisse werden als schnelle Liste möglicher Antworten ausgegeben, sortiert nach Ähnlichkeit. NLWeb funktioniert mit verschiedenen Vektorspeichersystemen wie Qdrant, Snowflake, Milvus, Azure AI Search und Elasticsearch.

### NLWeb anhand eines Beispiels

![NLWeb](../../../translated_images/de/nlweb-diagram.c1e2390b310e5fe4.webp)

Betrachten wir noch einmal unsere Website zur Reisebuchung – diesmal mit NLWeb.

1. **Datenaufnahme**: Die vorhandenen Produktkataloge der Reisewebsite, (z. B. Flugangebote, Hotelbeschreibungen und Reisepakete,) werden mit Schema.org formatiert oder über RSS-Feeds geladen. Die Tools von NLWeb nehmen diese strukturierten Daten auf, erstellen Einbettungen und speichern sie in einer lokalen oder entfernten Vektordatenbank.

2. **Natürlichsprachliche Abfrage (Mensch)**: Ein Nutzer besucht die Website und gibt statt durch Menüs zu navigieren in eine Chat-Oberfläche ein: „Finde für nächste Woche ein familienfreundliches Hotel in Honolulu mit Pool.“

3. **NLWeb-Verarbeitung**: Die NLWeb-Anwendung empfängt diese Abfrage. Sie sendet sie zur Auswertung an ein LLM und durchsucht gleichzeitig ihre Vektordatenbank nach relevanten Hoteleinträgen.

4. **Präzise Ergebnisse**: Das LLM hilft dabei, die Suchergebnisse aus der Datenbank zu interpretieren, anhand der Kriterien „familienfreundlich“, „Pool“ und „Honolulu“ die besten Treffer zu finden und anschließend eine natürlichsprachliche Antwort zu formulieren. Entscheidend ist, dass sich die Antwort auf tatsächliche Hotels aus dem Website-Katalog bezieht und keine erfundenen Informationen enthält.

5. **Interaktion mit KI-Agenten**: Da NLWeb als MCP-Server fungiert, könnte sich auch ein externer KI-Reiseagent mit dieser NLWeb-Instanz der Website verbinden. Der KI-Agent könnte dann die `ask` MCP-Methode verwenden, um die Website direkt abzufragen: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. Die NLWeb-Instanz würde die Anfrage verarbeiten und dabei ihre Datenbank mit Restaurantinformationen nutzen, (sofern diese geladen wurde,)und eine strukturierte JSON-Antwort zurückgeben.

### Noch Fragen zu MCP,/A2A/oder NLWeb?

Treten Sie dem [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) bei, um andere Lernende kennenzulernen, an Sprechstunden teilzunehmen und Antworten auf Ihre Fragen zu KI-Agenten zu erhalten.

## Ressourcen

- [MCP für Einsteiger](https://aka.ms/mcp-for-beginners)  
- [MCP-Tools des Agent Frameworks](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Zu MCP SDK 2.x migrieren](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [NLWeb-Repository](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## Vorherige Lektion

[KI-Agenten in der Produktion](../10-ai-agents-production/README.md)

## Nächste Lektion

[Kontextentwicklung für KI-Agenten](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->