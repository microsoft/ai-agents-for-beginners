# Agentische Protokolle verwenden (MCP, A2A und NLWeb)

[![Agentische Protokolle](../../../translated_images/de/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Klicken Sie auf das Bild oben, um das Video zu dieser Lektion anzusehen)_

Mit der zunehmenden Nutzung von KI-Agenten wächst auch der Bedarf an Protokollen, die Standardisierung und Sicherheit gewährleisten und offene Innovation unterstützen. In dieser Lektion behandeln wir drei Protokolle, die diesem Bedarf gerecht werden sollen: Model Context Protocol (MCP), Agent to Agent (A2A) und Natural Language Web (NLWeb).

## Einführung

In dieser Lektion behandeln wir:

• Wie **MCP** KI-Agenten den Zugriff auf externe Tools und Daten ermöglicht, um Benutzeraufgaben zu erledigen.

•  Wie **A2A** die Kommunikation und Zusammenarbeit zwischen verschiedenen KI-Agenten ermöglicht.

• Wie **NLWeb** natürliche Sprachschnittstellen auf jede Website bringt und KI-Agenten so ermöglicht, deren Inhalte zu entdecken und mit ihnen zu interagieren.

## Lernziele

• **Die wichtigsten Ziele und Vorteile** von MCP, A2A und NLWeb im Kontext von KI-Agenten **identifizieren**.

• **Erklären**, wie jedes Protokoll die Kommunikation und Interaktion zwischen LLMs, Tools und anderen Agenten ermöglicht.

• **Erkennen**, welche unterschiedlichen Rollen die einzelnen Protokolle beim Aufbau komplexer agentischer Systeme spielen.

## Model Context Protocol

Das **Model Context Protocol (MCP)** ist ein offener Standard, der eine standardisierte Möglichkeit bietet, Anwendungen Kontext und Tools für LLMs bereitzustellen. So entsteht ein „universeller Adapter“ für verschiedene Datenquellen und Tools, mit denen sich KI-Agenten auf einheitliche Weise verbinden können.

Sehen wir uns die Komponenten von MCP, die Vorteile gegenüber der direkten API-Nutzung und ein Beispiel dafür an, wie KI-Agenten einen MCP-Server verwenden könnten.

### MCP-Kernkomponenten

MCP basiert auf einer **Client-Server-Architektur**. Die Kernkomponenten sind:

• **Hosts** sind LLM-Anwendungen (zum Beispiel ein Code-Editor wie VSCode), die die Verbindungen zu einem MCP-Server herstellen.

• **Clients** sind Komponenten innerhalb der Host-Anwendung, die Einzelverbindungen zu Servern aufrechterhalten.

• **Server** sind schlanke Programme, die bestimmte Funktionen bereitstellen.

Das Protokoll umfasst drei zentrale Primitive, also die Funktionen eines MCP-Servers:

• **Tools**: Dies sind einzelne Aktionen oder Funktionen, die ein KI-Agent aufrufen kann, um eine Aktion auszuführen. Ein Wetterdienst könnte beispielsweise ein Tool „Wetter abrufen“ bereitstellen oder ein E-Commerce-Server ein Tool „Produkt kaufen“. MCP-Server veröffentlichen den Namen, die Beschreibung und das Ein-/Ausgabeschema jedes Tools in ihrer Funktionsübersicht.

• **Ressourcen**: Dies sind schreibgeschützte Datenelemente oder Dokumente, die ein MCP-Server bereitstellen kann und die Clients bei Bedarf abrufen können. Dazu gehören beispielsweise Dateiinhalte, Datenbankeinträge oder Protokolldateien. Ressourcen können Text (wie Code oder JSON) oder Binärdaten (wie Bilder oder PDFs) sein.

• **Prompts**: Dies sind vordefinierte Vorlagen, die Vorschläge für Prompts bereitstellen und so komplexere Workflows ermöglichen.

### Vorteile von MCP

MCP bietet KI-Agenten erhebliche Vorteile:

• **Dynamische Tool-Erkennung**: Agenten können dynamisch eine Liste der verfügbaren Tools von einem Server abrufen, einschließlich Beschreibungen ihrer Funktionen. Im Gegensatz dazu erfordern herkömmliche APIs oft eine statische Programmierung für Integrationen. Das bedeutet, dass jede API-Änderung eine Aktualisierung des Codes notwendig macht. MCP bietet einen Ansatz nach dem Prinzip „einmal integrieren“ und damit mehr Anpassungsfähigkeit.

• **Interoperabilität zwischen LLMs**: MCP funktioniert mit verschiedenen LLMs und bietet die Flexibilität, Kernmodelle zu wechseln, um ihre Leistung zu bewerten.

• **Standardisierte Sicherheit**: MCP umfasst eine standardisierte Authentifizierungsmethode, die die Skalierbarkeit beim Hinzufügen des Zugriffs auf weitere MCP-Server verbessert. Das ist einfacher, als verschiedene Schlüssel und Authentifizierungsmethoden für unterschiedliche herkömmliche APIs zu verwalten.

### MCP-Beispiel

![MCP-Diagramm](../../../translated_images/de/mcp-diagram.e4ca1cbd551444a1.webp)

Stellen Sie sich vor, ein Benutzer möchte mit einem KI-Assistenten, der auf MCP basiert, einen Flug buchen.

1. **Verbindung**: Der KI-Assistent (der MCP-Client) verbindet sich mit einem von einer Fluggesellschaft bereitgestellten MCP-Server.

2. **Tool-Erkennung**: Der Client fragt den MCP-Server der Fluggesellschaft: „Welche Tools sind verfügbar?“ Der Server antwortet mit Tools wie „Flüge suchen“ und „Flüge buchen“.

3. **Tool-Aufruf**: Dann bitten Sie den KI-Assistenten: „Bitte suche einen Flug von Portland nach Honolulu.“ Der KI-Assistent erkennt mithilfe seines LLMs, dass er das Tool „Flüge suchen“ aufrufen muss, und übergibt die relevanten Parameter (Abflugort, Zielort) an den MCP-Server.

4. **Ausführung und Antwort**: Der MCP-Server fungiert als Wrapper und tätigt den eigentlichen Aufruf an die interne Buchungs-API der Fluggesellschaft. Anschließend empfängt er die Fluginformationen (z. B. JSON-Daten) und sendet sie an den KI-Assistenten zurück.

5. **Weitere Interaktion**: Der KI-Assistent präsentiert die Flugoptionen. Sobald Sie einen Flug auswählen, kann der Assistent das Tool „Flug buchen“ auf demselben MCP-Server aufrufen und so die Buchung abschließen.

## Agent-to-Agent Protocol (A2A)

Während MCP sich darauf konzentriert, LLMs mit Tools zu verbinden, geht das **Agent-to-Agent-Protokoll (A2A)** noch einen Schritt weiter und ermöglicht die Kommunikation und Zusammenarbeit zwischen verschiedenen KI-Agenten. A2A verbindet KI-Agenten über verschiedene Organisationen, Umgebungen und Technologie-Stacks hinweg, damit sie gemeinsam eine Aufgabe erledigen können.

Wir betrachten die Komponenten und Vorteile von A2A sowie ein Beispiel dafür, wie es in unserer Reiseanwendung eingesetzt werden könnte.

Das [Notebook zum Reise-Agenten](./code_samples/11-a2a-agent-framework.ipynb) leitet Nachrichten zwischen Agenten innerhalb eines Python-Prozesses weiter. Es verwendet das [standardmäßige Kurs-Setup](../00-course-setup/README.md), keinen A2A-Client und -Server.

Um stattdessen eine Verbindung zu einem Remote-A2A-Agenten herzustellen, installieren Sie die [optionalen A2A-Anforderungen](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) in derselben Umgebung. Führen Sie im Repository-Stammverzeichnis `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt` aus. Dadurch werden der Vorschauadapter von Microsoft `agent-framework-a2a` und die kompatible Protokollbibliothek `a2a-sdk` installiert. Unter [Mit einem A2A-Agenten verbinden](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) finden Sie ein Client-Beispiel.

### A2A-Kernkomponenten

A2A konzentriert sich darauf, die Kommunikation zwischen Agenten zu ermöglichen und sie zusammenarbeiten zu lassen, um eine Teilaufgabe des Benutzers zu erledigen. Jede Protokollkomponente trägt dazu bei:

#### Agentenkarte

Ähnlich wie ein MCP-Server eine Liste von Tools bereitstellt, enthält eine Agentenkarte:
- Den Namen des Agenten.
- Eine **Beschreibung der allgemeinen Aufgaben**, die er erledigt.
- Eine **Liste spezifischer Fähigkeiten** mit Beschreibungen, die anderen Agenten (oder auch menschlichen Benutzern) helfen zu verstehen, wann und warum sie diesen Agenten aufrufen sollten.
- Die **aktuelle Endpunkt-URL** des Agenten
- Die **Version** und die **Fähigkeiten** des Agenten, etwa Streaming-Antworten und Push-Benachrichtigungen.

#### Agentenausführer

Der Agentenausführer ist dafür verantwortlich, **den Kontext des Benutzerchats an den Remote-Agenten weiterzugeben**. Der Remote-Agent benötigt diesen, um die zu erledigende Aufgabe zu verstehen. Auf einem A2A-Server verwendet ein Agent sein eigenes Large Language Model (LLM), um eingehende Anfragen zu analysieren und Aufgaben mit seinen eigenen internen Tools auszuführen.

#### Artefakt

Sobald ein Remote-Agent die angeforderte Aufgabe erledigt hat, wird das Arbeitsergebnis als Artefakt erstellt. Ein Artefakt **enthält das Ergebnis der Arbeit des Agenten**, eine **Beschreibung der erledigten Aufgabe** und den **Textkontext**, der über das Protokoll übermittelt wird. Nachdem das Artefakt gesendet wurde, wird die Verbindung mit dem Remote-Agenten geschlossen, bis sie erneut benötigt wird.

#### Ereigniswarteschlange

Diese Komponente dient der **Verarbeitung von Aktualisierungen und der Weitergabe von Nachrichten**. Sie ist besonders wichtig in Produktionsumgebungen agentischer Systeme, damit die Verbindung zwischen Agenten nicht geschlossen wird, bevor eine Aufgabe erledigt ist – insbesondere, wenn die Erledigung längere Zeit dauern kann.

### Vorteile von A2A

• **Verbesserte Zusammenarbeit**: Agenten verschiedener Anbieter und Plattformen können miteinander interagieren, Kontext teilen und zusammenarbeiten. So wird eine nahtlose Automatisierung über Systeme hinweg ermöglicht, die traditionell nicht miteinander verbunden sind.

• **Flexibilität bei der Modellauswahl**: Jeder A2A-Agent kann selbst entscheiden, welches LLM er für die Bearbeitung seiner Anfragen verwendet. So lassen sich pro Agent optimierte oder feinabgestimmte Modelle einsetzen – anders als bei einer einzelnen LLM-Verbindung in manchen MCP-Szenarien.

• **Integrierte Authentifizierung**: Die Authentifizierung ist direkt in das A2A-Protokoll integriert und bietet einen robusten Sicherheitsrahmen für die Interaktion zwischen Agenten.

### A2A-Beispiel

![A2A-Diagramm](../../../translated_images/de/A2A-Diagram.8666928d648acc26.webp)

Sehen wir uns unser Beispiel einer Reisebuchung genauer an, diesmal mit A2A.

1. **Benutzeranfrage an ein Multi-Agent-System**: Ein Benutzer interagiert mit einem A2A-Client/-Agenten für Reisebuchungen und sagt zum Beispiel: „Bitte buche für nächste Woche eine ganze Reise nach Honolulu, einschließlich Flügen, Hotel und Mietwagen“.

2. **Orchestrierung durch den Reise-Agenten**: Der Reise-Agent erhält diese komplexe Anfrage. Mithilfe seines LLMs analysiert er die Aufgabe und stellt fest, dass er mit anderen spezialisierten Agenten interagieren muss.

3. **Kommunikation zwischen Agenten**: Der Reise-Agent verwendet dann das A2A-Protokoll, um eine Verbindung zu nachgelagerten Agenten herzustellen, etwa einem „Fluglinien-Agenten“, einem „Hotel-Agenten“ und einem „Mietwagen-Agenten“, die von verschiedenen Unternehmen erstellt wurden.

4. **Delegierte Aufgabenausführung**: Der Reise-Agent übermittelt diesen spezialisierten Agenten konkrete Aufgaben (z. B. „Flüge nach Honolulu finden“, „Ein Hotel buchen“, „Ein Auto mieten“). Jeder dieser spezialisierten Agenten verwendet sein eigenes LLM und seine eigenen Tools (bei denen es sich auch um MCP-Server handeln kann), um seinen jeweiligen Teil der Buchung auszuführen.

5. **Zusammengefasste Antwort**: Sobald alle nachgelagerten Agenten ihre Aufgaben erledigt haben, fasst der Reise-Agent die Ergebnisse (Flugdaten, Hotelbestätigung, Mietwagenbuchung) zusammen und sendet dem Benutzer eine umfassende Antwort im Chat-Stil.

## Natural Language Web (NLWeb)

Websites sind seit Langem die wichtigste Möglichkeit für Benutzer, auf Informationen und Daten im Internet zuzugreifen.

Sehen wir uns die verschiedenen Komponenten und Vorteile von NLWeb sowie ein Beispiel dafür an, wie NLWeb funktioniert, indem wir unsere Reiseanwendung betrachten.

### NLWeb-Komponenten

- **NLWeb-Anwendung (Kerncode des Dienstes)**: Das System, das Fragen in natürlicher Sprache verarbeitet. Es verbindet die verschiedenen Teile der Plattform, um Antworten zu erstellen. Man kann es sich als den **Motor vorstellen, der die Funktionen einer Website für natürliche Sprache antreibt**.

- **NLWeb-Protokoll**: Dies ist ein **einfacher Regelsatz für die Interaktion mit einer Website in natürlicher Sprache**. Es sendet Antworten im JSON-Format zurück (häufig unter Verwendung von Schema.org). Damit soll eine einfache Grundlage für das „KI-Web“ geschaffen werden – so wie HTML das Teilen von Dokumenten im Internet ermöglicht hat.

- **MCP-Server (Model Context Protocol-Endpunkt)**: Jede NLWeb-Installation funktioniert auch als **MCP-Server**. Das bedeutet, sie kann anderen KI-Systemen **Tools (wie eine „ask“-Methode) und Daten bereitstellen**. In der Praxis werden dadurch die Inhalte und Funktionen der Website für KI-Agenten nutzbar, sodass die Website Teil des umfassenderen „Agenten-Ökosystems“ werden kann.

- **Embedding-Modelle**: Diese Modelle werden verwendet, um **Website-Inhalte in numerische Darstellungen, sogenannte Vektoren** (Embeddings), umzuwandeln. Diese Vektoren erfassen die Bedeutung so, dass Computer sie vergleichen und durchsuchen können. Sie werden in einer speziellen Datenbank gespeichert, und Benutzer können auswählen, welches Embedding-Modell sie verwenden möchten.

- **Vektordatenbank (Abrufmechanismus)**: Diese Datenbank **speichert die Embeddings der Website-Inhalte**. Wenn jemand eine Frage stellt, durchsucht NLWeb die Vektordatenbank, um schnell die relevantesten Informationen zu finden. Die Datenbank liefert eine schnelle Liste möglicher Antworten, nach Ähnlichkeit sortiert. NLWeb funktioniert mit verschiedenen Vektorspeichersystemen wie Qdrant, Snowflake, Milvus, Azure AI Search und Elasticsearch.

### NLWeb anhand eines Beispiels

![NLWeb](../../../translated_images/de/nlweb-diagram.c1e2390b310e5fe4.webp)

Betrachten wir erneut unsere Website zur Reisebuchung, diesmal mit NLWeb.

1. **Datenaufnahme**: Die vorhandenen Produktkataloge der Reise-Website (z. B. Flugangebote, Hotelbeschreibungen, Reisepakete) werden mit Schema.org formatiert oder über RSS-Feeds geladen. Die Tools von NLWeb nehmen diese strukturierten Daten auf, erstellen Embeddings und speichern sie in einer lokalen oder entfernten Vektordatenbank.

2. **Abfrage in natürlicher Sprache (Mensch)**: Ein Benutzer besucht die Website und gibt statt durch Menüs zu navigieren in einer Chatoberfläche Folgendes ein: „Finde für nächste Woche ein familienfreundliches Hotel in Honolulu mit Pool“.

3. **NLWeb-Verarbeitung**: Die NLWeb-Anwendung empfängt diese Abfrage. Sie sendet sie zur Interpretation an ein LLM und durchsucht gleichzeitig ihre Vektordatenbank nach relevanten Hoteleinträgen.

4. **Genaue Ergebnisse**: Das LLM hilft dabei, die Suchergebnisse aus der Datenbank zu interpretieren, anhand der Kriterien „familienfreundlich“, „Pool“ und „Honolulu“ die besten Treffer zu ermitteln und anschließend eine Antwort in natürlicher Sprache zu formulieren. Wichtig ist, dass die Antwort auf tatsächliche Hotels aus dem Katalog der Website verweist und keine erfundenen Informationen enthält.

5. **Interaktion mit einem KI-Agenten**: Da NLWeb als MCP-Server dient, könnte sich auch ein externer KI-Reiseagent mit der NLWeb-Instanz dieser Website verbinden. Der KI-Agent könnte dann die MCP-Methode `ask` verwenden, um die Website direkt abzufragen: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. Die NLWeb-Instanz würde die Anfrage verarbeiten, dabei ihre Datenbank mit Restaurantinformationen nutzen (falls sie geladen wurde) und eine strukturierte JSON-Antwort zurückgeben.

### Noch Fragen zu MCP/A2A/NLWeb?

Treten Sie dem [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) bei, um andere Lernende kennenzulernen, an Sprechstunden teilzunehmen und Antworten auf Ihre Fragen zu KI-Agenten zu erhalten.

## Ressourcen

- [MCP für Anfänger](https://aka.ms/mcp-for-beginners)  
- [MCP-Tools des Agent Frameworks](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Zu MCP SDK 2.x migrieren](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [NLWeb-Repository](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## Vorherige Lektion

[KI-Agenten in der Produktion](../10-ai-agents-production/README.md)

## Nächste Lektion

[Kontext-Engineering für KI-Agenten](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->