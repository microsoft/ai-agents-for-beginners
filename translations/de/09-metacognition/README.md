[![Multi-Agent-Design](../../../translated_images/de/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(Klicke auf das Bild oben, um das Video zu dieser Lektion anzusehen)_
# Metakognition in KI-Agenten

## Einführung

Das [Python-Notebook](./code_samples/09-python-agent-framework.ipynb) wird in einem Foundry-Projekt mit deiner CLI-Anmeldung ausgeführt. Folge der [Kurseinrichtung](../00-course-setup/README.md#verify-your-setup); der API-Schlüssel, der weiter unten in einem separaten Beispiel gezeigt wird, ist für das Notebook nicht erforderlich.

Willkommen zur Lektion über Metakognition in KI-Agenten! Dieses Kapitel richtet sich an Anfänger, die neugierig darauf sind, wie KI-Agenten über ihre eigenen Denkprozesse nachdenken können. Am Ende dieser Lektion wirst du wichtige Konzepte verstehen und mit praktischen Beispielen ausgestattet sein, um Metakognition beim Entwurf von KI-Agenten anzuwenden.

## Lernziele

Nach Abschluss dieser Lektion wirst du Folgendes können:

1. Die Auswirkungen von Schlussfolgerungsschleifen in Agentendefinitionen verstehen.
2. Planungs- und Bewertungstechniken einsetzen, um selbstkorrigierenden Agenten zu helfen.
3. Eigene Agenten erstellen, die Code bearbeiten können, um Aufgaben zu erledigen.

## Einführung in die Metakognition

Metakognition bezeichnet höherstufige kognitive Prozesse, bei denen man über das eigene Denken nachdenkt. Für KI-Agenten bedeutet dies, dass sie ihre Handlungen auf der Grundlage von Selbstwahrnehmung und vergangenen Erfahrungen bewerten und anpassen können. Metakognition oder „Nachdenken über das Denken“ ist ein wichtiges Konzept bei der Entwicklung agentischer KI-Systeme. Dazu gehört, dass sich KI-Systeme ihrer eigenen internen Prozesse bewusst sind und ihr Verhalten entsprechend überwachen, regulieren und anpassen können. Ähnlich wie wir es tun, wenn wir die Stimmung im Raum erfassen oder ein Problem betrachten. Dieses Selbstbewusstsein kann KI-Systemen helfen, bessere Entscheidungen zu treffen, Fehler zu erkennen und ihre Leistung im Laufe der Zeit zu verbessern – und stellt erneut eine Verbindung zum Turing-Test und zur Debatte darüber her, ob KI die Kontrolle übernehmen wird.

Im Kontext agentischer KI-Systeme kann Metakognition dabei helfen, verschiedene Herausforderungen zu bewältigen, etwa:
- Transparenz: Sicherstellen, dass KI-Systeme ihre Schlussfolgerungen und Entscheidungen erklären können.
- Schlussfolgern: Die Fähigkeit von KI-Systemen verbessern, Informationen zusammenzuführen und fundierte Entscheidungen zu treffen.
- Anpassung: KI-Systemen ermöglichen, sich auf neue Umgebungen und veränderte Bedingungen einzustellen.
- Wahrnehmung: Die Genauigkeit von KI-Systemen beim Erkennen und Interpretieren von Daten aus ihrer Umgebung verbessern.

### Was ist Metakognition?

Metakognition oder „Nachdenken über das Denken“ ist ein höherstufiger kognitiver Prozess, der Selbstwahrnehmung und Selbstregulierung der eigenen kognitiven Prozesse umfasst. Im Bereich der KI versetzt Metakognition Agenten in die Lage, ihre Strategien und Handlungen zu bewerten und anzupassen, wodurch sich ihre Fähigkeiten zur Problemlösung und Entscheidungsfindung verbessern. Wenn du Metakognition verstehst, kannst du KI-Agenten entwerfen, die nicht nur intelligenter, sondern auch anpassungsfähiger und effizienter sind. Bei echter Metakognition würde man sehen, wie die KI explizit über ihre eigenen Schlussfolgerungen nachdenkt.

Beispiel: „Ich habe günstigere Flüge priorisiert, weil … Vielleicht verpasse ich dadurch Direktflüge, also überprüfe ich das noch einmal.“
Festhalten, wie oder warum eine bestimmte Route ausgewählt wurde.
- Feststellen, dass Fehler gemacht wurden, weil man sich zu sehr auf die Nutzerpräferenzen vom letzten Mal verlassen hat, und deshalb die Entscheidungsstrategie ändern – nicht nur die endgültige Empfehlung.
- Muster erkennen, etwa: „Wenn ich sehe, dass der Nutzer ‚zu überlaufen‘ erwähnt, sollte ich nicht nur bestimmte Sehenswürdigkeiten entfernen, sondern auch darüber nachdenken, ob meine Methode zur Auswahl der ‚Top-Sehenswürdigkeiten‘ fehlerhaft ist, wenn ich sie immer nach Beliebtheit sortiere.“

### Bedeutung der Metakognition in KI-Agenten

Metakognition spielt aus mehreren Gründen eine entscheidende Rolle beim Entwurf von KI-Agenten:

![Bedeutung der Metakognition](../../../translated_images/de/importance-of-metacognition.b381afe9aae352f7.webp)

- Selbstreflexion: Agenten können ihre eigene Leistung bewerten und Verbesserungsmöglichkeiten erkennen.
- Anpassungsfähigkeit: Agenten können ihre Strategien auf Grundlage vergangener Erfahrungen und sich verändernder Umgebungen anpassen.
- Fehlerkorrektur: Agenten können Fehler selbstständig erkennen und korrigieren, was zu genaueren Ergebnissen führt.
- Ressourcenverwaltung: Agenten können den Einsatz von Ressourcen wie Zeit und Rechenleistung optimieren, indem sie ihre Handlungen planen und bewerten.

## Komponenten eines KI-Agenten

Bevor wir uns mit metakognitiven Prozessen befassen, ist es wichtig, die grundlegenden Komponenten eines KI-Agenten zu verstehen. Ein KI-Agent besteht typischerweise aus:

- Persona: Die Persönlichkeit und die Eigenschaften des Agenten, die bestimmen, wie er mit Nutzern interagiert.
- Tools: Die Fähigkeiten und Funktionen, die der Agent ausführen kann.
- Kompetenzen: Das Wissen und die Fachkenntnisse des Agenten.

Diese Komponenten arbeiten zusammen und bilden eine „Kompetenzeinheit“, die bestimmte Aufgaben ausführen kann.

**Beispiel**:
Betrachte einen Reiseagenten – einen Agentendienst, der nicht nur deinen Urlaub plant, sondern seine Route auch auf Grundlage von Echtzeitdaten und den Erfahrungen aus vergangenen Kundenreisen anpasst.

### Beispiel: Metakognition in einem Reiseagentendienst

Stell dir vor, du entwirfst einen KI-gestützten Reiseagentendienst. Dieser Agent, „Reiseagent“, unterstützt Nutzer bei der Planung ihres Urlaubs. Um Metakognition einzubeziehen, muss der Reiseagent seine Handlungen auf der Grundlage von Selbstwahrnehmung und vergangenen Erfahrungen bewerten und anpassen. So könnte Metakognition eine Rolle spielen:

#### Aktuelle Aufgabe

Die aktuelle Aufgabe besteht darin, einem Nutzer bei der Planung einer Reise nach Paris zu helfen.

#### Schritte zur Erledigung der Aufgabe

1. **Nutzerpräferenzen erfassen**: Frage den Nutzer nach seinen Reisedaten, seinem Budget, seinen Interessen (z. B. Museen, Küche, Shopping) und besonderen Anforderungen.
2. **Informationen abrufen**: Suche nach Flugoptionen, Unterkünften, Sehenswürdigkeiten und Restaurants, die den Präferenzen des Nutzers entsprechen.
3. **Empfehlungen erstellen**: Erstelle einen personalisierten Reiseplan mit Flugdaten, Hotelreservierungen und vorgeschlagenen Aktivitäten.
4. **Auf Grundlage des Feedbacks anpassen**: Bitte den Nutzer um Feedback zu den Empfehlungen und nimm die erforderlichen Anpassungen vor.

#### Erforderliche Ressourcen

- Zugriff auf Datenbanken für Flug- und Hotelbuchungen.
- Informationen zu Sehenswürdigkeiten und Restaurants in Paris.
- Feedbackdaten aus früheren Interaktionen mit Nutzern.

#### Erfahrung und Selbstreflexion

Der Reiseagent nutzt Metakognition, um seine Leistung zu bewerten und aus vergangenen Erfahrungen zu lernen. Zum Beispiel:

1. **Nutzerfeedback analysieren**: Der Reiseagent wertet das Nutzerfeedback aus, um festzustellen, welche Empfehlungen gut ankamen und welche nicht. Entsprechend passt er seine zukünftigen Vorschläge an.
2. **Anpassungsfähigkeit**: Wenn ein Nutzer zuvor erwähnt hat, dass er überfüllte Orte nicht mag, wird der Reiseagent künftig vermeiden, während der Hauptbesuchszeiten beliebte Touristenorte zu empfehlen.
3. **Fehlerkorrektur**: Wenn der Reiseagent bei einer früheren Buchung einen Fehler gemacht hat, etwa ein bereits ausgebuchtes Hotel vorgeschlagen hat, lernt er daraus und prüft die Verfügbarkeit vor zukünftigen Empfehlungen gründlicher.

#### Praktisches Entwicklerbeispiel

Hier ist ein vereinfachtes Beispiel dafür, wie der Code des Reiseagenten unter Einbeziehung von Metakognition aussehen könnte:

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
- **Anpassungsfähigkeit**: Agenten können ihre Strategien auf Grundlage von Feedback und sich ändernden Bedingungen anpassen.
- **Fehlerkorrektur**: Agenten können Fehler selbstständig erkennen und korrigieren.
- **Ressourcenverwaltung**: Agenten können den Ressourcenverbrauch, etwa von Zeit und Rechenleistung, optimieren.

Durch die Einbeziehung von Metakognition kann der Reiseagent personalisiertere und genauere Reiseempfehlungen geben und so das gesamte Nutzererlebnis verbessern.

---

## 2. Planung in Agenten

Planung ist ein entscheidender Bestandteil des Verhaltens von KI-Agenten. Sie umfasst das Festlegen der Schritte, die zum Erreichen eines Ziels erforderlich sind, unter Berücksichtigung des aktuellen Zustands, der Ressourcen und möglicher Hindernisse.

### Elemente der Planung

- **Aktuelle Aufgabe**: Die Aufgabe klar definieren.
- **Schritte zur Erledigung der Aufgabe**: Die Aufgabe in überschaubare Schritte unterteilen.
- **Erforderliche Ressourcen**: Benötigte Ressourcen ermitteln.
- **Erfahrung**: Vergangene Erfahrungen für die Planung nutzen.

**Beispiel**:
Hier sind die Schritte, die der Reiseagent ausführen muss, um einem Nutzer bei der effektiven Planung seiner Reise zu helfen:

### Schritte für den Reiseagenten

1. **Nutzerpräferenzen erfassen**
   - Bitte den Nutzer um Angaben zu seinen Reisedaten, seinem Budget, seinen Interessen und besonderen Anforderungen.
   - Beispiele: „Wann planen Sie zu reisen?“ „Wie hoch ist Ihr Budget?“ „Welche Aktivitäten machen Ihnen im Urlaub Spaß?“

2. **Informationen abrufen**
   - Suche nach passenden Reiseoptionen auf Grundlage der Nutzerpräferenzen.
   - **Flüge**: Suche nach verfügbaren Flügen innerhalb des Budgets des Nutzers und an seinen bevorzugten Reisedaten.
   - **Unterkünfte**: Suche nach Hotels oder Ferienunterkünften, die den Präferenzen des Nutzers bezüglich Lage, Preis und Ausstattung entsprechen.
   - **Sehenswürdigkeiten und Restaurants**: Ermittle beliebte Sehenswürdigkeiten, Aktivitäten und Speisemöglichkeiten, die den Interessen des Nutzers entsprechen.

3. **Empfehlungen erstellen**
   - Stelle aus den abgerufenen Informationen einen personalisierten Reiseplan zusammen.
   - Gib Einzelheiten zu Flugoptionen, Hotelreservierungen und vorgeschlagenen Aktivitäten an und passe die Empfehlungen dabei an die Präferenzen des Nutzers an.

4. **Reiseplan dem Nutzer vorlegen**
   - Teile dem Nutzer den vorgeschlagenen Reiseplan zur Durchsicht mit.
   - Beispiel: „Hier ist ein Vorschlag für Ihre Parisreise. Er enthält Flugdaten, Hotelbuchungen sowie eine Liste empfohlener Aktivitäten und Restaurants. Was halten Sie davon?“

5. **Feedback einholen**
   - Bitte den Nutzer um Feedback zum vorgeschlagenen Reiseplan.
   - Beispiele: „Gefallen Ihnen die Flugoptionen?“ „Ist das Hotel für Ihre Bedürfnisse geeignet?“ „Gibt es Aktivitäten, die Sie hinzufügen oder entfernen möchten?“

6. **Auf Grundlage des Feedbacks anpassen**
   - Passe den Reiseplan auf Grundlage des Feedbacks des Nutzers an.
   - Nimm die erforderlichen Änderungen an den Empfehlungen für Flüge, Unterkünfte und Aktivitäten vor, damit sie den Präferenzen des Nutzers besser entsprechen.

7. **Abschließende Bestätigung**
   - Lege dem Nutzer den aktualisierten Reiseplan zur endgültigen Bestätigung vor.
   - Beispiel: „Ich habe die Anpassungen auf Grundlage Ihres Feedbacks vorgenommen. Hier ist der aktualisierte Reiseplan. Sieht alles gut für Sie aus?“

8. **Reservierungen buchen und bestätigen**
   - Sobald der Nutzer den Reiseplan genehmigt hat, fahre mit der Buchung von Flügen, Unterkünften und allen vorab geplanten Aktivitäten fort.
   - Sende dem Nutzer die Buchungsbestätigungen.

9. **Laufende Unterstützung anbieten**
   - Stehe dem Nutzer vor und während der Reise für Änderungen oder zusätzliche Anfragen zur Verfügung.
   - Beispiel: „Wenn Sie während Ihrer Reise weitere Unterstützung benötigen, können Sie sich jederzeit gerne an mich wenden!“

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

Beginnen wir zunächst damit, den Unterschied zwischen einem RAG-Tool und dem vorab erfolgenden Laden von Kontext zu verstehen.

![RAG vs. Kontextladen](../../../translated_images/de/rag-vs-context.9eae588520c00921.webp)

### Retrieval-Augmented Generation (RAG)

RAG kombiniert ein Abrufsystem mit einem generativen Modell. Wird eine Anfrage gestellt, ruft das Abrufsystem relevante Dokumente oder Daten aus einer externen Quelle ab. Diese abgerufenen Informationen werden verwendet, um die Eingabe des generativen Modells zu ergänzen. Dadurch kann das Modell genauere und kontextuell relevantere Antworten erzeugen.

In einem RAG-System ruft der Agent relevante Informationen aus einer Wissensdatenbank ab und verwendet sie, um passende Antworten oder Aktionen zu generieren.

### Ansatz des korrigierenden RAG

Beim Ansatz des korrigierenden RAG geht es darum, RAG-Techniken zur Fehlerkorrektur und zur Verbesserung der Genauigkeit von KI-Agenten einzusetzen. Dazu gehören:

1. **Prompting-Technik**: Spezifische Prompts verwenden, um den Agenten beim Abruf relevanter Informationen anzuleiten.
2. **Tool**: Algorithmen und Mechanismen implementieren, die den Agenten in die Lage versetzen, die Relevanz der abgerufenen Informationen zu bewerten und genaue Antworten zu generieren.
3. **Bewertung**: Die Leistung des Agenten kontinuierlich bewerten und Anpassungen vornehmen, um seine Genauigkeit und Effizienz zu verbessern.

#### Beispiel: Korrigierendes RAG in einem Suchagenten

Betrachte einen Suchagenten, der Informationen aus dem Internet abruft, um Nutzeranfragen zu beantworten. Der Ansatz des korrigierenden RAG könnte Folgendes umfassen:

1. **Prompting-Technik**: Suchanfragen auf Grundlage der Eingabe des Nutzers formulieren.
2. **Tool**: Algorithmen der natürlichen Sprachverarbeitung und des maschinellen Lernens verwenden, um Suchergebnisse zu sortieren und zu filtern.
3. **Bewertung**: Nutzerfeedback analysieren, um Ungenauigkeiten in den abgerufenen Informationen zu erkennen und zu korrigieren.

### Korrigierendes RAG im Reiseagenten

Korrigierendes RAG (Retrieval-Augmented Generation) verbessert die Fähigkeit einer KI, Informationen abzurufen und zu generieren und dabei Ungenauigkeiten zu korrigieren. Sehen wir uns an, wie der Reiseagent den Ansatz des korrigierenden RAG nutzen kann, um genauere und relevantere Reiseempfehlungen zu geben.

Dazu gehören:

- **Prompting-Technik:** Spezifische Prompts verwenden, um den Agenten beim Abruf relevanter Informationen anzuleiten.
- **Tool:** Algorithmen und Mechanismen implementieren, die den Agenten in die Lage versetzen, die Relevanz der abgerufenen Informationen zu bewerten und genaue Antworten zu generieren.
- **Bewertung:** Die Leistung des Agenten kontinuierlich bewerten und Anpassungen vornehmen, um seine Genauigkeit und Effizienz zu verbessern.

#### Schritte zur Implementierung von korrigierendem RAG im Reiseagenten

1. **Erste Interaktion mit dem Nutzer**
   - Der Reiseagent erfasst zunächst die Präferenzen des Nutzers, etwa Reiseziel, Reisedaten, Budget und Interessen.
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
   - Der Reiseagent ruft auf Grundlage der Nutzerpräferenzen Informationen zu Flügen, Unterkünften, Sehenswürdigkeiten und Restaurants ab.
   - Beispiel:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **Erste Empfehlungen erstellen**
   - Der Reiseagent verwendet die abgerufenen Informationen, um einen personalisierten Reiseplan zu erstellen.
   - Beispiel:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **Feedback des Nutzers einholen**
   - Der Reiseagent bittet den Nutzer um Feedback zu den ersten Empfehlungen.
   - Beispiel:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **Prozess des korrigierenden RAG**
   - **Prompting-Technik**: Der Reiseagent formuliert auf Grundlage des Nutzerfeedbacks neue Suchanfragen.
     - Beispiel:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **Tool**: Der Reiseagent verwendet Algorithmen, um neue Suchergebnisse zu sortieren und zu filtern und dabei ihre Relevanz auf Grundlage des Nutzerfeedbacks stärker zu gewichten.
     - Beispiel:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **Bewertung**: Der Reiseagent bewertet kontinuierlich die Relevanz und Genauigkeit seiner Empfehlungen, indem er das Nutzerfeedback analysiert und die erforderlichen Anpassungen vornimmt.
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

Hier ist ein vereinfachtes Python-Codebeispiel, das den Ansatz des korrigierenden RAG im Reiseagenten umsetzt:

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

Beim Vorab-Kontextladen werden relevante Kontext- oder Hintergrundinformationen in das Modell geladen, bevor eine Abfrage verarbeitet wird. Das bedeutet, dass dem Modell diese Informationen von Anfang an zur Verfügung stehen. So kann es fundiertere Antworten generieren, ohne während des Vorgangs weitere Daten abrufen zu müssen.

Hier ist ein vereinfachtes Beispiel dafür, wie ein Vorab-Kontextladen für eine Reisebüroanwendung in Python aussehen könnte:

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

1. **Initialisierung (Methode `__init__`)**: Die Klasse `TravelAgent` lädt vorab ein Wörterbuch mit Informationen zu beliebten Reisezielen wie Paris, Tokio, New York und Sydney. Dieses Wörterbuch enthält Details wie das Land, die Währung, die Sprache und wichtige Sehenswürdigkeiten für jedes Reiseziel.

2. **Informationen abrufen (Methode `get_destination_info`)**: Wenn ein Benutzer eine Abfrage zu einem bestimmten Reiseziel stellt, ruft die Methode `get_destination_info` die relevanten Informationen aus dem vorab geladenen Kontextwörterbuch ab.

Durch das Vorabladen des Kontexts kann die Reisebüroanwendung schnell auf Benutzeranfragen reagieren, ohne diese Informationen in Echtzeit aus einer externen Quelle abrufen zu müssen. Dadurch wird die Anwendung effizienter und reaktionsschneller.

### Den Plan vor der Iteration mit einem Ziel initialisieren

Einen Plan mit einem Ziel zu initialisieren bedeutet, mit einem klaren Zweck oder angestrebten Ergebnis zu beginnen. Indem dieses Ziel von Anfang an festgelegt wird, kann das Modell es während des gesamten iterativen Prozesses als Leitprinzip nutzen. Dadurch wird sichergestellt, dass jede Iteration das gewünschte Ergebnis näherbringt und der Prozess effizienter und zielgerichteter wird.

Hier ist ein Beispiel dafür, wie man einen Reiseplan für ein Reisebüro in Python vor der Iteration mit einem Ziel initialisieren könnte:

### Szenario

Ein Reisebüro möchte für einen Kunden einen individuell zugeschnittenen Urlaub planen. Ziel ist es, einen Reiseplan zu erstellen, der die Zufriedenheit des Kunden auf Grundlage seiner Vorlieben und seines Budgets maximiert.

### Schritte

1. Vorlieben und Budget des Kunden festlegen.
2. Den anfänglichen Plan auf Grundlage dieser Vorlieben initialisieren.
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

#### Erläuterung des Codes

1. **Initialisierung (Methode `__init__`)**: Die Klasse `TravelAgent` wird mit einer Liste möglicher Reiseziele initialisiert, die jeweils Attribute wie Name, Kosten und Aktivitätstyp besitzen.

2. **Den Plan initialisieren (Methode `bootstrap_plan`)**: Diese Methode erstellt einen anfänglichen Reiseplan auf Grundlage der Vorlieben und des Budgets des Kunden. Sie durchläuft die Liste der Reiseziele und nimmt sie in den Plan auf, wenn sie den Vorlieben des Kunden entsprechen und in sein Budget passen.

3. **Vorlieben abgleichen (Methode `match_preferences`)**: Diese Methode prüft, ob ein Reiseziel den Vorlieben des Kunden entspricht.

4. **Den Plan iterieren (Methode `iterate_plan`)**: Diese Methode verfeinert den anfänglichen Plan, indem sie versucht, jedes Reiseziel im Plan durch eine passendere Alternative zu ersetzen. Dabei berücksichtigt sie die Vorlieben und Budgetbeschränkungen des Kunden.

5. **Kosten berechnen (Methode `calculate_cost`)**: Diese Methode berechnet die Gesamtkosten des aktuellen Plans, einschließlich eines möglichen neuen Reiseziels.

#### Anwendungsbeispiel

- **Anfänglicher Plan**: Das Reisebüro erstellt einen ersten Plan, der auf den Vorlieben des Kunden für Besichtigungen und einem Budget von $2000 basiert.
- **Verfeinerter Plan**: Das Reisebüro überarbeitet den Plan iterativ und optimiert ihn anhand der Vorlieben und des Budgets des Kunden.

Indem das Reisebüro den Plan mit einem klaren Ziel (z. B. der Maximierung der Kundenzufriedenheit) initialisiert und ihn anschließend iterativ verfeinert, kann es einen individuell zugeschnittenen und optimierten Reiseplan für den Kunden erstellen. So wird sichergestellt, dass der Reiseplan von Anfang an den Vorlieben und dem Budget des Kunden entspricht und mit jeder Iteration verbessert wird.

### LLMs für die Neusortierung und Bewertung nutzen

Große Sprachmodelle (LLMs) können für die Neusortierung und Bewertung eingesetzt werden, indem sie die Relevanz und Qualität abgerufener Dokumente oder generierter Antworten beurteilen. So funktioniert es:

**Abruf:** Beim ersten Abrufschritt wird auf Grundlage der Abfrage eine Reihe möglicher Dokumente oder Antworten abgerufen.

**Neusortierung:** Das LLM bewertet diese Kandidaten und sortiert sie anhand ihrer Relevanz und Qualität neu. So wird sichergestellt, dass die relevantesten und hochwertigsten Informationen zuerst angezeigt werden.

**Bewertung:** Das LLM weist jedem Kandidaten eine Punktzahl zu, die dessen Relevanz und Qualität widerspiegelt. So lässt sich die beste Antwort oder das beste Dokument für den Benutzer auswählen.

Durch den Einsatz von LLMs zur Neusortierung und Bewertung kann das System genauere und kontextuell relevantere Informationen bereitstellen und so die allgemeine Benutzererfahrung verbessern.

Hier ist ein Beispiel dafür, wie ein Reisebüro ein großes Sprachmodell (LLM) in Python nutzen könnte, um Reiseziele anhand der Vorlieben des Benutzers neu zu sortieren und zu bewerten:

#### Szenario – Reisen nach Vorlieben

Ein Reisebüro möchte einem Kunden die besten Reiseziele entsprechend dessen Vorlieben empfehlen. Das LLM hilft dabei, die Reiseziele neu zu sortieren und zu bewerten, damit die relevantesten Optionen angezeigt werden.

#### Schritte:

1. Die Vorlieben des Benutzers erfassen.
2. Eine Liste möglicher Reiseziele abrufen.
3. Das LLM verwenden, um die Reiseziele anhand der Vorlieben des Benutzers neu zu sortieren und zu bewerten.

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

#### Erläuterung des Codes – Preference Booker

1. **Initialisierung**: Die Klasse `TravelAgent` wird mit einer Liste möglicher Reiseziele initialisiert, die jeweils Attribute wie Name und Beschreibung besitzen.

2. **Empfehlungen abrufen (Methode `get_recommendations`)**: Diese Methode erstellt anhand der Vorlieben des Benutzers eine Eingabeaufforderung für den Azure OpenAI-Dienst und sendet eine HTTP-POST-Anfrage an die Azure-OpenAI-API, um neu sortierte und bewertete Reiseziele abzurufen.

3. **Eingabeaufforderung erstellen (Methode `generate_prompt`)**: Diese Methode erstellt eine Eingabeaufforderung für Azure OpenAI, die die Vorlieben des Benutzers und die Liste der Reiseziele enthält. Die Eingabeaufforderung weist das Modell an, die Reiseziele anhand der angegebenen Vorlieben neu zu sortieren und zu bewerten.

4. **API-Aufruf**: Die Bibliothek `requests` wird verwendet, um eine HTTP-POST-Anfrage an den Azure-OpenAI-API-Endpunkt zu senden. Die Antwort enthält die neu sortierten und bewerteten Reiseziele.

5. **Anwendungsbeispiel**: Das Reisebüro erfasst die Vorlieben des Benutzers (z. B. Interesse an Besichtigungen und vielfältiger Kultur) und nutzt den Azure OpenAI-Dienst, um neu sortierte und bewertete Empfehlungen für Reiseziele abzurufen.

Ersetzen Sie `your_azure_openai_api_key` durch Ihren tatsächlichen Azure-OpenAI-API-Schlüssel und `https://your-endpoint.com/...` durch die tatsächliche Endpunkt-URL Ihrer Azure-OpenAI-Bereitstellung.

Durch den Einsatz des LLM zur Neusortierung und Bewertung kann das Reisebüro Kunden individuellere und relevantere Reiseempfehlungen geben und so deren Gesamterlebnis verbessern.

### RAG: Eingabeaufforderungstechnik oder Tool

Retrieval-Augmented Generation (RAG) kann bei der Entwicklung von KI-Agenten sowohl eine Eingabeaufforderungstechnik als auch ein Tool sein. Wenn Sie den Unterschied zwischen beiden verstehen, können Sie RAG in Ihren Projekten effektiver einsetzen.

#### RAG als Eingabeaufforderungstechnik

**Was ist das?**

- Als Eingabeaufforderungstechnik umfasst RAG das Formulieren spezifischer Abfragen oder Eingabeaufforderungen, die den Abruf relevanter Informationen aus einem großen Korpus oder einer Datenbank steuern. Diese Informationen werden anschließend zum Generieren von Antworten oder Aktionen verwendet.

**Wie funktioniert es?**

1. **Eingabeaufforderungen formulieren**: Erstellen Sie gut strukturierte Eingabeaufforderungen oder Abfragen, die auf der jeweiligen Aufgabe oder der Eingabe des Benutzers basieren.
2. **Informationen abrufen**: Verwenden Sie die Eingabeaufforderungen, um in einer vorhandenen Wissensdatenbank oder einem Datensatz nach relevanten Daten zu suchen.
3. **Antwort generieren**: Kombinieren Sie die abgerufenen Informationen mit generativen KI-Modellen, um eine umfassende und schlüssige Antwort zu erstellen.

**Beispiel für ein Reisebüro**:

- Benutzereingabe: „Ich möchte Museen in Paris besuchen.“
- Eingabeaufforderung: „Finde die besten Museen in Paris.“
- Abgerufene Informationen: Details zum Louvre, Musée d'Orsay usw.
- Generierte Antwort: „Hier sind einige der besten Museen in Paris: Louvre, Musée d'Orsay und Centre Pompidou.“

#### RAG als Tool

**Was ist das?**

- Als Tool ist RAG ein integriertes System, das den Abruf- und Generierungsprozess automatisiert. Dadurch können Entwickler komplexe KI-Funktionen einfacher implementieren, ohne für jede Abfrage manuell Eingabeaufforderungen formulieren zu müssen.

**Wie funktioniert es?**

1. **Integration**: Integrieren Sie RAG in die Architektur des KI-Agenten, damit dieser Abruf- und Generierungsaufgaben automatisch erledigen kann.
2. **Automatisierung**: Das Tool verwaltet den gesamten Prozess, vom Empfang der Benutzereingabe bis zur Erstellung der endgültigen Antwort, ohne dass für jeden Schritt explizite Eingabeaufforderungen erforderlich sind.
3. **Effizienz**: Verbessert die Leistung des Agenten, indem der Abruf- und Generierungsprozess optimiert wird, sodass Antworten schneller und genauer erfolgen.

**Beispiel für ein Reisebüro**:

- Benutzereingabe: „Ich möchte Museen in Paris besuchen.“
- RAG-Tool: Ruft automatisch Informationen zu Museen ab und generiert eine Antwort.
- Generierte Antwort: „Hier sind einige der besten Museen in Paris: Louvre, Musée d'Orsay und Centre Pompidou.“

### Vergleich

| Aspekt                 | Eingabeaufforderungstechnik                                  | Tool                                                  |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **Manuell vs. automatisch**| Manuelle Formulierung von Eingabeaufforderungen für jede Abfrage. | Automatisierter Abruf- und Generierungsprozess.       |
| **Kontrolle**            | Bietet mehr Kontrolle über den Abrufprozess.             | Optimiert und automatisiert Abruf und Generierung.|
| **Flexibilität**        | Ermöglicht individuelle Eingabeaufforderungen je nach Bedarf.      | Effizienter bei umfangreichen Implementierungen.       |
| **Komplexität**         | Erfordert das Formulieren und Anpassen von Eingabeaufforderungen.                  | Lässt sich leichter in die Architektur eines KI-Agenten integrieren. |

### Praktische Beispiele

**Beispiel für eine Eingabeaufforderungstechnik:**

```python
def search_museums_in_paris():
    prompt = "Find top museums in Paris"
    search_results = search_web(prompt)
    return search_results

museums = search_museums_in_paris()
print("Top Museums in Paris:", museums)
```

**Tool-Beispiel:**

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

Die Bewertung der Relevanz ist ein entscheidender Aspekt der Leistung von KI-Agenten. Sie stellt sicher, dass die vom Agenten abgerufenen und generierten Informationen für den Benutzer geeignet, korrekt und nützlich sind. Sehen wir uns an, wie die Relevanz bei KI-Agenten bewertet werden kann, einschließlich praktischer Beispiele und Techniken.

#### Zentrale Konzepte zur Bewertung der Relevanz

1. **Kontextbewusstsein**:
   - Der Agent muss den Kontext der Benutzeranfrage verstehen, um relevante Informationen abzurufen und zu generieren.
   - Beispiel: Fragt ein Benutzer nach den „besten Restaurants in Paris“, sollte der Agent die Vorlieben des Benutzers berücksichtigen, etwa die Küche und das Budget.

2. **Genauigkeit**:
   - Die vom Agenten bereitgestellten Informationen sollten sachlich korrekt und aktuell sein.
   - Beispiel: Der Agent sollte derzeit geöffnete Restaurants mit guten Bewertungen empfehlen und keine veralteten oder geschlossenen Optionen.

3. **Benutzerabsicht**:
   - Der Agent sollte die Absicht des Benutzers hinter der Anfrage erschließen, um die relevantesten Informationen bereitzustellen.
   - Beispiel: Fragt ein Benutzer nach „günstigen Hotels“, sollte der Agent preiswerte Optionen bevorzugen.

4. **Feedbackschleife**:
   - Kontinuierliches Sammeln und Analysieren von Benutzerfeedback hilft dem Agenten, die Bewertung der Relevanz zu verfeinern.
   - Beispiel: Benutzerbewertungen und Feedback zu früheren Empfehlungen berücksichtigen, um zukünftige Antworten zu verbessern.

#### Praktische Techniken zur Bewertung der Relevanz

1. **Relevanzbewertung**:
   - Weisen Sie jedem abgerufenen Element eine Relevanzbewertung zu, je nachdem, wie gut es zur Anfrage und zu den Vorlieben des Benutzers passt.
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

2. **Filtern und Sortieren**:
   - Filtern Sie irrelevante Elemente heraus und sortieren Sie die übrigen anhand ihrer Relevanzbewertungen.
   - Beispiel:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **Verarbeitung natürlicher Sprache (NLP)**:
   - Verwenden Sie NLP-Techniken, um die Anfrage des Benutzers zu verstehen und relevante Informationen abzurufen.
   - Beispiel:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **Benutzerfeedback integrieren**:
   - Sammeln Sie Benutzerfeedback zu den bereitgestellten Empfehlungen und nutzen Sie es, um zukünftige Relevanzbewertungen anzupassen.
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

#### Beispiel: Relevanzbewertung in einem Reisebüro

Hier ist ein praktisches Beispiel dafür, wie Travel Agent die Relevanz von Reiseempfehlungen bewerten kann:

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

### Suche anhand der Absicht

Bei einer Suche anhand der Absicht wird der zugrunde liegende Zweck oder das Ziel einer Benutzeranfrage verstanden und interpretiert, um die relevantesten und nützlichsten Informationen abzurufen und zu generieren. Dieser Ansatz geht über den bloßen Abgleich von Schlüsselwörtern hinaus und konzentriert sich darauf, die tatsächlichen Bedürfnisse und den Kontext des Benutzers zu erfassen.

#### Zentrale Konzepte der Suche anhand der Absicht

1. **Benutzerabsicht verstehen**:
   - Die Benutzerabsicht lässt sich in drei Haupttypen einteilen: informativ, navigationsbezogen und transaktionsbezogen.
     - **Informative Absicht**: Der Benutzer sucht Informationen zu einem Thema (z. B. „Was sind die besten Museen in Paris?“).
     - **Navigationsbezogene Absicht**: Der Benutzer möchte zu einer bestimmten Website oder Seite gelangen (z. B. „Offizielle Website des Louvre“).
     - **Transaktionsbezogene Absicht**: Der Benutzer möchte eine Transaktion durchführen, etwa einen Flug buchen oder einen Kauf tätigen (z. B. „Einen Flug nach Paris buchen“).

2. **Kontextbewusstsein**:
   - Die Analyse des Kontexts der Benutzeranfrage hilft dabei, die Absicht genau zu erkennen. Dazu gehört, frühere Interaktionen, Benutzervorlieben und konkrete Details der aktuellen Anfrage zu berücksichtigen.

3. **Verarbeitung natürlicher Sprache (NLP)**:
   - NLP-Techniken dienen dazu, die natürlichsprachlichen Anfragen der Benutzer zu verstehen und zu interpretieren. Dazu gehören Aufgaben wie Entitätserkennung, Stimmungsanalyse und das Parsen von Abfragen.

4. **Personalisierung**:
   - Wenn Suchergebnisse anhand des Verlaufs, der Vorlieben und des Feedbacks des Benutzers personalisiert werden, erhöht sich die Relevanz der abgerufenen Informationen.

#### Praktisches Beispiel: Suche anhand der Absicht in Travel Agent

Betrachten wir Travel Agent als Beispiel dafür, wie eine Suche anhand der Absicht implementiert werden kann.

1. **Benutzerpräferenzen erfassen**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Benutzerabsicht verstehen**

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

4. **Ergebnisse suchen und personalisieren**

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

5. **Beispielverwendung**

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

Codegenerierende Agenten verwenden KI-Modelle, um Code zu schreiben und auszuführen, komplexe Probleme zu lösen und Aufgaben zu automatisieren.

### Codegenerierende Agenten

Codegenerierende Agenten verwenden generative KI-Modelle, um Code zu schreiben und auszuführen. Diese Agenten können komplexe Probleme lösen, Aufgaben automatisieren und wertvolle Erkenntnisse liefern, indem sie Code in verschiedenen Programmiersprachen generieren und ausführen.

#### Praktische Anwendungen

1. **Automatisierte Codegenerierung**: Codeausschnitte für bestimmte Aufgaben generieren, etwa Datenanalyse, Web-Scraping oder maschinelles Lernen.
2. **SQL als RAG**: SQL-Abfragen verwenden, um Daten aus Datenbanken abzurufen und zu bearbeiten.
3. **Problemlösung**: Code erstellen und ausführen, um bestimmte Probleme zu lösen, etwa Algorithmen zu optimieren oder Daten zu analysieren.

#### Beispiel: Codegenerierender Agent für Datenanalyse

Stell dir vor, du entwirfst einen codegenerierenden Agenten. So könnte er funktionieren:

1. **Aufgabe**: Einen Datensatz analysieren, um Trends und Muster zu erkennen.
2. **Schritte**:
   - Den Datensatz in ein Datenanalysewerkzeug laden.
   - SQL-Abfragen generieren, um die Daten zu filtern und zu aggregieren.
   - Die Abfragen ausführen und die Ergebnisse abrufen.
   - Die Ergebnisse verwenden, um Visualisierungen und Erkenntnisse zu generieren.
3. **Erforderliche Ressourcen**: Zugriff auf den Datensatz, Datenanalysewerkzeuge und SQL-Funktionen.
4. **Erfahrung**: Frühere Analyseergebnisse verwenden, um die Genauigkeit und Relevanz zukünftiger Analysen zu verbessern.

### Beispiel: Codegenerierender Agent für einen Reiseagenten

In diesem Beispiel entwerfen wir einen codegenerierenden Agenten namens Travel Agent, der Benutzern bei der Reiseplanung hilft, indem er Code generiert und ausführt. Dieser Agent kann Aufgaben wie das Abrufen von Reiseoptionen, das Filtern von Ergebnissen und das Zusammenstellen eines Reiseplans mithilfe generativer KI übernehmen.

#### Überblick über den codegenerierenden Agenten

1. **Benutzerpräferenzen erfassen**: Erfasst Benutzereingaben wie Reiseziel, Reisedaten, Budget und Interessen.
2. **Code zum Abrufen von Daten generieren**: Generiert Codeausschnitte, um Daten zu Flügen, Hotels und Sehenswürdigkeiten abzurufen.
3. **Generierten Code ausführen**: Führt den generierten Code aus, um Informationen in Echtzeit abzurufen.
4. **Reiseplan erstellen**: Fasst die abgerufenen Daten zu einem personalisierten Reiseplan zusammen.
5. **Anhand von Feedback anpassen**: Nimmt Feedback von Benutzern entgegen und generiert bei Bedarf den Code erneut, um die Ergebnisse zu verfeinern.

#### Schrittweise Implementierung

1. **Benutzerpräferenzen erfassen**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Code zum Abrufen von Daten generieren**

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

3. **Generierten Code ausführen**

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

4. **Reiseplan erstellen**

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

5. **Anhand von Feedback anpassen**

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

Die Abfragegenerierung kann tatsächlich verbessert werden, indem das Schema der Tabelle berücksichtigt und Umweltbewusstsein sowie Schlussfolgerungsfähigkeit genutzt werden.

Hier ein Beispiel dafür, wie das umgesetzt werden kann:

1. **Schema verstehen**: Das System versteht das Tabellenschema und nutzt diese Informationen als Grundlage für die Abfragegenerierung.
2. **Anhand von Feedback anpassen**: Das System passt die Benutzerpräferenzen anhand des Feedbacks an und schließt daraus, welche Felder im Schema aktualisiert werden müssen.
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

#### Erklärung – Buchung anhand von Feedback

1. **Schema-Bewusstsein**: Das Wörterbuch `schema` legt fest, wie Präferenzen anhand von Feedback angepasst werden sollen. Es umfasst Felder wie `favorites` und `avoid` mit den entsprechenden Anpassungen.
2. **Präferenzen anpassen (Methode `adjust_based_on_feedback`)**: Diese Methode passt Präferenzen anhand des Benutzerfeedbacks und des Schemas an.
3. **Umgebungsbasierte Anpassungen (Methode `adjust_based_on_environment`)**: Diese Methode passt die Anpassungen anhand des Schemas und des Feedbacks an.
4. **Abfragen generieren und ausführen**: Das System generiert Code, um anhand der angepassten Präferenzen aktualisierte Flug- und Hoteldaten abzurufen, und simuliert die Ausführung dieser Abfragen.
5. **Reiseplan erstellen**: Das System erstellt anhand der neuen Flug-, Hotel- und Sehenswürdigkeitsdaten einen aktualisierten Reiseplan.

Indem das System umgebungsbewusst gestaltet wird und Schlussfolgerungen auf Grundlage des Schemas zieht, kann es genauere und relevantere Abfragen generieren. Das führt zu besseren Reiseempfehlungen und einer stärker personalisierten Benutzererfahrung.

### SQL als Retrieval-Augmented-Generation-Technik (RAG) verwenden

SQL (Structured Query Language) ist ein leistungsstarkes Werkzeug für die Interaktion mit Datenbanken. Als Teil eines Retrieval-Augmented-Generation-Ansatzes (RAG) kann SQL relevante Daten aus Datenbanken abrufen, um Antworten oder Aktionen von KI-Agenten zu informieren und zu generieren. Sehen wir uns an, wie SQL im Kontext von Travel Agent als RAG-Technik verwendet werden kann.

#### Schlüsselkonzepte

1. **Datenbankinteraktion**:
   - SQL wird verwendet, um Datenbanken abzufragen, relevante Informationen abzurufen und Daten zu bearbeiten.
   - Beispiel: Flugdaten, Hotelinformationen und Sehenswürdigkeiten aus einer Reisedatenbank abrufen.

2. **Integration mit RAG**:
   - SQL-Abfragen werden auf Grundlage von Benutzereingaben und Präferenzen generiert.
   - Die abgerufenen Daten werden anschließend verwendet, um personalisierte Empfehlungen oder Aktionen zu generieren.

3. **Dynamische Abfragegenerierung**:
   - Der KI-Agent generiert dynamische SQL-Abfragen anhand des Kontexts und der Bedürfnisse der Benutzer.
   - Beispiel: SQL-Abfragen so anpassen, dass Ergebnisse anhand von Budget, Daten und Interessen gefiltert werden.

#### Anwendungen

- **Automatisierte Codegenerierung**: Codeausschnitte für bestimmte Aufgaben generieren.
- **SQL als RAG**: SQL-Abfragen verwenden, um Daten zu bearbeiten.
- **Problemlösung**: Code erstellen und ausführen, um Probleme zu lösen.

**Beispiel**:
Ein Datenanalyseagent:

1. **Aufgabe**: Einen Datensatz analysieren, um Trends zu erkennen.
2. **Schritte**:
   - Den Datensatz laden.
   - SQL-Abfragen generieren, um Daten zu filtern.
   - Abfragen ausführen und Ergebnisse abrufen.
   - Visualisierungen und Erkenntnisse generieren.
3. **Ressourcen**: Zugriff auf den Datensatz, SQL-Funktionen.
4. **Erfahrung**: Frühere Ergebnisse verwenden, um zukünftige Analysen zu verbessern.

#### Praktisches Beispiel: SQL in Travel Agent verwenden

1. **Benutzerpräferenzen erfassen**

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

4. **Empfehlungen generieren**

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

#### Beispiel-SQL-Abfragen

1. **Flugabfrage**

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. **Hotelabfrage**

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. **Sehenswürdigkeiten-Abfrage**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

Indem SQL als Teil der Retrieval-Augmented-Generation-Technik (RAG) genutzt wird, können KI-Agenten wie Travel Agent relevante Daten dynamisch abrufen und verwenden, um genaue und personalisierte Empfehlungen bereitzustellen.

### Beispiel für Metakognition

Um die Implementierung von Metakognition zu veranschaulichen, erstellen wir einen einfachen Agenten, der *über seinen Entscheidungsprozess nachdenkt*, während er ein Problem löst. In diesem Beispiel entwickeln wir ein System, in dem ein Agent versucht, die Wahl eines Hotels zu optimieren, dann aber seine eigenen Überlegungen bewertet und seine Strategie anpasst, wenn er Fehler macht oder suboptimale Entscheidungen trifft.

Wir simulieren dies anhand eines einfachen Beispiels, bei dem der Agent Hotels anhand einer Kombination aus Preis und Qualität auswählt, aber über seine Entscheidungen „reflektiert“ und sie entsprechend anpasst.

#### So wird Metakognition veranschaulicht:

1. **Erste Entscheidung**: Der Agent wählt das günstigste Hotel, ohne die Auswirkungen auf die Qualität zu berücksichtigen.
2. **Reflexion und Bewertung**: Nach der ersten Wahl prüft der Agent anhand des Benutzerfeedbacks, ob das Hotel eine „schlechte“ Wahl war. Stellt er fest, dass die Qualität des Hotels zu niedrig war, reflektiert er seine Überlegungen.
3. **Strategie anpassen**: Der Agent passt seine Strategie anhand seiner Reflexion an und wechselt von „günstigstes“ zu „höchste Qualität“. So verbessert er seinen Entscheidungsprozess in zukünftigen Durchläufen.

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
- seine früheren Entscheidungen und seinen Entscheidungsprozess zu bewerten.
- seine Strategie anhand dieser Reflexion anzupassen – also Metakognition in der Praxis.

Dies ist eine einfache Form der Metakognition, bei der das System in der Lage ist, seinen Schlussfolgerungsprozess anhand internen Feedbacks anzupassen.

### Fazit

Metakognition ist ein leistungsstarkes Werkzeug, das die Fähigkeiten von KI-Agenten erheblich verbessern kann. Durch die Einbindung metakognitiver Prozesse können Sie intelligentere, anpassungsfähigere und effizientere Agenten entwickeln. Nutzen Sie die zusätzlichen Ressourcen, um die faszinierende Welt der Metakognition in KI-Agenten weiter zu erkunden.

### Haben Sie weitere Fragen zum Metakognitions-Entwurfsmuster?

Treten Sie dem [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) bei, um andere Lernende kennenzulernen, an Sprechstunden teilzunehmen und Antworten auf Ihre Fragen zu KI-Agenten zu erhalten.

## Vorherige Lektion

[Multi-Agenten-Entwurfsmuster](../08-multi-agent/README.md)

## Nächste Lektion

[KI-Agenten in der Produktion](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->