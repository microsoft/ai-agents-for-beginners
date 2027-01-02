# Gedächtnis für KI-Agenten 
[![Agentengedächtnis](../../../translated_images/de/lesson-13-thumbnail.959e3bc52d210c64.webp)](https://youtu.be/QrYbHesIxpw?si=qNYW6PL3fb3lTPMk)

Wenn es um die besonderen Vorteile der Entwicklung von KI-Agenten geht, werden vor allem zwei Dinge genannt: die Fähigkeit, Tools zur Erledigung von Aufgaben aufzurufen, und die Fähigkeit, sich im Laufe der Zeit zu verbessern. Das Gedächtnis bildet die Grundlage für die Entwicklung selbstverbessernder Agenten, die unseren Nutzern bessere Erlebnisse bieten können.

In dieser Lektion sehen wir uns an, was Gedächtnis für KI-Agenten bedeutet und wie wir es verwalten und zum Nutzen unserer Anwendungen einsetzen können.

## Einführung

In dieser Lektion geht es um:

• **Das Gedächtnis von KI-Agenten verstehen**: Was Gedächtnis ist und warum es für Agenten unverzichtbar ist.

• **Gedächtnis implementieren und speichern**: Praktische Methoden, um Ihren KI-Agenten Gedächtnisfunktionen hinzuzufügen, mit Schwerpunkt auf Kurzzeit- und Langzeitgedächtnis.

• **KI-Agenten selbstverbessernd machen**: Wie Gedächtnis es Agenten ermöglicht, aus vergangenen Interaktionen zu lernen und sich im Laufe der Zeit zu verbessern.

## Verfügbare Implementierungen

Diese Lektion umfasst zwei ausführliche Notebook-Tutorials:

• **[13-agent-memory.ipynb](./13-agent-memory.ipynb)**: Implementiert Gedächtnis mithilfe von Mem0 und Azure AI Search mit dem Microsoft Agent Framework

• **[13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)**: Implementiert strukturiertes Gedächtnis mithilfe von Cognee, erstellt automatisch einen durch Embeddings gestützten Wissensgraphen, visualisiert ihn und ermöglicht intelligente Abfragen

## Lernziele

Nach Abschluss dieser Lektion wissen Sie, wie Sie:

• **verschiedene Arten von KI-Agentengedächtnis unterscheiden**, darunter Arbeits-, Kurzzeit- und Langzeitgedächtnis sowie spezielle Formen wie Persona- und episodisches Gedächtnis.

• **Kurzzeit- und Langzeitgedächtnis für KI-Agenten implementieren und verwalten** mit dem Microsoft Agent Framework und Tools wie Mem0, Cognee und Whiteboard Memory sowie durch die Integration mit Azure AI Search.

• **die Prinzipien selbstverbessernder KI-Agenten verstehen** und wissen, wie robuste Gedächtnisverwaltungssysteme zu kontinuierlichem Lernen und zur Anpassung beitragen.

## Das Gedächtnis von KI-Agenten verstehen

Im Kern **bezeichnet das Gedächtnis für KI-Agenten die Mechanismen, mit denen sie Informationen behalten und abrufen können**. Diese Informationen können konkrete Gesprächsdetails, Benutzerpräferenzen, frühere Aktionen oder sogar erlernte Muster umfassen.

Ohne Gedächtnis sind KI-Anwendungen oft zustandslos, das heißt, jede Interaktion beginnt von vorn. Das führt zu einer sich wiederholenden und frustrierenden Benutzererfahrung, bei der der Agent den vorherigen Kontext oder frühere Präferenzen „vergisst“.

### Warum ist Gedächtnis wichtig?

Die Intelligenz eines Agenten hängt maßgeblich davon ab, ob er sich an vergangene Informationen erinnern und sie nutzen kann. Gedächtnis ermöglicht es Agenten,

• **reflektierend**: aus vergangenen Aktionen und deren Ergebnissen zu lernen.

• **interaktiv**: den Kontext eines fortlaufenden Gesprächs aufrechtzuerhalten.

• **proaktiv und reaktiv**: Bedürfnisse vorherzusehen oder anhand historischer Daten angemessen zu reagieren.

• **autonom**: durch Rückgriff auf gespeichertes Wissen unabhängiger zu arbeiten.

Das Ziel der Implementierung eines Gedächtnisses ist es, Agenten **zuverlässiger und leistungsfähiger zu machen**.

### Arten von Gedächtnis

#### Arbeitsgedächtnis

Stellen Sie sich darunter ein Notizblatt vor, das ein Agent während einer einzelnen, laufenden Aufgabe oder eines Denkprozesses verwendet. Es enthält die unmittelbar benötigten Informationen, um den nächsten Schritt zu berechnen.

Bei KI-Agenten erfasst das Arbeitsgedächtnis häufig die wichtigsten Informationen aus einem Gespräch, selbst wenn der vollständige Chatverlauf lang oder abgeschnitten ist. Es konzentriert sich darauf, zentrale Elemente wie Anforderungen, Vorschläge, Entscheidungen und Aktionen herauszufiltern.

**Beispiel für das Arbeitsgedächtnis**

Bei einem Reisebuchungsagenten könnte das Arbeitsgedächtnis die aktuelle Anfrage des Benutzers erfassen, etwa: „Ich möchte eine Reise nach Paris buchen.“ Diese konkrete Anforderung bleibt im unmittelbaren Kontext des Agenten, um die aktuelle Interaktion zu steuern.

#### Kurzzeitgedächtnis

Diese Art von Gedächtnis speichert Informationen für die Dauer eines einzelnen Gesprächs oder einer Sitzung. Es bildet den Kontext des aktuellen Chats und ermöglicht es dem Agenten, auf vorherige Gesprächsbeiträge zurückzugreifen.

In den [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) Python-SDK-Beispielen entspricht dies `AgentSession`, erstellt mit `agent.create_session()`. Die Sitzung ist das integrierte Kurzzeitgedächtnis des Frameworks: Sie hält den Gesprächskontext verfügbar, solange dieselbe Sitzung wiederverwendet wird. Dieser Kontext bleibt jedoch nicht erhalten, wenn die Sitzung endet oder die Anwendung neu gestartet wird. Verwenden Sie Langzeitgedächtnis für Fakten und Präferenzen, die sitzungsübergreifend erhalten bleiben sollen, in der Regel über eine Datenbank, einen Vektorindex oder einen anderen persistenten Speicher.

**Beispiel für das Kurzzeitgedächtnis**

Wenn ein Benutzer fragt: „Wie viel würde ein Flug nach Paris kosten?“ und anschließend nachfragt: „Wie sieht es mit einer Unterkunft dort aus?“, sorgt das Kurzzeitgedächtnis dafür, dass der Agent weiß, dass sich „dort“ innerhalb desselben Gesprächs auf „Paris“ bezieht.

#### Langzeitgedächtnis

Dabei handelt es sich um Informationen, die über mehrere Gespräche oder Sitzungen hinweg erhalten bleiben. So können sich Agenten über längere Zeiträume hinweg an Benutzerpräferenzen, frühere Interaktionen oder allgemeines Wissen erinnern. Das ist wichtig für die Personalisierung.

**Beispiel für das Langzeitgedächtnis**

Ein Langzeitgedächtnis könnte speichern, dass „Ben gerne Ski fährt und Outdoor-Aktivitäten mag, Kaffee mit Bergblick bevorzugt und wegen einer früheren Verletzung anspruchsvolle Skipisten meiden möchte“. Diese aus früheren Interaktionen gewonnenen Informationen beeinflussen Empfehlungen bei künftigen Reiseplanungen und machen sie dadurch sehr persönlich.

#### Persona-Gedächtnis

Diese spezielle Gedächtnisform hilft einem Agenten, eine konsistente „Persönlichkeit“ oder „Persona“ zu entwickeln. Sie ermöglicht es dem Agenten, sich Details über sich selbst oder seine vorgesehene Rolle zu merken, wodurch Interaktionen flüssiger und zielgerichteter werden.

**Beispiel für das Persona-Gedächtnis**
Wenn der Reiseagent als „Experte für Skiurlaubsplanung“ konzipiert ist, könnte das Persona-Gedächtnis diese Rolle verstärken und seine Antworten so beeinflussen, dass sie dem Ton und Wissen eines Experten entsprechen.

#### Arbeitsablauf// episodisches Gedächtnis

Dieses Gedächtnis speichert die Abfolge der Schritte, die ein Agent bei einer komplexen Aufgabe ausführt, einschließlich Erfolgen und Misserfolgen. Es ist, als würde man sich bestimmte „Episoden“ oder vergangene Erfahrungen merken, um daraus zu lernen.

**Beispiel für das episodische Gedächtnis**

Wenn der Agent versucht hat, einen bestimmten Flug zu buchen, dies aber wegen fehlender Verfügbarkeit misslang, könnte das episodische Gedächtnis diesen Fehlschlag festhalten. Bei einem späteren Versuch kann der Agent dann alternative Flüge ausprobieren oder den Benutzer fundierter über das Problem informieren.

#### Entitätsgedächtnis

Dabei werden bestimmte Entitäten extrahiert und gespeichert, (zum Beispiel Personen, Orte oder Dinge,) sowie Ereignisse aus Gesprächen. Dadurch kann der Agent ein strukturiertes Verständnis der besprochenen Schlüsselelemente aufbauen.

**Beispiel für das Entitätsgedächtnis**

Aus einem Gespräch über eine vergangene Reise könnte der Agent „Paris“, „Eiffelturm“ und „Abendessen im Restaurant Le Chat Noir“ als Entitäten extrahieren. Bei einer zukünftigen Interaktion könnte sich der Agent an „Le Chat Noir“ erinnern und anbieten, dort erneut einen Tisch zu reservieren.

#### Strukturierte RAG (Retrieval-Augmented Generation)

RAG ist zwar eine umfassendere Technik, doch „Strukturierte RAG“ gilt als leistungsfähige Gedächtnistechnologie. Dabei werden dichte, strukturierte Informationen aus verschiedenen Quellen extrahiert, (etwa Gesprächen, E-Mails und Bildern,) und genutzt, um Präzision, Trefferquote und Geschwindigkeit von Antworten zu verbessern. Anders als klassisches RAG, das sich ausschließlich auf semantische Ähnlichkeit stützt, arbeitet strukturierte RAG mit der inhärenten Struktur der Informationen.

**Beispiel für strukturierte RAG**

Anstatt lediglich Schlüsselwörter abzugleichen, könnte strukturierte RAG Flugdaten – (Ziel, Datum, Uhrzeit und Fluggesellschaft –) aus einer E-Mail auslesen und strukturiert speichern. So sind präzise Fragen möglich, etwa: „Welchen Flug nach Paris habe ich für Dienstag gebucht?“

## Gedächtnis implementieren und speichern

Die Implementierung eines Gedächtnisses für KI-Agenten umfasst einen systematischen Prozess der **Gedächtnisverwaltung**, der das Erzeugen, Speichern, Abrufen, Integrieren und Aktualisieren von Informationen sowie sogar das „Vergessen“ umfasst, (also das Löschen) von Informationen. Der Abruf ist dabei besonders wichtig.

### Spezialisierte Gedächtnistools

#### Mem0

Eine Möglichkeit, das Gedächtnis eines Agenten zu speichern und zu verwalten, ist der Einsatz spezialisierter Tools wie Mem0. Mem0 fungiert als persistente Gedächtnisebene, über die Agenten relevante Interaktionen abrufen, Benutzerpräferenzen und Faktenkontext speichern und im Laufe der Zeit aus Erfolgen und Misserfolgen lernen können. So werden zustandslose Agenten zu zustandsbehafteten Agenten.

Es funktioniert über eine **zweiphasige Gedächtnispipeline: Extraktion und Aktualisierung**. Zunächst werden Nachrichten, die dem Thread eines Agenten hinzugefügt wurden, an den Mem0-Dienst gesendet. Dieser verwendet ein Large Language Model ((LLM),) um den Gesprächsverlauf zusammenzufassen und neue Erinnerungen zu extrahieren. Anschließend entscheidet eine LLM-gesteuerte Aktualisierungsphase, ob diese Erinnerungen hinzugefügt, geändert oder gelöscht werden sollen. Sie werden in einem hybriden Datenspeicher abgelegt, der Vektor-, Graph- und Schlüssel-Wert-Datenbanken umfassen kann. Das System unterstützt außerdem verschiedene Gedächtnisarten und kann Graphgedächtnis zur Verwaltung von Beziehungen zwischen Entitäten integrieren.

#### Cognee

Ein weiterer leistungsfähiger Ansatz ist der Einsatz von **Cognee,**, einem Open-Source-Semantikgedächtnis für KI-Agenten, das strukturierte und unstrukturierte Daten in abfragbare, durch Embeddings gestützte Wissensgraphen umwandelt. Cognee bietet eine **Dual-Store-Architektur,** die Vektorähnlichkeitssuche mit Graphbeziehungen kombiniert und es Agenten ermöglicht, nicht nur zu verstehen, welche Informationen ähnlich sind, sondern auch, wie Konzepte miteinander zusammenhängen.

Besonders leistungsfähig ist **der hybride Abruf,** der Vektorähnlichkeit, Graphstruktur und LLM-Schlussfolgerungen kombiniert – von der Suche in rohen Textsegmenten bis hin zur graphgestützten Beantwortung von Fragen. Das System verwaltet ein **lebendiges Gedächtnis,** das sich weiterentwickelt und wächst und dabei als zusammenhängender Graph abfragbar bleibt. Es unterstützt sowohl den kurzfristigen Sitzungskontext als auch ein persistentes Langzeitgedächtnis.

Das Cognee-Notebook-Tutorial ([13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)) zeigt den Aufbau dieser einheitlichen Gedächtnisebene anhand praktischer Beispiele: verschiedene Datenquellen werden aufgenommen, der Wissensgraph wird visualisiert und mit unterschiedlichen, auf bestimmte Agentenanforderungen zugeschnittenen Suchstrategien abgefragt.

### Gedächtnis mit RAG speichern

Neben spezialisierten Gedächtnistools wie Mem0 können Sie robuste Suchdienste wie **Azure AI Search als Backend zum Speichern und Abrufen von Erinnerungen nutzen,**, insbesondere für strukturierte RAG.

So können Sie die Antworten Ihres Agenten auf Ihre eigenen Daten stützen und dadurch relevantere und genauere Antworten sicherstellen. Azure AI Search kann zum Speichern benutzerspezifischer Reiseerinnerungen, Produktkataloge oder anderer domänenspezifischer Informationen verwendet werden.

Azure AI Search unterstützt Funktionen wie **strukturierte RAG,**, die sich besonders für das Extrahieren und Abrufen dichter, strukturierter Informationen aus großen Datensätzen wie Gesprächsverläufen, E-Mails oder sogar Bildern eignet. Im Vergleich zu herkömmlichen Verfahren, bei denen Text in Segmente aufgeteilt und eingebettet wird, ermöglicht dies eine „übermenschliche Präzision und Trefferquote“.

## KI-Agenten selbstverbessernd machen

Ein gängiges Muster für selbstverbessernde Agenten besteht darin, einen **"Wissensagenten"**. einzuführen. Dieser separate Agent beobachtet das Hauptgespräch zwischen dem Benutzer und dem primären Agenten. Seine Aufgabe ist es:

1. **wertvolle Informationen zu identifizieren**: festzustellen, ob ein Teil des Gesprächs als allgemeines Wissen oder als spezifische Benutzerpräferenz gespeichert werden sollte.

2. **Informationen zu extrahieren und zusammenzufassen**: die wesentliche Erkenntnis oder Präferenz aus dem Gespräch herauszuarbeiten.

3. **Informationen in einer Wissensdatenbank zu speichern**: die extrahierten Informationen dauerhaft zu speichern, häufig in einer Vektordatenbank, damit sie später abgerufen werden können.

4. **künftige Abfragen zu ergänzen**: Wenn der Benutzer eine neue Abfrage stellt, ruft der Wissensagent relevante gespeicherte Informationen ab und fügt sie dem Prompt des Benutzers hinzu. So erhält der primäre Agent wichtigen Kontext, (ähnlich wie bei RAG.).

### Optimierungen für das Gedächtnis

• **Latenzverwaltung**: Um Benutzerinteraktionen nicht zu verlangsamen, kann zunächst ein günstigeres und schnelleres Modell eingesetzt werden, um rasch zu prüfen, ob Informationen gespeichert oder abgerufen werden sollten. Nur bei Bedarf wird dann der komplexere Extraktions-/oder Abrufprozess aufgerufen.

• **Wissensdatenbank pflegen**: Bei einer wachsenden Wissensdatenbank können seltener verwendete Informationen in einen „Cold Storage“ verschoben werden, um die Kosten zu kontrollieren.

## Noch Fragen zum Agentengedächtnis?

Treten Sie dem [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) bei, um andere Lernende kennenzulernen, an Sprechstunden teilzunehmen und Antworten auf Ihre Fragen zu KI-Agenten zu erhalten.
## Vorherige Lektion

[Kontextentwicklung für KI-Agenten](../12-context-engineering/README.md)

## Nächste Lektion

[Microsoft Agent Framework erkunden](../14-microsoft-agent-framework/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->