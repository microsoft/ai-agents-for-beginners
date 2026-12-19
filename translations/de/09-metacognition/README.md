[![Multi-Agenten-Design](../../../translated_images/de/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(Klicke auf das Bild oben, um das Video zu dieser Lektion anzusehen)_
# Metakognition in KI-Agenten

## Einführung

Das [Python-Notebook](./code_samples/09-python-agent-framework.ipynb) wird in einem Foundry-Projekt mit deiner CLI-Anmeldung ausgeführt. Folge der [Kurseinrichtung](../00-course-setup/README.md#verify-your-setup); der API-Schlüssel, der weiter unten in einem separaten Beispiel gezeigt wird, ist für das Notebook nicht erforderlich.

Willkommen bei der Lektion über Metakognition in KI-Agenten! Dieses Kapitel richtet sich an Einsteiger, die neugierig darauf sind, wie KI-Agenten über ihre eigenen Denkprozesse nachdenken können. Am Ende dieser Lektion wirst du die wichtigsten Konzepte verstehen und mit praktischen Beispielen vertraut sein, die du beim Entwurf von KI-Agenten mit Metakognition anwenden kannst.

## Lernziele

Nach Abschluss dieser Lektion wirst du Folgendes können:

1. Die Auswirkungen von Denkschleifen in Agentendefinitionen verstehen.
2. Planungs- und Bewertungstechniken einsetzen, um Agenten bei der Selbstkorrektur zu unterstützen.
3. Eigene Agenten erstellen, die Code bearbeiten können, um Aufgaben zu erledigen.

## Einführung in die Metakognition

Metakognition bezeichnet übergeordnete kognitive Prozesse, bei denen man über das eigene Denken nachdenkt. Bei KI-Agenten bedeutet dies, dass sie ihre Handlungen anhand von Selbstwahrnehmung und früheren Erfahrungen bewerten und anpassen können. Metakognition, also „das Denken über das Denken“, ist ein wichtiges Konzept bei der Entwicklung agentischer KI-Systeme. Dazu gehört, dass KI-Systeme sich ihrer eigenen internen Prozesse bewusst sind und ihr Verhalten entsprechend überwachen, steuern und anpassen können. Ähnlich wie wir es tun, wenn wir die Stimmung im Raum erfassen oder ein Problem betrachten. Diese Selbstwahrnehmung kann KI-Systemen helfen, bessere Entscheidungen zu treffen, Fehler zu erkennen und ihre Leistung mit der Zeit zu verbessern – und stellt erneut eine Verbindung zum Turing-Test und zur Debatte darüber her, ob KI die Macht übernehmen wird.

Im Kontext agentischer KI-Systeme kann Metakognition dabei helfen, verschiedene Herausforderungen zu bewältigen, zum Beispiel:
- Transparenz: Sicherstellen, dass KI-Systeme ihre Überlegungen und Entscheidungen erklären können.
- Schlussfolgerungen: Die Fähigkeit von KI-Systemen verbessern, Informationen zusammenzuführen und fundierte Entscheidungen zu treffen.
- Anpassung: KI-Systemen ermöglichen, sich auf neue Umgebungen und veränderte Bedingungen einzustellen.
- Wahrnehmung: Die Genauigkeit verbessern, mit der KI-Systeme Daten aus ihrer Umgebung erkennen und interpretieren.

### Was ist Metakognition?

Metakognition, also „das Denken über das Denken“, ist ein übergeordneter kognitiver Prozess, der Selbstwahrnehmung und Selbstregulierung der eigenen kognitiven Prozesse umfasst. Im Bereich der KI ermöglicht Metakognition Agenten, ihre Strategien und Handlungen zu bewerten und anzupassen, wodurch sich ihre Fähigkeiten zur Problemlösung und Entscheidungsfindung verbessern. Wenn du Metakognition verstehst, kannst du KI-Agenten entwickeln, die nicht nur intelligenter, sondern auch anpassungsfähiger und effizienter sind. Echte Metakognition läge vor, wenn die KI ausdrücklich über ihre eigenen Schlussfolgerungen nachdenkt.

Beispiel: „Ich habe günstigere Flüge bevorzugt, weil … Vielleicht entgehen mir Direktflüge, also überprüfe ich das noch einmal.“
Nachverfolgen, wie oder warum eine bestimmte Route gewählt wurde.
- Feststellen, dass Fehler entstanden sind, weil man sich zu sehr auf die Vorlieben des Nutzers vom letzten Mal verlassen hat, und deshalb die Entscheidungsstrategie ändern – nicht nur die abschließende Empfehlung.
- Muster erkennen, etwa: „Wenn der Nutzer sagt, dass es ‚zu voll‘ ist, sollte ich nicht nur bestimmte Sehenswürdigkeiten ausschließen, sondern auch überlegen, ob meine Methode zur Auswahl der ‚Top-Sehenswürdigkeiten‘ fehlerhaft ist, wenn ich sie immer nach Beliebtheit sortiere.“

### Bedeutung der Metakognition für KI-Agenten

Metakognition spielt beim Entwurf von KI-Agenten aus mehreren Gründen eine entscheidende Rolle:

![Bedeutung der Metakognition](../../../translated_images/de/importance-of-metacognition.b381afe9aae352f7.webp)

- Selbstreflexion: Agenten können ihre eigene Leistung bewerten und Verbesserungsmöglichkeiten erkennen.
- Anpassungsfähigkeit: Agenten können ihre Strategien anhand früherer Erfahrungen und veränderter Umgebungen anpassen.
- Fehlerkorrektur: Agenten können Fehler selbstständig erkennen und korrigieren, was zu genaueren Ergebnissen führt.
- Ressourcenverwaltung: Agenten können den Einsatz von Ressourcen wie Zeit und Rechenleistung optimieren, indem sie ihre Handlungen planen und bewerten.

## Bestandteile eines KI-Agenten

Bevor wir uns mit metakognitiven Prozessen befassen, ist es wichtig, die grundlegenden Bestandteile eines KI-Agenten zu verstehen. Ein KI-Agent besteht typischerweise aus:

- Persona: Die Persönlichkeit und Eigenschaften des Agenten, die bestimmen, wie er mit Nutzern interagiert.
- Werkzeuge: Die Fähigkeiten und Funktionen, die der Agent ausführen kann.
- Kompetenzen: Das Wissen und die Fachkenntnisse des Agenten.

Diese Bestandteile arbeiten zusammen und bilden eine „Kompetenzeinheit“, die bestimmte Aufgaben erledigen kann.

**Beispiel**:
Stell dir einen Reiseagenten vor, einen Agentendienst, der nicht nur deinen Urlaub plant, sondern seine Route auch anhand von Echtzeitdaten und früheren Erfahrungen mit Kundenreisen anpasst.

### Beispiel: Metakognition in einem Reiseagentendienst

Stell dir vor, du entwickelst einen KI-gestützten Reiseagentendienst. Dieser Agent, „Travel Agent“, unterstützt Nutzer bei der Urlaubsplanung. Um Metakognition einzubeziehen, muss Travel Agent seine Handlungen anhand von Selbstwahrnehmung und früheren Erfahrungen bewerten und anpassen. So könnte Metakognition zum Einsatz kommen:

#### Aktuelle Aufgabe

Die aktuelle Aufgabe besteht darin, einem Nutzer bei der Planung einer Reise nach Paris zu helfen.

#### Schritte zur Erledigung der Aufgabe

1. **Nutzerpräferenzen erfassen**: Den Nutzer nach Reisedaten, Budget und Interessen fragen (z. B. Museen, Küche, Einkaufen)sowie nach besonderen Anforderungen.
2. **Informationen abrufen**: Nach Flugoptionen, Unterkünften, Sehenswürdigkeiten und Restaurants suchen, die den Vorlieben des Nutzers entsprechen.
3. **Empfehlungen erstellen**: Einen personalisierten Reiseplan mit Flugdaten, Hotelreservierungen und vorgeschlagenen Aktivitäten bereitstellen.
4. **Anhand von Feedback anpassen**: Den Nutzer um Feedback zu den Empfehlungen bitten und erforderliche Anpassungen vornehmen.

#### Erforderliche Ressourcen

- Zugriff auf Datenbanken für Flug- und Hotelbuchungen.
- Informationen zu Sehenswürdigkeiten und Restaurants in Paris.
- Feedbackdaten aus früheren Interaktionen mit Nutzern.

#### Erfahrung und Selbstreflexion

Travel Agent nutzt Metakognition, um seine Leistung zu bewerten und aus früheren Erfahrungen zu lernen. Zum Beispiel:

1. **Nutzerfeedback analysieren**: Travel Agent wertet das Nutzerfeedback aus, um festzustellen, welche Empfehlungen gut ankamen und welche nicht. Künftige Vorschläge passt er entsprechend an.
2. **Anpassungsfähigkeit**: Wenn ein Nutzer zuvor erwähnt hat, dass er überfüllte Orte nicht mag, vermeidet Travel Agent künftig, während der Stoßzeiten beliebte Touristenattraktionen zu empfehlen.
3. **Fehlerkorrektur**: Wenn Travel Agent bei einer früheren Buchung einen Fehler gemacht hat, etwa ein ausgebuchtes Hotel vorgeschlagen hat, lernt er daraus und prüft die Verfügbarkeit vor künftigen Empfehlungen gründlicher.

#### Praktisches Entwicklerbeispiel

Hier ist ein vereinfachtes Beispiel dafür, wie der Code für Travel Agent aussehen könnte, wenn Metakognition eingebunden wird:

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        # Search for flights, hotels, and attractions based on preferences
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        itinerary = create_itinerary(flights, hotels, attractions)
        return itinerary

    def adjust_based_on_feedback(self, feedback):
        self.experience_data.append(feedback)
        # Analyze feedback and adjust future recommendations
        self.user_preferences = adjust_preferences(self.user_preferences, feedback)

# Example usage
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
travel_agent.adjust_based_on_feedback(feedback)
```

#### Warum Metakognition wichtig ist

- **Selbstreflexion**: Agenten können ihre Leistung analysieren und Verbesserungsmöglichkeiten erkennen.
- **Anpassungsfähigkeit**: Agenten können ihre Strategien anhand von Feedback und veränderten Bedingungen anpassen.
- **Fehlerkorrektur**: Agenten können Fehler selbstständig erkennen und korrigieren.
- **Ressourcenverwaltung**: Agenten können die Nutzung von Ressourcen wie Zeit und Rechenleistung optimieren.

Durch die Einbindung von Metakognition kann Travel Agent personalisierte und genauere Reiseempfehlungen geben und so das Nutzererlebnis insgesamt verbessern.

---

## 2. Planung in Agenten

Planung ist ein zentraler Bestandteil des Verhaltens von KI-Agenten. Dabei werden die erforderlichen Schritte zum Erreichen eines Ziels festgelegt, wobei der aktuelle Zustand, die Ressourcen und mögliche Hindernisse berücksichtigt werden.

### Elemente der Planung

- **Aktuelle Aufgabe**: Die Aufgabe klar definieren.
- **Schritte zur Erledigung der Aufgabe**: Die Aufgabe in überschaubare Schritte unterteilen.
- **Erforderliche Ressourcen**: Benötigte Ressourcen ermitteln.
- **Erfahrung**: Frühere Erfahrungen zur Planung nutzen.

**Beispiel**:
Im Folgenden sind die Schritte aufgeführt, die Travel Agent unternehmen muss, um einem Nutzer bei der effektiven Planung seiner Reise zu helfen:

### Schritte für Travel Agent

1. **Nutzerpräferenzen erfassen**
   - Den Nutzer nach Reisedaten, Budget, Interessen und besonderen Anforderungen fragen.
   - Beispiele: „Wann planen Sie zu reisen?“ „Wie hoch ist Ihr Budget?“ „Welche Aktivitäten machen Sie im Urlaub gern?“

2. **Informationen abrufen**
   - Auf Grundlage der Nutzerpräferenzen nach passenden Reiseoptionen suchen.
   - **Flüge**: Verfügbare Flüge suchen, die ins Budget des Nutzers passen und an den bevorzugten Reisedaten stattfinden.
   - **Unterkünfte**: Hotels oder Mietunterkünfte finden, die den Vorlieben des Nutzers hinsichtlich Lage, Preis und Ausstattung entsprechen.
   - **Sehenswürdigkeiten und Restaurants**: Beliebte Sehenswürdigkeiten, Aktivitäten und Restaurants ermitteln, die den Interessen des Nutzers entsprechen.

3. **Empfehlungen erstellen**
   - Die abgerufenen Informationen zu einem personalisierten Reiseplan zusammenstellen.
   - Details wie Flugoptionen, Hotelreservierungen und vorgeschlagene Aktivitäten angeben und die Empfehlungen auf die Vorlieben des Nutzers abstimmen.

4. **Reiseplan dem Nutzer vorlegen**
   - Dem Nutzer den vorgeschlagenen Reiseplan zur Prüfung vorlegen.
   - Beispiel: „Hier ist ein Vorschlag für Ihre Reise nach Paris. Er enthält Flugdaten, Hotelbuchungen und eine Liste empfohlener Aktivitäten und Restaurants. Was halten Sie davon!"

5. **Feedback einholen**
   - Den Nutzer um Feedback zum vorgeschlagenen Reiseplan bitten.
   - Beispiele: „Gefallen Ihnen die Flugoptionen?“ „Entspricht das Hotel Ihren Anforderungen?“ „Gibt es Aktivitäten, die Sie hinzufügen oder entfernen möchten?“

6. **Anhand von Feedback anpassen**
   - Den Reiseplan anhand des Feedbacks des Nutzers ändern.
   - Flug-, Unterkunfts- und Aktivitätsempfehlungen entsprechend anpassen, damit sie den Vorlieben des Nutzers besser entsprechen.

7. **Abschließende Bestätigung**
   - Dem Nutzer den aktualisierten Reiseplan zur endgültigen Bestätigung vorlegen.
   - Beispiel: „Ich habe die Anpassungen anhand Ihres Feedbacks vorgenommen. Hier ist der aktualisierte Reiseplan. Sieht alles gut aus?“

8. **Reservierungen buchen und bestätigen**
   - Sobald der Nutzer den Reiseplan genehmigt hat, Flüge, Unterkünfte und gegebenenfalls im Voraus geplante Aktivitäten buchen.
   - Dem Nutzer die Buchungsbestätigungen senden.

9. **Fortlaufende Unterstützung bieten**
   - Dem Nutzer vor und während der Reise für Änderungen oder zusätzliche Anfragen zur Verfügung stehen.
   - Beispiel: „Wenn Sie während Ihrer Reise weitere Unterstützung benötigen, können Sie sich jederzeit gern an mich wenden!"

### Beispielinteraktion

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        itinerary = create_itinerary(flights, hotels, attractions)
        return itinerary

    def adjust_based_on_feedback(self, feedback):
        self.experience_data.append(feedback)
        self.user_preferences = adjust_preferences(self.user_preferences, feedback)

# Example usage within a booing request
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
travel_agent.adjust_based_on_feedback(feedback)
```

## 3. Korrigierendes RAG-System

Beginnen wir zunächst damit, den Unterschied zwischen einem RAG-Tool und dem präventiven Laden von Kontext zu verstehen

![RAG im Vergleich zum Laden von Kontext](../../../translated_images/de/rag-vs-context.9eae588520c00921.webp)

### Retrieval-Augmented Generation (RAG)

RAG kombiniert ein Abrufsystem mit einem generativen Modell. Bei einer Anfrage ruft das Abrufsystem relevante Dokumente oder Daten aus einer externen Quelle ab. Diese abgerufenen Informationen ergänzen dann die Eingabe für das generative Modell. Dadurch kann das Modell genauere und kontextuell relevantere Antworten erzeugen.

In einem RAG-System ruft der Agent relevante Informationen aus einer Wissensdatenbank ab und nutzt sie, um passende Antworten oder Handlungen zu erzeugen.

### Korrigierender RAG-Ansatz

Der korrigierende RAG-Ansatz nutzt RAG-Techniken, um Fehler zu berichtigen und die Genauigkeit von KI-Agenten zu verbessern. Dazu gehören:

1. **Prompting-Technik**: Gezielte Prompts verwenden, um den Agenten beim Abrufen relevanter Informationen anzuleiten.
2. **Werkzeug**: Algorithmen und Mechanismen implementieren, mit denen der Agent die Relevanz abgerufener Informationen bewerten und genaue Antworten generieren kann.
3. **Bewertung**: Die Leistung des Agenten fortlaufend beurteilen und Anpassungen vornehmen, um Genauigkeit und Effizienz zu verbessern.

#### Beispiel: Korrigierendes RAG in einem Suchagenten

Betrachte einen Suchagenten, der Informationen aus dem Web abruft, um Nutzeranfragen zu beantworten. Der korrigierende RAG-Ansatz könnte Folgendes umfassen:

1. **Prompting-Technik**: Suchanfragen auf Grundlage der Nutzereingabe formulieren.
2. **Werkzeug**: Algorithmen zur Verarbeitung natürlicher Sprache und des maschinellen Lernens verwenden, um Suchergebnisse zu bewerten und zu filtern.
3. **Bewertung**: Nutzerfeedback analysieren, um Ungenauigkeiten in den abgerufenen Informationen zu erkennen und zu korrigieren.

### Korrigierendes RAG in Travel Agent

Korrigierendes RAG (Retrieval-Augmented Generation) verbessert die Fähigkeit einer KI, Informationen abzurufen und zu generieren und dabei Ungenauigkeiten zu korrigieren. Sehen wir uns an, wie Travel Agent den korrigierenden RAG-Ansatz nutzen kann, um genauere und relevantere Reiseempfehlungen zu geben.

Dazu gehören:

- **Prompting-Technik:** Gezielte Prompts verwenden, um den Agenten beim Abrufen relevanter Informationen anzuleiten.
- **Werkzeug:** Algorithmen und Mechanismen implementieren, mit denen der Agent die Relevanz abgerufener Informationen bewerten und genaue Antworten generieren kann.
- **Bewertung:** Die Leistung des Agenten fortlaufend beurteilen und Anpassungen vornehmen, um Genauigkeit und Effizienz zu verbessern.

#### Schritte zur Implementierung von korrigierendem RAG in Travel Agent

1. **Erste Interaktion mit dem Nutzer**
   - Travel Agent erfasst die anfänglichen Präferenzen des Nutzers, etwa Reiseziel, Reisedaten, Budget und Interessen.
   - Beispiel:

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. **Informationen abrufen**
   - Travel Agent ruft anhand der Nutzerpräferenzen Informationen zu Flügen, Unterkünften, Sehenswürdigkeiten und Restaurants ab.
   - Beispiel:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **Erste Empfehlungen erstellen**
   - Travel Agent nutzt die abgerufenen Informationen, um einen personalisierten Reiseplan zu erstellen.
   - Beispiel:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **Nutzerfeedback einholen**
   - Travel Agent bittet den Nutzer um Feedback zu den ersten Empfehlungen.
   - Beispiel:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **Korrigierender RAG-Prozess**
   - **Prompting-Technik**: Travel Agent formuliert anhand des Nutzerfeedbacks neue Suchanfragen.
     - Beispiel:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **Werkzeug**: Travel Agent nutzt Algorithmen, um neue Suchergebnisse zu bewerten und zu filtern, wobei die Relevanz anhand des Nutzerfeedbacks besonders berücksichtigt wird.
     - Beispiel:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **Bewertung**: Travel Agent beurteilt fortlaufend die Relevanz und Genauigkeit seiner Empfehlungen, indem er das Nutzerfeedback analysiert und erforderliche Anpassungen vornimmt.
     - Beispiel:

       ```python
       def adjust_preferences(preferences, feedback):
           if "liked" in feedback:
               preferences["favorites"] = feedback["liked"]
           if "disliked" in feedback:
               preferences["avoid"] = feedback["disliked"]
           return preferences

       preferences = adjust_preferences(preferences, feedback)
       ```

#### Praktisches Beispiel

Hier ist ein vereinfachtes Python-Codebeispiel, das den korrigierenden RAG-Ansatz in Travel Agent einbindet:

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        itinerary = create_itinerary(flights, hotels, attractions)
        return itinerary

    def adjust_based_on_feedback(self, feedback):
        self.experience_data.append(feedback)
        self.user_preferences = adjust_preferences(self.user_preferences, feedback)
        new_itinerary = self.generate_recommendations()
        return new_itinerary

# Example usage
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
new_itinerary = travel_agent.adjust_based_on_feedback(feedback)
print("Updated Itinerary:", new_itinerary)
```

### Vorab-Kontext laden

Beim Vorab-Kontextladen werden relevante Kontext- oder Hintergrundinformationen in das Modell geladen, bevor eine Abfrage verarbeitet wird. Dadurch stehen dem Modell diese Informationen von Anfang an zur Verfügung, sodass es fundiertere Antworten generieren kann, ohne während des Vorgangs weitere Daten abrufen zu müssen.

Hier sehen Sie ein vereinfachtes Beispiel dafür, wie das Vorab-Laden von Kontext für eine Reisebüroanwendung in Python aussehen könnte:

```python
class TravelAgent:
    def __init__(self):
        # Pre-load popular destinations and their information
        self.context = {
            "Paris": {"country": "France", "currency": "Euro", "language": "French", "attractions": ["Eiffel Tower", "Louvre Museum"]},
            "Tokyo": {"country": "Japan", "currency": "Yen", "language": "Japanese", "attractions": ["Tokyo Tower", "Shibuya Crossing"]},
            "New York": {"country": "USA", "currency": "Dollar", "language": "English", "attractions": ["Statue of Liberty", "Times Square"]},
            "Sydney": {"country": "Australia", "currency": "Dollar", "language": "English", "attractions": ["Sydney Opera House", "Bondi Beach"]}
        }

    def get_destination_info(self, destination):
        # Fetch destination information from pre-loaded context
        info = self.context.get(destination)
        if info:
            return f"{destination}:\nCountry: {info['country']}\nCurrency: {info['currency']}\nLanguage: {info['language']}\nAttractions: {', '.join(info['attractions'])}"
        else:
            return f"Sorry, we don't have information on {destination}."

# Example usage
travel_agent = TravelAgent()
print(travel_agent.get_destination_info("Paris"))
print(travel_agent.get_destination_info("Tokyo"))
```

#### Erklärung

1. **Initialisierung (`__init__` Methode)**: Die `TravelAgent` Klasse lädt vorab ein Wörterbuch mit Informationen zu beliebten Reisezielen wie Paris, Tokio, New York und Sydney. Dieses Wörterbuch enthält Details wie Land, Währung, Sprache und wichtigste Sehenswürdigkeiten für jedes Reiseziel.

2. **Informationen abrufen (`get_destination_info` Methode)**: Wenn ein Benutzer nach einem bestimmten Reiseziel fragt, ruft die `get_destination_info` Methode die relevanten Informationen aus dem vorab geladenen Kontextwörterbuch ab.

Durch das Vorab-Laden des Kontexts kann die Reisebüroanwendung schnell auf Benutzeranfragen antworten, ohne diese Informationen in Echtzeit aus einer externen Quelle abrufen zu müssen. Dadurch wird die Anwendung effizienter und reaktionsschneller.

### Den Plan mit einem Ziel beginnen

Einen Plan mit einem Ziel zu beginnen bedeutet, mit einem klaren Ziel oder angestrebten Ergebnis zu starten. Indem dieses Ziel vorab festgelegt wird, kann das Modell es während des iterativen Prozesses als Leitprinzip verwenden. So wird sichergestellt, dass jede Iteration dem gewünschten Ergebnis näher kommt und der Prozess effizienter und zielgerichteter wird.

Hier sehen Sie ein Beispiel dafür, wie Sie für einen Reiseassistenten in Python einen Reiseplan mit einem Ziel beginnen können, bevor Sie ihn iterativ verfeinern:

### Szenario

Ein Reiseassistent möchte für einen Kunden einen individuellen Urlaub planen. Ziel ist es, einen Reiseplan zu erstellen, der die Zufriedenheit des Kunden unter Berücksichtigung seiner Vorlieben und seines Budgets maximiert.

### Schritte

1. Die Vorlieben und das Budget des Kunden festlegen.
2. Auf Grundlage dieser Vorlieben einen ersten Plan erstellen.
3. Den Plan iterativ verfeinern und dabei die Zufriedenheit des Kunden optimieren.

#### Python-Code

```python
class TravelAgent:
    def __init__(self, destinations):
        self.destinations = destinations

    def bootstrap_plan(self, preferences, budget):
        plan = []
        total_cost = 0

        for destination in self.destinations:
            if total_cost + destination['cost'] <= budget and self.match_preferences(destination, preferences):
                plan.append(destination)
                total_cost += destination['cost']

        return plan

    def match_preferences(self, destination, preferences):
        for key, value in preferences.items():
            if destination.get(key) != value:
                return False
        return True

    def iterate_plan(self, plan, preferences, budget):
        for i in range(len(plan)):
            for destination in self.destinations:
                if destination not in plan and self.match_preferences(destination, preferences) and self.calculate_cost(plan, destination) <= budget:
                    plan[i] = destination
                    break
        return plan

    def calculate_cost(self, plan, new_destination):
        return sum(destination['cost'] for destination in plan) + new_destination['cost']

# Example usage
destinations = [
    {"name": "Paris", "cost": 1000, "activity": "sightseeing"},
    {"name": "Tokyo", "cost": 1200, "activity": "shopping"},
    {"name": "New York", "cost": 900, "activity": "sightseeing"},
    {"name": "Sydney", "cost": 1100, "activity": "beach"},
]

preferences = {"activity": "sightseeing"}
budget = 2000

travel_agent = TravelAgent(destinations)
initial_plan = travel_agent.bootstrap_plan(preferences, budget)
print("Initial Plan:", initial_plan)

refined_plan = travel_agent.iterate_plan(initial_plan, preferences, budget)
print("Refined Plan:", refined_plan)
```

#### Erklärung des Codes

1. **Initialisierung (`__init__` Methode)**: Die `TravelAgent` Klasse wird mit einer Liste möglicher Reiseziele initialisiert, die jeweils Attribute wie Name, Kosten und Aktivitätstyp besitzen.

2. **Den Plan beginnen (`bootstrap_plan` Methode)**: Diese Methode erstellt anhand der Vorlieben und des Budgets des Kunden einen ersten Reiseplan. Sie durchläuft die Liste der Reiseziele und nimmt sie in den Plan auf, wenn sie den Vorlieben des Kunden entsprechen und in sein Budget passen.

3. **Vorlieben abgleichen (`match_preferences` Methode)**: Diese Methode prüft, ob ein Reiseziel den Vorlieben des Kunden entspricht.

4. **Den Plan iterativ verfeinern (`iterate_plan` Methode)**: Diese Methode verfeinert den ersten Plan, indem sie versucht, jedes Reiseziel im Plan durch eine bessere Option zu ersetzen und dabei die Vorlieben und Budgetbeschränkungen des Kunden berücksichtigt.

5. **Kosten berechnen (`calculate_cost` Methode)**: Diese Methode berechnet die Gesamtkosten des aktuellen Plans, einschließlich eines möglichen neuen Reiseziels.

#### Beispielverwendung

- **Erster Plan**: Der Reiseassistent erstellt auf Grundlage der Vorliebe des Kunden für Besichtigungen und eines Budgets von $2000.
- **Verfeinerter Plan**: Der Reiseassistent verfeinert den Plan iterativ und optimiert ihn anhand der Vorlieben und des Budgets des Kunden.

Indem der Plan mit einem klaren Ziel beginnt (z. B. der Maximierung der Kundenzufriedenheit) und iterativ verfeinert wird, kann der Reiseassistent einen individuellen und optimierten Reiseplan für den Kunden erstellen. So wird sichergestellt, dass der Reiseplan von Anfang an den Vorlieben und dem Budget des Kunden entspricht und mit jeder Iteration verbessert wird.

### LLMs für erneutes Ranking und Bewertung nutzen

Große Sprachmodelle (LLMs) können zum erneuten Ranking und zur Bewertung eingesetzt werden, indem sie die Relevanz und Qualität abgerufener Dokumente oder generierter Antworten beurteilen. So funktioniert es:

**Abruf:** Beim ersten Abruf wird anhand der Abfrage eine Reihe möglicher Dokumente oder Antworten ermittelt.

**Erneutes Ranking:** Das LLM bewertet diese Kandidaten und ordnet sie anhand ihrer Relevanz und Qualität neu. So werden die relevantesten und hochwertigsten Informationen zuerst angezeigt.

**Bewertung:** Das LLM weist jedem Kandidaten eine Punktzahl zu, die seine Relevanz und Qualität widerspiegelt. Dies hilft dabei, die beste Antwort oder das beste Dokument für den Benutzer auszuwählen.

Durch den Einsatz von LLMs für erneutes Ranking und Bewertung kann das System genauere und kontextuell relevantere Informationen bereitstellen und so die Benutzererfahrung insgesamt verbessern.

Hier sehen Sie ein Beispiel dafür, wie ein Reiseassistent ein großes Sprachmodell (LLM) in Python zum erneuten Ranking und zur Bewertung von Reisezielen anhand der Vorlieben des Benutzers einsetzen könnte:

#### Szenario – Reisen nach Vorlieben

Ein Reiseassistent möchte einem Kunden anhand seiner Vorlieben die besten Reiseziele empfehlen. Das LLM hilft dabei, die Reiseziele neu zu ordnen und zu bewerten, damit die relevantesten Optionen präsentiert werden.

#### Schritte:

1. Die Vorlieben des Benutzers erfassen.
2. Eine Liste möglicher Reiseziele abrufen.
3. Das LLM verwenden, um die Reiseziele anhand der Vorlieben des Benutzers neu zu ordnen und zu bewerten.

So können Sie das vorherige Beispiel aktualisieren, um Azure OpenAI Services zu verwenden:

#### Voraussetzungen

1. Sie benötigen ein Azure-Abonnement.
2. Erstellen Sie eine Azure OpenAI-Ressource und rufen Sie Ihren API-Schlüssel ab.

#### Python-Codebeispiel

```python
import requests
import json

class TravelAgent:
    def __init__(self, destinations):
        self.destinations = destinations

    def get_recommendations(self, preferences, api_key, endpoint):
        # Generate a prompt for the Azure OpenAI
        prompt = self.generate_prompt(preferences)
        
        # Define headers and payload for the request
        headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {api_key}'
        }
        payload = {
            "prompt": prompt,
            "max_tokens": 150,
            "temperature": 0.7
        }
        
        # Call the Azure OpenAI API to get the re-ranked and scored destinations
        response = requests.post(endpoint, headers=headers, json=payload)
        response_data = response.json()
        
        # Extract and return the recommendations
        recommendations = response_data['choices'][0]['text'].strip().split('\n')
        return recommendations

    def generate_prompt(self, preferences):
        prompt = "Here are the travel destinations ranked and scored based on the following user preferences:\n"
        for key, value in preferences.items():
            prompt += f"{key}: {value}\n"
        prompt += "\nDestinations:\n"
        for destination in self.destinations:
            prompt += f"- {destination['name']}: {destination['description']}\n"
        return prompt

# Example usage
destinations = [
    {"name": "Paris", "description": "City of lights, known for its art, fashion, and culture."},
    {"name": "Tokyo", "description": "Vibrant city, famous for its modernity and traditional temples."},
    {"name": "New York", "description": "The city that never sleeps, with iconic landmarks and diverse culture."},
    {"name": "Sydney", "description": "Beautiful harbour city, known for its opera house and stunning beaches."},
]

preferences = {"activity": "sightseeing", "culture": "diverse"}
api_key = 'your_azure_openai_api_key'
endpoint = 'https://your-endpoint.com/openai/deployments/your-deployment-name/completions?api-version=2022-12-01'

travel_agent = TravelAgent(destinations)
recommendations = travel_agent.get_recommendations(preferences, api_key, endpoint)
print("Recommended Destinations:")
for rec in recommendations:
    print(rec)
```

#### Erklärung des Codes – Preference Booker

1. **Initialisierung**: Die `TravelAgent` Klasse wird mit einer Liste möglicher Reiseziele initialisiert, die jeweils Attribute wie Name und Beschreibung besitzen.

2. **Empfehlungen abrufen (`get_recommendations` Methode)**: Diese Methode erstellt anhand der Vorlieben des Benutzers eine Eingabeaufforderung für den Azure OpenAI-Dienst und sendet eine HTTP-POST-Anfrage an die Azure-OpenAI-API, um neu geordnete und bewertete Reiseziele abzurufen.

3. **Eingabeaufforderung generieren (`generate_prompt` Methode)**: Diese Methode erstellt eine Eingabeaufforderung für Azure OpenAI, die die Vorlieben des Benutzers und die Liste der Reiseziele enthält. Die Eingabeaufforderung weist das Modell an, die Reiseziele anhand der angegebenen Vorlieben neu zu ordnen und zu bewerten.

4. **API-Aufruf**: Die `requests` Bibliothek wird verwendet, um eine HTTP-POST-Anfrage an den Azure-OpenAI-API-Endpunkt zu senden. Die Antwort enthält die neu geordneten und bewerteten Reiseziele.

5. **Beispielverwendung**: Der Reiseassistent erfasst die Vorlieben des Benutzers (z. B. Interesse an Besichtigungen und vielfältiger Kultur) und verwendet den Azure-OpenAI-Dienst, um neu geordnete und bewertete Empfehlungen für Reiseziele abzurufen.

Ersetzen Sie unbedingt `your_azure_openai_api_key` durch Ihren tatsächlichen Azure-OpenAI-API-Schlüssel und `https://your-endpoint.com/...` durch die tatsächliche Endpunkt-URL Ihrer Azure-OpenAI-Bereitstellung.

Mithilfe des LLM für erneutes Ranking und Bewertung kann der Reiseassistent Kunden individuellere und relevantere Reiseempfehlungen geben und so deren Gesamterlebnis verbessern.

### RAG: Prompting-Technik oder Tool

Retrieval-Augmented Generation (RAG) kann bei der Entwicklung von KI-Agenten sowohl als Prompting-Technik als auch als Tool eingesetzt werden. Wenn Sie den Unterschied zwischen beiden verstehen, können Sie RAG in Ihren Projekten effektiver nutzen.

#### RAG als Prompting-Technik

**Was ist das?**

- Als Prompting-Technik umfasst RAG die Formulierung spezifischer Abfragen oder Prompts, die den Abruf relevanter Informationen aus einem umfangreichen Korpus oder einer Datenbank steuern. Diese Informationen werden anschließend zum Generieren von Antworten oder Aktionen verwendet.

**So funktioniert es:**

1. **Prompts formulieren**: Erstellen Sie gut strukturierte Prompts oder Abfragen auf Grundlage der jeweiligen Aufgabe oder der Eingabe des Benutzers.
2. **Informationen abrufen**: Verwenden Sie die Prompts, um relevante Daten aus einer vorhandenen Wissensdatenbank oder einem Datensatz zu suchen.
3. **Antwort generieren**: Kombinieren Sie die abgerufenen Informationen mit generativen KI-Modellen, um eine umfassende und schlüssige Antwort zu erstellen.

**Beispiel für einen Reiseassistenten**:

- Benutzereingabe: „Ich möchte Museen in Paris besuchen.“
- Prompt: „Finde die besten Museen in Paris.“
- Abgerufene Informationen: Details zum Louvre, Musée d'Orsay usw.
- Generierte Antwort: „Hier sind einige der besten Museen in Paris: der Louvre, das Musée d'Orsay und das Centre Pompidou.“

#### RAG als Tool

**Was ist das?**

- Als Tool ist RAG ein integriertes System, das den Abruf- und Generierungsprozess automatisiert. So können Entwickler komplexe KI-Funktionen einfacher implementieren, ohne für jede Abfrage manuell Prompts formulieren zu müssen.

**So funktioniert es:**

1. **Integration**: Betten Sie RAG in die Architektur des KI-Agenten ein, damit dieser Abruf- und Generierungsaufgaben automatisch ausführen kann.
2. **Automatisierung**: Das Tool verwaltet den gesamten Prozess – vom Empfang der Benutzereingabe bis zur Generierung der endgültigen Antwort –, ohne dass für jeden Schritt explizite Prompts erforderlich sind.
3. **Effizienz**: Verbessert die Leistung des Agenten, indem der Abruf- und Generierungsprozess optimiert wird. Dadurch sind schnellere und genauere Antworten möglich.

**Beispiel für einen Reiseassistenten**:

- Benutzereingabe: „Ich möchte Museen in Paris besuchen.“
- RAG-Tool: Ruft automatisch Informationen zu Museen ab und generiert eine Antwort.
- Generierte Antwort: „Hier sind einige der besten Museen in Paris: der Louvre, das Musée d'Orsay und das Centre Pompidou.“

### Vergleich

| Aspekt                 | Prompting-Technik                                        | Tool                                                  |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **Manuell oder automatisch**| Manuelle Formulierung von Prompts für jede Abfrage.               | Automatisierter Abruf- und Generierungsprozess.       |
| **Kontrolle**            | Bietet mehr Kontrolle über den Abrufprozess.             | Optimiert und automatisiert den Abruf und die Generierung.|
| **Flexibilität**        | Ermöglicht an spezifische Anforderungen angepasste Prompts.      | Effizienter bei groß angelegten Implementierungen.       |
| **Komplexität**         | Erfordert das Formulieren und Anpassen von Prompts.                  | Lässt sich leichter in die Architektur eines KI-Agenten integrieren. |

### Praxisbeispiele

**Beispiel für eine Prompting-Technik:**

```python
def search_museums_in_paris():
    prompt = "Find top museums in Paris"
    search_results = search_web(prompt)
    return search_results

museums = search_museums_in_paris()
print("Top Museums in Paris:", museums)
```

**Beispiel für ein Tool:**

```python
class Travel_Agent:
    def __init__(self):
        self.rag_tool = RAGTool()

    def get_museums_in_paris(self):
        user_input = "I want to visit museums in Paris."
        response = self.rag_tool.retrieve_and_generate(user_input)
        return response

travel_agent = Travel_Agent()
museums = travel_agent.get_museums_in_paris()
print("Top Museums in Paris:", museums)
```

### Relevanz bewerten

Die Bewertung der Relevanz ist ein entscheidender Aspekt für die Leistung von KI-Agenten. Sie stellt sicher, dass die vom Agenten abgerufenen und generierten Informationen für den Benutzer angemessen, korrekt und nützlich sind. Sehen wir uns an, wie sich die Relevanz von KI-Agenten bewerten lässt, einschließlich praktischer Beispiele und Techniken.

#### Zentrale Konzepte zur Bewertung der Relevanz

1. **Kontextbewusstsein**:
   - Der Agent muss den Kontext der Abfrage des Benutzers verstehen, um relevante Informationen abzurufen und zu generieren.
   - Beispiel: Wenn ein Benutzer nach den „besten Restaurants in Paris“ fragt, sollte der Agent die Vorlieben des Benutzers berücksichtigen, etwa die gewünschte Küche und das Budget.

2. **Genauigkeit**:
   - Die vom Agenten bereitgestellten Informationen sollten sachlich korrekt und aktuell sein.
   - Beispiel: Aktuell geöffnete Restaurants mit guten Bewertungen empfehlen, anstatt veraltete oder geschlossene Optionen vorzuschlagen.

3. **Benutzerabsicht**:
   - Der Agent sollte die Absicht des Benutzers hinter der Abfrage erschließen, um möglichst relevante Informationen bereitzustellen.
   - Beispiel: Wenn ein Benutzer nach „günstigen Hotels“ fragt, sollte der Agent preiswerte Optionen bevorzugen.

4. **Feedbackschleife**:
   - Durch das fortlaufende Erfassen und Analysieren von Benutzerfeedback kann der Agent die Bewertung der Relevanz verfeinern.
   - Beispiel: Bewertungen und Feedback zu früheren Empfehlungen einbeziehen, um zukünftige Antworten zu verbessern.

#### Praktische Techniken zur Bewertung der Relevanz

1. **Relevanzbewertung**:
   - Weisen Sie jedem abgerufenen Element eine Relevanzbewertung zu, die angibt, wie gut es zur Abfrage und zu den Vorlieben des Benutzers passt.
   - Beispiel:

     ```python
     def relevance_score(item, query):
         score = 0
         if item['category'] in query['interests']:
             score += 1
         if item['price'] <= query['budget']:
             score += 1
         if item['location'] == query['destination']:
             score += 1
         return score
     ```

2. **Filtern und ordnen**:
   - Filtern Sie irrelevante Elemente heraus und ordnen Sie die übrigen anhand ihrer Relevanzbewertungen.
   - Beispiel:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **Verarbeitung natürlicher Sprache (NLP)**:
   - Verwenden Sie NLP-Techniken, um die Abfrage des Benutzers zu verstehen und relevante Informationen abzurufen.
   - Beispiel:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **Benutzerfeedback einbeziehen**:
   - Erfassen Sie Benutzerfeedback zu den bereitgestellten Empfehlungen und verwenden Sie es, um zukünftige Relevanzbewertungen anzupassen.
   - Beispiel:

     ```python
     def adjust_based_on_feedback(feedback, items):
         for item in items:
             if item['name'] in feedback['liked']:
                 item['relevance'] += 1
             if item['name'] in feedback['disliked']:
                 item['relevance'] -= 1
         return items
     ```

#### Beispiel: Relevanzbewertung in einem Reiseassistenten

Hier sehen Sie ein praktisches Beispiel dafür, wie Travel Agent die Relevanz von Reiseempfehlungen bewerten kann:

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        ranked_hotels = self.filter_and_rank(hotels, self.user_preferences)
        itinerary = create_itinerary(flights, ranked_hotels, attractions)
        return itinerary

    def filter_and_rank(self, items, query):
        ranked_items = sorted(items, key=lambda item: self.relevance_score(item, query), reverse=True)
        return ranked_items[:10]  # Return top 10 relevant items

    def relevance_score(self, item, query):
        score = 0
        if item['category'] in query['interests']:
            score += 1
        if item['price'] <= query['budget']:
            score += 1
        if item['location'] == query['destination']:
            score += 1
        return score

    def adjust_based_on_feedback(self, feedback, items):
        for item in items:
            if item['name'] in feedback['liked']:
                item['relevance'] += 1
            if item['name'] in feedback['disliked']:
                item['relevance'] -= 1
        return items

# Example usage
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
updated_items = travel_agent.adjust_based_on_feedback(feedback, itinerary['hotels'])
print("Updated Itinerary with Feedback:", updated_items)
```

### Mit Absicht suchen

Bei der Suche mit Absicht geht es darum, den zugrunde liegenden Zweck oder das Ziel hinter einer Abfrage zu verstehen und zu interpretieren, um möglichst relevante und nützliche Informationen abzurufen und zu generieren. Dieser Ansatz geht über den bloßen Abgleich von Schlüsselwörtern hinaus und konzentriert sich darauf, die tatsächlichen Bedürfnisse und den Kontext des Benutzers zu erfassen.

#### Zentrale Konzepte der Suche mit Absicht

1. **Die Benutzerabsicht verstehen**:
   - Die Benutzerabsicht lässt sich in drei Haupttypen einteilen: informativ, navigationsbezogen und transaktional.
     - **Informative Absicht**: Der Benutzer sucht Informationen zu einem Thema (z. B. „Was sind die besten Museen in Paris?“).
     - **Navigationsbezogene Absicht**: Der Benutzer möchte zu einer bestimmten Website oder Seite gelangen (z. B. „Offizielle Website des Louvre“).
     - **Transaktionale Absicht**: Der Benutzer möchte eine Transaktion durchführen, etwa einen Flug buchen oder einen Kauf tätigen (z. B. „Einen Flug nach Paris buchen“).

2. **Kontextbewusstsein**:
   - Die Analyse des Kontexts der Abfrage des Benutzers hilft dabei, dessen Absicht korrekt zu erkennen. Dazu gehört, frühere Interaktionen, Benutzerpräferenzen und die konkreten Details der aktuellen Abfrage zu berücksichtigen.

3. **Verarbeitung natürlicher Sprache (NLP)**:
   - NLP-Techniken werden eingesetzt, um die von Benutzern gestellten Abfragen in natürlicher Sprache zu verstehen und zu interpretieren. Dazu gehören Aufgaben wie die Erkennung von Entitäten, die Sentimentanalyse und das Parsen von Abfragen.

4. **Personalisierung**:
   - Wenn Suchergebnisse anhand des Verlaufs, der Vorlieben und des Feedbacks des Benutzers personalisiert werden, erhöht sich die Relevanz der abgerufenen Informationen.

#### Praxisbeispiel: Suche mit Absicht in einem Reiseassistenten

Sehen wir uns am Beispiel von Travel Agent an, wie sich die Suche mit Absicht implementieren lässt.

1. **Erfassen von Nutzerpräferenzen**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Ermitteln der Nutzerabsicht**

   ```python
   def identify_intent(query):
       if "book" in query or "purchase" in query:
           return "transactional"
       elif "website" in query or "official" in query:
           return "navigational"
       else:
           return "informational"
   ```

3. **Kontextbewusstsein**

   ```python
   def analyze_context(query, user_history):
       # Combine current query with user history to understand context
       context = {
           "current_query": query,
           "user_history": user_history
       }
       return context
   ```

4. **Suchen und Personalisieren von Ergebnissen**

   ```python
   def search_with_intent(query, preferences, user_history):
       intent = identify_intent(query)
       context = analyze_context(query, user_history)
       if intent == "informational":
           search_results = search_information(query, preferences)
       elif intent == "navigational":
           search_results = search_navigation(query)
       elif intent == "transactional":
           search_results = search_transaction(query, preferences)
       personalized_results = personalize_results(search_results, user_history)
       return personalized_results

   def search_information(query, preferences):
       # Example search logic for informational intent
       results = search_web(f"best {preferences['interests']} in {preferences['destination']}")
       return results

   def search_navigation(query):
       # Example search logic for navigational intent
       results = search_web(query)
       return results

   def search_transaction(query, preferences):
       # Example search logic for transactional intent
       results = search_web(f"book {query} to {preferences['destination']}")
       return results

   def personalize_results(results, user_history):
       # Example personalization logic
       personalized = [result for result in results if result not in user_history]
       return personalized[:10]  # Return top 10 personalized results
   ```

5. **Beispielanwendung**

   ```python
   travel_agent = Travel_Agent()
   preferences = {
       "destination": "Paris",
       "interests": ["museums", "cuisine"]
   }
   travel_agent.gather_preferences(preferences)
   user_history = ["Louvre Museum website", "Book flight to Paris"]
   query = "best museums in Paris"
   results = search_with_intent(query, preferences, user_history)
   print("Search Results:", results)
   ```

---

## 4. Codegenerierung als Werkzeug

Codegenerierende Agenten nutzen KI-Modelle, um Code zu schreiben und auszuführen, komplexe Probleme zu lösen und Aufgaben zu automatisieren.

### Codegenerierende Agenten

Codegenerierende Agenten nutzen generative KI-Modelle, um Code zu schreiben und auszuführen. Diese Agenten können komplexe Probleme lösen, Aufgaben automatisieren und wertvolle Erkenntnisse liefern, indem sie Code in verschiedenen Programmiersprachen generieren und ausführen.

#### Praktische Anwendungen

1. **Automatisierte Codegenerierung**: Generiert Codeausschnitte für bestimmte Aufgaben, etwa Datenanalyse, Web Scraping oder maschinelles Lernen.
2. **SQL als RAG**: Verwendet SQL-Abfragen, um Daten aus Datenbanken abzurufen und zu bearbeiten.
3. **Problemlösung**: Erstellt und führt Code aus, um bestimmte Probleme zu lösen, beispielsweise Algorithmen zu optimieren oder Daten zu analysieren.

#### Beispiel: Codegenerierender Agent für die Datenanalyse

Stell dir vor, du entwickelst einen codegenerierenden Agenten. So könnte er funktionieren:

1. **Aufgabe**: Einen Datensatz analysieren, um Trends und Muster zu erkennen.
2. **Schritte**:
   - Den Datensatz in ein Datenanalysewerkzeug laden.
   - SQL-Abfragen generieren, um die Daten zu filtern und zu aggregieren.
   - Die Abfragen ausführen und die Ergebnisse abrufen.
   - Die Ergebnisse verwenden, um Visualisierungen und Erkenntnisse zu erstellen.
3. **Erforderliche Ressourcen**: Zugriff auf den Datensatz, Datenanalysewerkzeuge und SQL-Funktionen.
4. **Erfahrung**: Frühere Analyseergebnisse verwenden, um die Genauigkeit und Relevanz künftiger Analysen zu verbessern.

### Beispiel: Codegenerierender Agent für Reiseplanung

In diesem Beispiel entwickeln wir einen codegenerierenden Agenten namens Travel Agent, der Nutzern bei der Reiseplanung hilft, indem er Code generiert und ausführt. Dieser Agent kann Aufgaben wie das Abrufen von Reiseoptionen, das Filtern von Ergebnissen und das Zusammenstellen eines Reiseplans mithilfe generativer KI übernehmen.

#### Überblick über den codegenerierenden Agenten

1. **Erfassen von Nutzerpräferenzen**: Erfasst Nutzereingaben wie Reiseziel, Reisedaten, Budget und Interessen.
2. **Generieren von Code zum Abrufen von Daten**: Generiert Codeausschnitte, um Daten zu Flügen, Hotels und Sehenswürdigkeiten abzurufen.
3. **Ausführen des generierten Codes**: Führt den generierten Code aus, um aktuelle Informationen abzurufen.
4. **Erstellen eines Reiseplans**: Fasst die abgerufenen Daten zu einem personalisierten Reiseplan zusammen.
5. **Anpassen auf Grundlage von Feedback**: Erhält Nutzerfeedback und generiert bei Bedarf den Code erneut, um die Ergebnisse zu verfeinern.

#### Schrittweise Implementierung

1. **Erfassen von Nutzerpräferenzen**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Generieren von Code zum Abrufen von Daten**

   ```python
   def generate_code_to_fetch_data(preferences):
       # Example: Generate code to search for flights based on user preferences
       code = f"""
       def search_flights():
           import requests
           response = requests.get('https://api.example.com/flights', params={preferences})
           return response.json()
       """
       return code

   def generate_code_to_fetch_hotels(preferences):
       # Example: Generate code to search for hotels
       code = f"""
       def search_hotels():
           import requests
           response = requests.get('https://api.example.com/hotels', params={preferences})
           return response.json()
       """
       return code
   ```

3. **Ausführen des generierten Codes**

   ```python
   def execute_code(code):
       # Execute the generated code using exec
       exec(code)
       result = locals()
       return result

   travel_agent = Travel_Agent()
   preferences = {
       "destination": "Paris",
       "dates": "2025-04-01 to 2025-04-10",
       "budget": "moderate",
       "interests": ["museums", "cuisine"]
   }
   travel_agent.gather_preferences(preferences)
   
   flight_code = generate_code_to_fetch_data(preferences)
   hotel_code = generate_code_to_fetch_hotels(preferences)
   
   flights = execute_code(flight_code)
   hotels = execute_code(hotel_code)

   print("Flight Options:", flights)
   print("Hotel Options:", hotels)
   ```

4. **Erstellen eines Reiseplans**

   ```python
   def generate_itinerary(flights, hotels, attractions):
       itinerary = {
           "flights": flights,
           "hotels": hotels,
           "attractions": attractions
       }
       return itinerary

   attractions = search_attractions(preferences)
   itinerary = generate_itinerary(flights, hotels, attractions)
   print("Suggested Itinerary:", itinerary)
   ```

5. **Anpassen auf Grundlage von Feedback**

   ```python
   def adjust_based_on_feedback(feedback, preferences):
       # Adjust preferences based on user feedback
       if "liked" in feedback:
           preferences["favorites"] = feedback["liked"]
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       return preferences

   feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
   updated_preferences = adjust_based_on_feedback(feedback, preferences)
   
   # Regenerate and execute code with updated preferences
   updated_flight_code = generate_code_to_fetch_data(updated_preferences)
   updated_hotel_code = generate_code_to_fetch_hotels(updated_preferences)
   
   updated_flights = execute_code(updated_flight_code)
   updated_hotels = execute_code(updated_hotel_code)
   
   updated_itinerary = generate_itinerary(updated_flights, updated_hotels, attractions)
   print("Updated Itinerary:", updated_itinerary)
   ```

### Umweltbewusstsein und Schlussfolgerungsfähigkeit nutzen

Die Abfragegenerierung lässt sich durchaus verbessern, indem das Tabellenschema berücksichtigt und Umweltbewusstsein sowie Schlussfolgerungsfähigkeit genutzt werden.

Hier ein Beispiel, wie sich das umsetzen lässt:

1. **Das Schema verstehen**: Das System versteht das Tabellenschema und nutzt diese Informationen als Grundlage für die Abfragegenerierung.
2. **Anpassen auf Grundlage von Feedback**: Das System passt die Nutzerpräferenzen anhand des Feedbacks an und leitet daraus ab, welche Felder im Schema aktualisiert werden müssen.
3. **Abfragen generieren und ausführen**: Das System generiert und führt Abfragen aus, um anhand der neuen Präferenzen aktualisierte Flug- und Hoteldaten abzurufen.

Hier ist ein aktualisiertes Python-Codebeispiel, das diese Konzepte berücksichtigt:

```python
def adjust_based_on_feedback(feedback, preferences, schema):
    # Adjust preferences based on user feedback
    if "liked" in feedback:
        preferences["favorites"] = feedback["liked"]
    if "disliked" in feedback:
        preferences["avoid"] = feedback["disliked"]
    # Reasoning based on schema to adjust other related preferences
    for field in schema:
        if field in preferences:
            preferences[field] = adjust_based_on_environment(feedback, field, schema)
    return preferences

def adjust_based_on_environment(feedback, field, schema):
    # Custom logic to adjust preferences based on schema and feedback
    if field in feedback["liked"]:
        return schema[field]["positive_adjustment"]
    elif field in feedback["disliked"]:
        return schema[field]["negative_adjustment"]
    return schema[field]["default"]

def generate_code_to_fetch_data(preferences):
    # Generate code to fetch flight data based on updated preferences
    return f"fetch_flights(preferences={preferences})"

def generate_code_to_fetch_hotels(preferences):
    # Generate code to fetch hotel data based on updated preferences
    return f"fetch_hotels(preferences={preferences})"

def execute_code(code):
    # Simulate execution of code and return mock data
    return {"data": f"Executed: {code}"}

def generate_itinerary(flights, hotels, attractions):
    # Generate itinerary based on flights, hotels, and attractions
    return {"flights": flights, "hotels": hotels, "attractions": attractions}

# Example schema
schema = {
    "favorites": {"positive_adjustment": "increase", "negative_adjustment": "decrease", "default": "neutral"},
    "avoid": {"positive_adjustment": "decrease", "negative_adjustment": "increase", "default": "neutral"}
}

# Example usage
preferences = {"favorites": "sightseeing", "avoid": "crowded places"}
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
updated_preferences = adjust_based_on_feedback(feedback, preferences, schema)

# Regenerate and execute code with updated preferences
updated_flight_code = generate_code_to_fetch_data(updated_preferences)
updated_hotel_code = generate_code_to_fetch_hotels(updated_preferences)

updated_flights = execute_code(updated_flight_code)
updated_hotels = execute_code(updated_hotel_code)

updated_itinerary = generate_itinerary(updated_flights, updated_hotels, feedback["liked"])
print("Updated Itinerary:", updated_itinerary)
```

#### Erklärung – Buchung auf Grundlage von Feedback

1. **Schema-Bewusstsein**: Das `schema` Wörterbuch legt fest, wie Präferenzen auf Grundlage des Feedbacks angepasst werden sollen. Es enthält Felder wie `favorites` und `avoid`, denen entsprechende Anpassungen zugeordnet sind.
2. **Präferenzen anpassen (`adjust_based_on_feedback` Methode)**: Diese Methode passt die Präferenzen anhand des Nutzerfeedbacks an.
3. **Umgebungsbasierte Anpassungen (`adjust_based_on_environment` Methode)**: Diese Methode passt die Anpassungen an das Schema und das Feedback an.
4. **Abfragen generieren und ausführen**: Das System generiert Code, um anhand der angepassten Präferenzen aktualisierte Flug- und Hoteldaten abzurufen, und simuliert die Ausführung dieser Abfragen.
5. **Reiseplan erstellen**: Das System erstellt auf Grundlage der neuen Flug-, Hotel- und Sehenswürdigkeitsdaten einen aktualisierten Reiseplan.

Indem das System die Umgebung berücksichtigt und auf Grundlage des Schemas Schlussfolgerungen zieht, kann es genauere und relevantere Abfragen generieren. Das führt zu besseren Reiseempfehlungen und einem stärker personalisierten Nutzererlebnis.

### SQL als Retrieval-Augmented Generation verwenden (RAG) Technik

SQL (Structured Query Language) ist ein leistungsstarkes Werkzeug für die Interaktion mit Datenbanken. Als Teil eines Retrieval-Augmented-Generation-Ansatzes (RAG) kann SQL relevante Daten aus Datenbanken abrufen, die KI-Agenten als Grundlage für Antworten oder Aktionen dienen. Sehen wir uns an, wie SQL im Kontext von Travel Agent als RAG-Technik eingesetzt werden kann.

#### Wichtige Konzepte

1. **Interaktion mit Datenbanken**:
   - SQL wird verwendet, um Datenbanken abzufragen, relevante Informationen abzurufen und Daten zu bearbeiten.
   - Beispiel: Flugdaten, Hotelinformationen und Sehenswürdigkeiten aus einer Reisedatenbank abrufen.

2. **Integration in RAG**:
   - SQL-Abfragen werden anhand der Nutzereingaben und Präferenzen generiert.
   - Die abgerufenen Daten werden anschließend verwendet, um personalisierte Empfehlungen oder Aktionen zu erstellen.

3. **Dynamische Abfragegenerierung**:
   - Der KI-Agent generiert dynamische SQL-Abfragen anhand des Kontexts und der Bedürfnisse der Nutzer.
   - Beispiel: SQL-Abfragen anpassen, um Ergebnisse anhand von Budget, Reisedaten und Interessen zu filtern.

#### Anwendungen

- **Automatisierte Codegenerierung**: Codeausschnitte für bestimmte Aufgaben generieren.
- **SQL als RAG**: SQL-Abfragen zum Bearbeiten von Daten verwenden.
- **Problemlösung**: Code erstellen und ausführen, um Probleme zu lösen.

**Beispiel**:
Ein Datenanalyse-Agent:

1. **Aufgabe**: Einen Datensatz analysieren, um Trends zu erkennen.
2. **Schritte**:
   - Den Datensatz laden.
   - SQL-Abfragen zum Filtern der Daten generieren.
   - Abfragen ausführen und Ergebnisse abrufen.
   - Visualisierungen und Erkenntnisse erstellen.
3. **Ressourcen**: Zugriff auf den Datensatz, SQL-Funktionen.
4. **Erfahrung**: Frühere Ergebnisse verwenden, um künftige Analysen zu verbessern.

#### Praktisches Beispiel: SQL in Travel Agent verwenden

1. **Nutzerpräferenzen erfassen**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **SQL-Abfragen generieren**

   ```python
   def generate_sql_query(table, preferences):
       query = f"SELECT * FROM {table} WHERE "
       conditions = []
       for key, value in preferences.items():
           conditions.append(f"{key}='{value}'")
       query += " AND ".join(conditions)
       return query
   ```

3. **SQL-Abfragen ausführen**

   ```python
   import sqlite3

   def execute_sql_query(query, database="travel.db"):
       connection = sqlite3.connect(database)
       cursor = connection.cursor()
       cursor.execute(query)
       results = cursor.fetchall()
       connection.close()
       return results
   ```

4. **Empfehlungen erstellen**

   ```python
   def generate_recommendations(preferences):
       flight_query = generate_sql_query("flights", preferences)
       hotel_query = generate_sql_query("hotels", preferences)
       attraction_query = generate_sql_query("attractions", preferences)
       
       flights = execute_sql_query(flight_query)
       hotels = execute_sql_query(hotel_query)
       attractions = execute_sql_query(attraction_query)
       
       itinerary = {
           "flights": flights,
           "hotels": hotels,
           "attractions": attractions
       }
       return itinerary

   travel_agent = Travel_Agent()
   preferences = {
       "destination": "Paris",
       "dates": "2025-04-01 to 2025-04-10",
       "budget": "moderate",
       "interests": ["museums", "cuisine"]
   }
   travel_agent.gather_preferences(preferences)
   itinerary = generate_recommendations(preferences)
   print("Suggested Itinerary:", itinerary)
   ```

#### Beispielhafte SQL-Abfragen

1. **Flugabfrage**

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. **Hotelabfrage**

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. **Abfrage zu Sehenswürdigkeiten**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

Indem SQL als Teil der Retrieval-Augmented-Generation-Technik (RAG) genutzt wird, können KI-Agenten wie Travel Agent dynamisch relevante Daten abrufen und verwenden, um genaue und personalisierte Empfehlungen bereitzustellen.

### Beispiel für Metakognition

Um die Umsetzung von Metakognition zu veranschaulichen, erstellen wir einen einfachen Agenten, der *seinen Entscheidungsprozess reflektiert* während er ein Problem löst. In diesem Beispiel entwickeln wir ein System, bei dem ein Agent versucht, die Wahl eines Hotels zu optimieren. Anschließend bewertet er seine eigenen Schlussfolgerungen und passt seine Strategie an, wenn er Fehler macht oder suboptimale Entscheidungen trifft.

Wir simulieren dies anhand eines einfachen Beispiels, in dem der Agent Hotels anhand einer Kombination aus Preis und Qualität auswählt. Er reflektiert dabei über seine Entscheidungen und passt sie entsprechend an.

#### So wird Metakognition veranschaulicht:

1. **Erste Entscheidung**: Der Agent wählt das günstigste Hotel, ohne die Auswirkungen auf die Qualität zu berücksichtigen.
2. **Reflexion und Bewertung**: Nach der ersten Auswahl prüft der Agent anhand des Nutzerfeedbacks, ob das Hotel eine „schlechte“ Wahl war. Stellt er fest, dass die Qualität des Hotels zu niedrig war, reflektiert er seine Schlussfolgerungen.
3. **Strategie anpassen**: Der Agent passt seine Strategie auf Grundlage seiner Reflexion an und wechselt von „günstigstes“ zu „highest_qualityhighest_quality“, wodurch sich sein Entscheidungsprozess in künftigen Durchläufen verbessert.

Hier ein Beispiel:

```python
class HotelRecommendationAgent:
    def __init__(self):
        self.previous_choices = []  # Stores the hotels chosen previously
        self.corrected_choices = []  # Stores the corrected choices
        self.recommendation_strategies = ['cheapest', 'highest_quality']  # Available strategies

    def recommend_hotel(self, hotels, strategy):
        """
        Recommend a hotel based on the chosen strategy.
        The strategy can either be 'cheapest' or 'highest_quality'.
        """
        if strategy == 'cheapest':
            recommended = min(hotels, key=lambda x: x['price'])
        elif strategy == 'highest_quality':
            recommended = max(hotels, key=lambda x: x['quality'])
        else:
            recommended = None
        self.previous_choices.append((strategy, recommended))
        return recommended

    def reflect_on_choice(self):
        """
        Reflect on the last choice made and decide if the agent should adjust its strategy.
        The agent considers if the previous choice led to a poor outcome.
        """
        if not self.previous_choices:
            return "No choices made yet."

        last_choice_strategy, last_choice = self.previous_choices[-1]
        # Let's assume we have some user feedback that tells us whether the last choice was good or not
        user_feedback = self.get_user_feedback(last_choice)

        if user_feedback == "bad":
            # Adjust strategy if the previous choice was unsatisfactory
            new_strategy = 'highest_quality' if last_choice_strategy == 'cheapest' else 'cheapest'
            self.corrected_choices.append((new_strategy, last_choice))
            return f"Reflecting on choice. Adjusting strategy to {new_strategy}."
        else:
            return "The choice was good. No need to adjust."

    def get_user_feedback(self, hotel):
        """
        Simulate user feedback based on hotel attributes.
        For simplicity, assume if the hotel is too cheap, the feedback is "bad".
        If the hotel has quality less than 7, feedback is "bad".
        """
        if hotel['price'] < 100 or hotel['quality'] < 7:
            return "bad"
        return "good"

# Simulate a list of hotels (price and quality)
hotels = [
    {'name': 'Budget Inn', 'price': 80, 'quality': 6},
    {'name': 'Comfort Suites', 'price': 120, 'quality': 8},
    {'name': 'Luxury Stay', 'price': 200, 'quality': 9}
]

# Create an agent
agent = HotelRecommendationAgent()

# Step 1: The agent recommends a hotel using the "cheapest" strategy
recommended_hotel = agent.recommend_hotel(hotels, 'cheapest')
print(f"Recommended hotel (cheapest): {recommended_hotel['name']}")

# Step 2: The agent reflects on the choice and adjusts strategy if necessary
reflection_result = agent.reflect_on_choice()
print(reflection_result)

# Step 3: The agent recommends again, this time using the adjusted strategy
adjusted_recommendation = agent.recommend_hotel(hotels, 'highest_quality')
print(f"Adjusted hotel recommendation (highest_quality): {adjusted_recommendation['name']}")
```

#### Metakognitive Fähigkeiten von Agenten

Entscheidend ist hier die Fähigkeit des Agenten:
- Seine bisherigen Entscheidungen und seinen Entscheidungsprozess zu bewerten.
- Seine Strategie auf Grundlage dieser Reflexion anzupassen – Metakognition in der Praxis.

Dies ist eine einfache Form der Metakognition, bei der das System seinen Schlussfolgerungsprozess anhand internen Feedbacks anpassen kann.

### Fazit

Metakognition ist ein leistungsstarkes Werkzeug, das die Fähigkeiten von KI-Agenten erheblich erweitern kann. Durch die Integration metakognitiver Prozesse lassen sich intelligentere, anpassungsfähigere und effizientere Agenten entwickeln. Nutze die zusätzlichen Ressourcen, um die faszinierende Welt der Metakognition bei KI-Agenten weiter zu erkunden.

### Weitere Fragen zum Metakognitions-Entwurfsmuster?

Tritt dem [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) bei, um andere Lernende kennenzulernen, an Sprechstunden teilzunehmen und Antworten auf deine Fragen zu KI-Agenten zu erhalten.

## Vorherige Lektion

[Entwurfsmuster für Multi-Agenten-Systeme](../08-multi-agent/README.md)

## Nächste Lektion

[KI-Agenten in der Produktion](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->