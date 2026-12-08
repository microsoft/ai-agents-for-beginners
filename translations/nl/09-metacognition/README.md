[![Ontwerp van multi-agent-systemen](../../../translated_images/nl/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(Klik op de afbeelding hierboven om de video van deze les te bekijken)_
# Metacognitie in AI-agenten

## Inleiding

Het [Python-notebook](./code_samples/09-python-agent-framework.ipynb) wordt uitgevoerd in een Foundry-project met behulp van je aanmelding via de CLI. Volg de [cursusinstellingen](../00-course-setup/README.md#verify-your-setup); de API-sleutel die in een afzonderlijk voorbeeld hieronder wordt getoond, is niet vereist voor het notebook.

Welkom bij de les over metacognitie in AI-agenten! Dit hoofdstuk is bedoeld voor beginners die nieuwsgierig zijn naar hoe AI-agenten kunnen nadenken over hun eigen denkprocessen. Aan het einde van deze les begrijp je de belangrijkste concepten en beschik je over praktische voorbeelden om metacognitie toe te passen bij het ontwerpen van AI-agenten.

## Leerdoelen

Na het voltooien van deze les kun je:

1. De gevolgen van redeneerlussen in agentdefinities begrijpen.
2. Plannings- en evaluatietechnieken gebruiken om zelfcorrigerende agenten te ondersteunen.
3. Je eigen agenten maken die code kunnen aanpassen om taken uit te voeren.

## Inleiding tot metacognitie

Metacognitie verwijst naar cognitieve processen van een hogere orde waarbij je nadenkt over je eigen denken. Voor AI-agenten betekent dit dat ze hun acties kunnen evalueren en aanpassen op basis van zelfbewustzijn en ervaringen uit het verleden. Metacognitie, ofwel 'nadenken over het denken', is een belangrijk concept bij de ontwikkeling van agentische AI-systemen. Het houdt in dat AI-systemen zich bewust zijn van hun eigen interne processen en hun gedrag dienovereenkomstig kunnen observeren, reguleren en aanpassen. Net zoals wij dat doen wanneer we de sfeer aanvoelen of een probleem bekijken. Dit zelfbewustzijn kan AI-systemen helpen betere beslissingen te nemen, fouten te identificeren en hun prestaties in de loop der tijd te verbeteren — en sluit opnieuw aan bij de Turingtest en het debat over de vraag of AI de macht zal overnemen.

In de context van agentische AI-systemen kan metacognitie helpen bij verschillende uitdagingen, zoals:
- Transparantie: Ervoor zorgen dat AI-systemen hun redeneringen en beslissingen kunnen uitleggen.
- Redeneren: Het vermogen van AI-systemen vergroten om informatie samen te brengen en weloverwogen beslissingen te nemen.
- Aanpassing: AI-systemen in staat stellen zich aan te passen aan nieuwe omgevingen en veranderende omstandigheden.
- Perceptie: De nauwkeurigheid verbeteren waarmee AI-systemen gegevens uit hun omgeving herkennen en interpreteren.

### Wat is metacognitie?

Metacognitie, ofwel 'nadenken over het denken', is een cognitief proces van hogere orde waarbij zelfbewustzijn en zelfregulering van iemands cognitieve processen een rol spelen. Op het gebied van AI stelt metacognitie agenten in staat hun strategieën en acties te evalueren en aan te passen, wat leidt tot betere probleemoplossing en besluitvorming. Door metacognitie te begrijpen, kun je AI-agenten ontwerpen die niet alleen intelligenter, maar ook flexibeler en efficiënter zijn. Bij echte metacognitie zou je zien dat de AI expliciet nadenkt over haar eigen redeneringen.

Voorbeeld: “Ik gaf voorrang aan goedkopere vluchten omdat… Misschien mis ik rechtstreekse vluchten, dus laat ik het opnieuw controleren.”.
Bijhouden hoe of waarom een bepaalde route is gekozen.
- Opmerken dat er fouten zijn gemaakt doordat te veel werd vertrouwd op gebruikersvoorkeuren van de vorige keer, en daarom de besluitvormingsstrategie aanpassen in plaats van alleen de uiteindelijke aanbeveling.
- Patronen vaststellen, zoals: “Wanneer ik de gebruiker ‘te druk’ zie noemen, moet ik niet alleen bepaalde attracties verwijderen, maar ook erkennen dat mijn manier om ‘topattracties’ te kiezen gebrekkig is als ik ze altijd op populariteit rangschik.”

### Het belang van metacognitie in AI-agenten

Metacognitie speelt om verschillende redenen een cruciale rol bij het ontwerpen van AI-agenten:

![Het belang van metacognitie](../../../translated_images/nl/importance-of-metacognition.b381afe9aae352f7.webp)

- Zelfreflectie: Agenten kunnen hun eigen prestaties beoordelen en verbeterpunten vaststellen.
- Aanpassingsvermogen: Agenten kunnen hun strategieën wijzigen op basis van ervaringen uit het verleden en veranderende omgevingen.
- Foutcorrectie: Agenten kunnen fouten zelfstandig detecteren en corrigeren, wat leidt tot nauwkeurigere resultaten.
- Resourcemanagement: Agenten kunnen het gebruik van middelen, zoals tijd en rekenkracht, optimaliseren door hun acties te plannen en te evalueren.

## Onderdelen van een AI-agent

Voordat we ingaan op metacognitieve processen, is het belangrijk de basisonderdelen van een AI-agent te begrijpen. Een AI-agent bestaat doorgaans uit:

- Persona: De persoonlijkheid en kenmerken van de agent, die bepalen hoe deze met gebruikers communiceert.
- Hulpmiddelen: De mogelijkheden en functies die de agent kan uitvoeren.
- Vaardigheden: De kennis en expertise waarover de agent beschikt.

Deze onderdelen werken samen om een 'expertiseenheid' te vormen die specifieke taken kan uitvoeren.

**Voorbeeld**:
Neem een reisagent: een agentservice die niet alleen je vakantie plant, maar de route ook aanpast op basis van realtimegegevens en ervaringen met eerdere klantreizen.

### Voorbeeld: Metacognitie in een reisagentservice

Stel je voor dat je een door AI aangedreven reisagentservice ontwerpt. Deze agent, 'Travel Agent', helpt gebruikers bij het plannen van hun vakanties. Om metacognitie toe te passen, moet Travel Agent zijn acties evalueren en aanpassen op basis van zelfbewustzijn en ervaringen uit het verleden. Zo kan metacognitie een rol spelen:

#### Huidige taak

De huidige taak is een gebruiker helpen een reis naar Parijs te plannen.

#### Stappen om de taak uit te voeren

1. **Gebruikersvoorkeuren verzamelen**: Vraag de gebruiker naar de reisdatums, het budget, de interesses (bijv. musea, keuken, winkelen) en eventuele specifieke vereisten.
2. **Informatie ophalen**: Zoek naar vluchtopties, accommodaties, attracties en restaurants die bij de voorkeuren van de gebruiker passen.
3. **Aanbevelingen opstellen**: Geef een persoonlijk reisprogramma met vluchtgegevens, hotelreserveringen en voorgestelde activiteiten.
4. **Aanpassen op basis van feedback**: Vraag de gebruiker om feedback op de aanbevelingen en voer de nodige aanpassingen uit.

#### Benodigde middelen

- Toegang tot databases met vlucht- en hotelboekingen.
- Informatie over attracties en restaurants in Parijs.
- Feedbackgegevens van gebruikers uit eerdere interacties.

#### Ervaring en zelfreflectie

Travel Agent gebruikt metacognitie om zijn prestaties te evalueren en van ervaringen uit het verleden te leren. Bijvoorbeeld:

1. **Gebruikersfeedback analyseren**: Travel Agent bekijkt de feedback van gebruikers om te bepalen welke aanbevelingen goed werden ontvangen en welke niet. Vervolgens past de agent toekomstige suggesties hierop aan.
2. **Aanpassingsvermogen**: Als een gebruiker eerder heeft aangegeven drukke plekken niet prettig te vinden, zal Travel Agent in de toekomst populaire toeristische plekken tijdens piekuren vermijden.
3. **Foutcorrectie**: Als Travel Agent een fout heeft gemaakt bij een eerdere boeking, bijvoorbeeld door een hotel aan te bevelen dat volgeboekt was, leert de agent de beschikbaarheid grondiger te controleren voordat er aanbevelingen worden gedaan.

#### Praktisch ontwikkelaarsvoorbeeld

Zo zou vereenvoudigde code voor Travel Agent eruit kunnen zien wanneer metacognitie wordt toegepast:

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

#### Waarom metacognitie belangrijk is

- **Zelfreflectie**: Agenten kunnen hun prestaties analyseren en verbeterpunten vaststellen.
- **Aanpassingsvermogen**: Agenten kunnen strategieën aanpassen op basis van feedback en veranderende omstandigheden.
- **Foutcorrectie**: Agenten kunnen zelfstandig fouten detecteren en corrigeren.
- **Resourcemanagement**: Agenten kunnen het gebruik van middelen, zoals tijd en rekenkracht, optimaliseren.

Door metacognitie toe te passen, kan Travel Agent meer gepersonaliseerde en nauwkeurige re aanbevelingen doen, waardoor de algehele gebruikerservaring verbetert.

---

## 2. Plannen in agenten

Planning is een cruciaal onderdeel van het gedrag van AI-agenten. Het houdt in dat de stappen worden uitgestippeld die nodig zijn om een doel te bereiken, rekening houdend met de huidige situatie, middelen en mogelijke obstakels.

### Elementen van planning

- **Huidige taak**: Definieer de taak duidelijk.
- **Stappen om de taak uit te voeren**: Verdeel de taak in behapbare stappen.
- **Benodigde middelen**: Bepaal welke middelen nodig zijn.
- **Ervaring**: Gebruik ervaringen uit het verleden als leidraad voor de planning.

**Voorbeeld**:
Dit zijn de stappen die Travel Agent moet nemen om een gebruiker effectief te helpen bij het plannen van een reis:

### Stappen voor Travel Agent

1. **Gebruikersvoorkeuren verzamelen**
   - Vraag de gebruiker naar de reisdatums, het budget, de interesses en eventuele specifieke vereisten.
   - Voorbeelden: "Wanneer ben je van plan te reizen?" "Wat is je budget?" "Welke activiteiten vind je leuk tijdens je vakantie?"

2. **Informatie ophalen**
   - Zoek naar relevante reisopties op basis van de voorkeuren van de gebruiker.
   - **Vluchten**: Zoek naar beschikbare vluchten binnen het budget van de gebruiker en op de gewenste reisdatums.
   - **Accommodaties**: Zoek hotels of huurwoningen die passen bij de voorkeuren van de gebruiker voor locatie, prijs en voorzieningen.
   - **Attracties en restaurants**: Breng populaire attracties, activiteiten en eetgelegenheden in kaart die aansluiten bij de interesses van de gebruiker.

3. **Aanbevelingen opstellen**
   - Stel op basis van de opgehaalde informatie een persoonlijk reisprogramma samen.
   - Geef details zoals vluchtopties, hotelreserveringen en voorgestelde activiteiten, en stem de aanbevelingen af op de voorkeuren van de gebruiker.

4. **Reisprogramma aan de gebruiker presenteren**
   - Deel het voorgestelde reisprogramma met de gebruiker, zodat deze het kan bekijken.
   - Voorbeeld: "Hier is een voorgesteld reisprogramma voor je reis naar Parijs. Het bevat vluchtgegevens, hotelboekingen en een lijst met aanbevolen activiteiten en restaurants. Laat me weten wat je ervan vindt!"

5. **Feedback verzamelen**
   - Vraag de gebruiker om feedback op het voorgestelde reisprogramma.
   - Voorbeelden: "Bevallen de vluchtopties je?" "Is het hotel geschikt voor je behoeften?" "Zijn er activiteiten die je wilt toevoegen of verwijderen?"

6. **Aanpassen op basis van feedback**
   - Pas het reisprogramma aan op basis van de feedback van de gebruiker.
   - Voer de nodige wijzigingen door in de aanbevelingen voor vluchten, accommodaties en activiteiten, zodat deze beter aansluiten bij de voorkeuren van de gebruiker.

7. **Definitieve bevestiging**
   - Presenteer het bijgewerkte reisprogramma aan de gebruiker ter definitieve bevestiging.
   - Voorbeeld: "Ik heb de aanpassingen op basis van je feedback doorgevoerd. Hier is het bijgewerkte reisprogramma. Ziet alles er goed uit?"

8. **Reserveringen boeken en bevestigen**
   - Zodra de gebruiker het reisprogramma goedkeurt, boek je de vluchten, accommodaties en eventuele vooraf geplande activiteiten.
   - Stuur de bevestigingsgegevens naar de gebruiker.

9. **Doorlopende ondersteuning bieden**
   - Blijf beschikbaar om de gebruiker te helpen met wijzigingen of aanvullende verzoeken, vóór en tijdens de reis.
   - Voorbeeld: "Als je tijdens je reis nog hulp nodig hebt, kun je altijd contact met me opnemen!"

### Voorbeeld van een interactie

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

## 3. Correctief RAG-systeem

Laten we eerst beginnen met het verschil tussen een RAG-hulpmiddel en het vooraf laden van context.

![RAG versus context laden](../../../translated_images/nl/rag-vs-context.9eae588520c00921.webp)

### Retrieval-Augmented Generation (RAG)

RAG combineert een ophaalsysteem met een generatief model. Wanneer een vraag wordt gesteld, haalt het ophaalsysteem relevante documenten of gegevens op uit een externe bron. Deze opgehaalde informatie wordt vervolgens gebruikt om de invoer voor het generatieve model aan te vullen. Dit helpt het model nauwkeurigere en contextueel relevantere antwoorden te genereren.

In een RAG-systeem haalt de agent relevante informatie op uit een kennisbank en gebruikt deze om passende antwoorden of acties te genereren.

### Correctieve RAG-aanpak

De Corrective RAG-aanpak is gericht op het gebruik van RAG-technieken om fouten te corrigeren en de nauwkeurigheid van AI-agenten te verbeteren. Dit omvat:

1. **Prompttechniek**: Specifieke prompts gebruiken om de agent te begeleiden bij het ophalen van relevante informatie.
2. **Hulpmiddel**: Algoritmen en mechanismen implementeren waarmee de agent de relevantie van de opgehaalde informatie kan beoordelen en nauwkeurige antwoorden kan genereren.
3. **Evaluatie**: De prestaties van de agent voortdurend beoordelen en aanpassingen doorvoeren om de nauwkeurigheid en efficiëntie te verbeteren.

#### Voorbeeld: Corrective RAG in een zoekagent

Denk aan een zoekagent die informatie van het web ophaalt om vragen van gebruikers te beantwoorden. De Corrective RAG-aanpak kan bestaan uit:

1. **Prompttechniek**: Zoekopdrachten formuleren op basis van de invoer van de gebruiker.
2. **Hulpmiddel**: Algoritmen voor natuurlijke taalverwerking en machine learning gebruiken om zoekresultaten te rangschikken en te filteren.
3. **Evaluatie**: Feedback van gebruikers analyseren om onnauwkeurigheden in de opgehaalde informatie te identificeren en te corrigeren.

### Corrective RAG in Travel Agent

Corrective RAG (Retrieval-Augmented Generation) verbetert het vermogen van AI om informatie op te halen en te genereren, en tegelijkertijd eventuele onnauwkeurigheden te corrigeren. Laten we bekijken hoe Travel Agent de Corrective RAG-aanpak kan gebruiken om nauwkeurigere en relevantere reisaanbevelingen te doen.

Dit omvat:

- **Prompttechniek:** Specifieke prompts gebruiken om de agent te begeleiden bij het ophalen van relevante informatie.
- **Hulpmiddel:** Algoritmen en mechanismen implementeren waarmee de agent de relevantie van de opgehaalde informatie kan beoordelen en nauwkeurige antwoorden kan genereren.
- **Evaluatie:** De prestaties van de agent voortdurend beoordelen en aanpassingen doorvoeren om de nauwkeurigheid en efficiëntie te verbeteren.

#### Stappen voor het implementeren van Corrective RAG in Travel Agent

1. **Eerste interactie met de gebruiker**
   - Travel Agent verzamelt de eerste voorkeuren van de gebruiker, zoals bestemming, reisdatums, budget en interesses.
   - Voorbeeld:

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. **Informatie ophalen**
   - Travel Agent haalt informatie op over vluchten, accommodaties, attracties en restaurants op basis van de voorkeuren van de gebruiker.
   - Voorbeeld:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **Eerste aanbevelingen genereren**
   - Travel Agent gebruikt de opgehaalde informatie om een persoonlijk reisprogramma samen te stellen.
   - Voorbeeld:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **Feedback van de gebruiker verzamelen**
   - Travel Agent vraagt de gebruiker om feedback op de eerste aanbevelingen.
   - Voorbeeld:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **Corrective RAG-proces**
   - **Prompttechniek**: Travel Agent formuleert nieuwe zoekopdrachten op basis van feedback van de gebruiker.
     - Voorbeeld:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **Hulpmiddel**: Travel Agent gebruikt algoritmen om nieuwe zoekresultaten te rangschikken en te filteren, waarbij de nadruk ligt op relevantie op basis van feedback van de gebruiker.
     - Voorbeeld:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **Evaluatie**: Travel Agent beoordeelt voortdurend de relevantie en nauwkeurigheid van de aanbevelingen door feedback van gebruikers te analyseren en de nodige aanpassingen door te voeren.
     - Voorbeeld:

       ```python
       def adjust_preferences(preferences, feedback):
           if "liked" in feedback:
               preferences["favorites"] = feedback["liked"]
           if "disliked" in feedback:
               preferences["avoid"] = feedback["disliked"]
           return preferences

       preferences = adjust_preferences(preferences, feedback)
       ```

#### Praktisch voorbeeld

Hier is een vereenvoudigd Python-codevoorbeeld waarin de Corrective RAG-aanpak wordt toegepast in Travel Agent:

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

### Context vooraf laden

Bij het vooraf laden van context wordt relevante context of achtergrondinformatie in het model geladen voordat een query wordt verwerkt. Dit betekent dat het model vanaf het begin toegang heeft tot deze informatie, zodat het beter geïnformeerde antwoorden kan genereren zonder tijdens het proces aanvullende gegevens te hoeven ophalen.

Hier volgt een vereenvoudigd voorbeeld van hoe het vooraf laden van context eruit zou kunnen zien voor een reisagenttoepassing in Python:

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

#### Uitleg

1. **Initialisatie (methode `__init__`)**: De klasse `TravelAgent` laadt vooraf een woordenboek met informatie over populaire bestemmingen zoals Parijs, Tokio, New York en Sydney. Dit woordenboek bevat gegevens zoals het land, de valuta, de taal en de belangrijkste bezienswaardigheden voor elke bestemming.

2. **Informatie ophalen (methode `get_destination_info`)**: Wanneer een gebruiker een query indient over een specifieke bestemming, haalt de methode `get_destination_info` de relevante informatie op uit het vooraf geladen contextwoordenboek.

Door de context vooraf te laden, kan de reisagenttoepassing snel reageren op gebruikersvragen zonder deze informatie in realtime uit een externe bron te hoeven ophalen. Hierdoor wordt de toepassing efficiënter en responsiever.

### Het plan opzetten met een doel voordat je gaat itereren

Een plan opzetten met een doel houdt in dat je begint met een duidelijk doel of gewenst resultaat voor ogen. Door dit doel vooraf vast te stellen, kan het model het gedurende het iteratieve proces als leidraad gebruiken. Zo wordt ervoor gezorgd dat elke iteratie dichter bij het gewenste resultaat komt, waardoor het proces efficiënter en doelgerichter verloopt.

Hier volgt een voorbeeld van hoe je voor een reisagent in Python een reisplan met een doel kunt opzetten voordat je gaat itereren:

### Scenario

Een reisagent wil een vakantie op maat plannen voor een klant. Het doel is een reisprogramma samen te stellen dat de tevredenheid van de klant maximaliseert, rekening houdend met diens voorkeuren en budget.

### Stappen

1. Bepaal de voorkeuren en het budget van de klant.
2. Zet het eerste plan op aan de hand van deze voorkeuren.
3. Itereer om het plan te verfijnen en te optimaliseren voor de tevredenheid van de klant.

#### Python-code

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

#### Uitleg bij de code

1. **Initialisatie (methode `__init__`)**: De klasse `TravelAgent` wordt geïnitialiseerd met een lijst van mogelijke bestemmingen, die elk kenmerken hebben zoals naam, kosten en soort activiteit.

2. **Het plan opzetten (methode `bootstrap_plan`)**: Deze methode maakt een eerste reisplan op basis van de voorkeuren en het budget van de klant. De methode doorloopt de lijst met bestemmingen en voegt bestemmingen aan het plan toe als ze overeenkomen met de voorkeuren van de klant en binnen het budget passen.

3. **Voorkeuren vergelijken (methode `match_preferences`)**: Deze methode controleert of een bestemming overeenkomt met de voorkeuren van de klant.

4. **Het plan itereren (methode `iterate_plan`)**: Deze methode verfijnt het eerste plan door te proberen elke bestemming in het plan te vervangen door een betere overeenkomst, rekening houdend met de voorkeuren en budgetbeperkingen van de klant.

5. **Kosten berekenen (methode `calculate_cost`)**: Deze methode berekent de totale kosten van het huidige plan, inclusief een mogelijke nieuwe bestemming.

#### Voorbeeldgebruik

- **Eerste plan**: De reisagent maakt een eerste plan op basis van de voorkeur van de klant voor bezienswaardigheden en een budget van $2000.
- **Verfijnd plan**: De reisagent itereert het plan en optimaliseert het op basis van de voorkeuren en het budget van de klant.

Door het plan op te zetten met een duidelijk doel (bijvoorbeeld de tevredenheid van de klant maximaliseren) en het plan vervolgens te verfijnen door te itereren, kan de reisagent een reisprogramma op maat samenstellen dat optimaal aansluit op de wensen van de klant. Deze aanpak zorgt ervoor dat het reisplan vanaf het begin overeenkomt met de voorkeuren en het budget van de klant en bij elke iteratie wordt verbeterd.

### LLM's inzetten voor herschikking en scoring

Grote taalmodellen (LLM's) kunnen worden gebruikt voor herschikking en scoring door de relevantie en kwaliteit van opgehaalde documenten of gegenereerde antwoorden te beoordelen. Zo werkt het:

**Ophalen:** Bij de eerste ophaalstap wordt op basis van de query een reeks kandidaatdocumenten of -antwoorden opgehaald.

**Herschikking:** Het LLM beoordeelt deze kandidaten en herschikt ze op basis van hun relevantie en kwaliteit. Zo wordt ervoor gezorgd dat de meest relevante informatie van hoge kwaliteit als eerste wordt gepresenteerd.

**Scoring:** Het LLM kent elke kandidaat een score toe die de relevantie en kwaliteit weergeeft. Dit helpt bij het selecteren van het beste antwoord of document voor de gebruiker.

Door LLM's in te zetten voor herschikking en scoring kan het systeem nauwkeurigere en contextueel relevantere informatie bieden, wat de algehele gebruikerservaring verbetert.

Hier volgt een voorbeeld van hoe een reisagent in Python een groot taalmodel (LLM) kan gebruiken om reisbestemmingen op basis van gebruikersvoorkeuren opnieuw te rangschikken en te scoren:

#### Scenario - Reizen op basis van voorkeuren

Een reisagent wil een klant op basis van diens voorkeuren de beste reisbestemmingen aanbevelen. Het LLM helpt de bestemmingen opnieuw te rangschikken en te scoren, zodat de meest relevante opties worden gepresenteerd.

#### Stappen:

1. Verzamel de voorkeuren van de gebruiker.
2. Haal een lijst met mogelijke reisbestemmingen op.
3. Gebruik het LLM om de bestemmingen opnieuw te rangschikken en te scoren op basis van de voorkeuren van de gebruiker.

Zo kun je het vorige voorbeeld aanpassen om Azure OpenAI Services te gebruiken:

#### Vereisten

1. Je moet een Azure-abonnement hebben.
2. Maak een Azure OpenAI-resource aan en verkrijg je API-sleutel.

#### Voorbeeld van Python-code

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

#### Uitleg bij de code - Voorkeurskiezer

1. **Initialisatie**: De klasse `TravelAgent` wordt geïnitialiseerd met een lijst van mogelijke reisbestemmingen, die elk kenmerken hebben zoals naam en beschrijving.

2. **Aanbevelingen ophalen (methode `get_recommendations`)**: Deze methode genereert op basis van de voorkeuren van de gebruiker een prompt voor de Azure OpenAI-service en doet een HTTP POST-verzoek aan de Azure OpenAI API om opnieuw gerangschikte en gescoorde bestemmingen op te halen.

3. **Prompt genereren (methode `generate_prompt`)**: Deze methode stelt een prompt samen voor Azure OpenAI, met daarin de voorkeuren van de gebruiker en de lijst met bestemmingen. De prompt geeft het model de opdracht om de bestemmingen opnieuw te rangschikken en te scoren op basis van de opgegeven voorkeuren.

4. **API-aanroep**: De bibliotheek `requests` wordt gebruikt om een HTTP POST-verzoek te doen aan het Azure OpenAI API-eindpunt. Het antwoord bevat de opnieuw gerangschikte en gescoorde bestemmingen.

5. **Voorbeeldgebruik**: De reisagent verzamelt de voorkeuren van de gebruiker (bijvoorbeeld interesse in bezienswaardigheden en diverse culturen) en gebruikt de Azure OpenAI-service om opnieuw gerangschikte en gescoorde aanbevelingen voor reisbestemmingen op te halen.

Vervang `your_azure_openai_api_key` door je daadwerkelijke Azure OpenAI API-sleutel en `https://your-endpoint.com/...` door de daadwerkelijke eindpunt-URL van je Azure OpenAI-implementatie.

Door het LLM in te zetten voor herschikking en scoring kan de reisagent klanten meer gepersonaliseerde en relevante reisaanbevelingen geven, wat hun algehele ervaring verbetert.

### RAG: promptingtechniek versus hulpmiddel

Retrieval-Augmented Generation (RAG) kan bij de ontwikkeling van AI-agenten zowel een promptingtechniek als een hulpmiddel zijn. Als je het verschil tussen deze twee begrijpt, kun je RAG effectiever inzetten in je projecten.

#### RAG als promptingtechniek

**Wat is het?**

- Als promptingtechniek houdt RAG in dat specifieke queries of prompts worden geformuleerd om het ophalen van relevante informatie uit een omvangrijk corpus of een database aan te sturen. Deze informatie wordt vervolgens gebruikt om antwoorden of acties te genereren.

**Hoe werkt het:**

1. **Prompts formuleren**: Maak goed gestructureerde prompts of queries op basis van de taak of de invoer van de gebruiker.
2. **Informatie ophalen**: Gebruik de prompts om relevante gegevens te zoeken in een bestaande kennisbank of dataset.
3. **Antwoord genereren**: Combineer de opgehaalde informatie met generatieve AI-modellen om een volledig en samenhangend antwoord te produceren.

**Voorbeeld bij een reisagent**:

- Invoer van de gebruiker: "Ik wil musea in Parijs bezoeken."
- Prompt: "Zoek de beste musea in Parijs."
- Opgehaalde informatie: Gegevens over het Louvre, Musée d'Orsay enzovoort.
- Gegenereerd antwoord: "Hier zijn enkele van de beste musea in Parijs: het Louvre, Musée d'Orsay en Centre Pompidou."

#### RAG als hulpmiddel

**Wat is het?**

- Als hulpmiddel is RAG een geïntegreerd systeem dat het ophaal- en generatieproces automatiseert, zodat ontwikkelaars complexe AI-functionaliteit eenvoudiger kunnen implementeren zonder voor elke query handmatig prompts te hoeven opstellen.

**Hoe werkt het:**

1. **Integratie**: Integreer RAG in de architectuur van de AI-agent, zodat deze de ophaal- en generatietaken automatisch kan uitvoeren.
2. **Automatisering**: Het hulpmiddel beheert het volledige proces, van het ontvangen van gebruikersinvoer tot het genereren van het uiteindelijke antwoord, zonder dat voor elke stap expliciete prompts nodig zijn.
3. **Efficiëntie**: Verbetert de prestaties van de agent door het ophaal- en generatieproces te stroomlijnen, zodat sneller en nauwkeuriger kan worden gereageerd.

**Voorbeeld bij een reisagent**:

- Invoer van de gebruiker: "Ik wil musea in Parijs bezoeken."
- RAG-hulpmiddel: Haalt automatisch informatie over musea op en genereert een antwoord.
- Gegenereerd antwoord: "Hier zijn enkele van de beste musea in Parijs: het Louvre, Musée d'Orsay en Centre Pompidou."

### Vergelijking

| Aspect                 | Promptingtechniek                                           | Hulpmiddel                                           |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **Handmatig versus automatisch**| Prompts handmatig formuleren voor elke query.               | Geautomatiseerd ophaal- en generatieproces.       |
| **Controle**            | Biedt meer controle over het ophaalproces.             | Stroomlijnt en automatiseert het ophalen en genereren.|
| **Flexibiliteit**        | Maakt aangepaste prompts mogelijk op basis van specifieke behoeften.      | Efficiënter voor grootschalige implementaties.       |
| **Complexiteit**         | Vereist het opstellen en aanpassen van prompts.                  | Eenvoudiger te integreren in de architectuur van een AI-agent. |

### Praktische voorbeelden

**Voorbeeld van een promptingtechniek:**

```python
def search_museums_in_paris():
    prompt = "Find top museums in Paris"
    search_results = search_web(prompt)
    return search_results

museums = search_museums_in_paris()
print("Top Museums in Paris:", museums)
```

**Voorbeeld van een hulpmiddel:**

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

### Relevantie beoordelen

Het beoordelen van relevantie is een cruciaal aspect van de prestaties van AI-agenten. Het zorgt ervoor dat de informatie die de agent ophaalt en genereert, geschikt, nauwkeurig en nuttig is voor de gebruiker. Laten we bekijken hoe je de relevantie van AI-agenten kunt beoordelen, met praktische voorbeelden en technieken.

#### Belangrijke concepten voor het beoordelen van relevantie

1. **Contextbewustzijn**:
   - De agent moet de context van de query van de gebruiker begrijpen om relevante informatie op te halen en te genereren.
   - Voorbeeld: Als een gebruiker vraagt naar "de beste restaurants in Parijs", moet de agent rekening houden met de voorkeuren van de gebruiker, zoals het soort keuken en het budget.

2. **Nauwkeurigheid**:
   - De informatie die de agent verstrekt, moet feitelijk juist en actueel zijn.
   - Voorbeeld: Restaurants aanbevelen die momenteel open zijn en goede beoordelingen hebben, in plaats van verouderde of gesloten opties.

3. **Gebruikersintentie**:
   - De agent moet de intentie achter de query van de gebruiker afleiden om de meest relevante informatie te verstrekken.
   - Voorbeeld: Als een gebruiker vraagt naar "budgetvriendelijke hotels", moet de agent betaalbare opties voorrang geven.

4. **Feedbacklus**:
   - Door voortdurend feedback van gebruikers te verzamelen en te analyseren, kan de agent het proces voor het beoordelen van relevantie verfijnen.
   - Voorbeeld: Beoordelingen en feedback van gebruikers over eerdere aanbevelingen meenemen om toekomstige antwoorden te verbeteren.

#### Praktische technieken om relevantie te beoordelen

1. **Relevantie scoren**:
   - Ken elk opgehaald item een relevantiescore toe op basis van de mate waarin het overeenkomt met de query en voorkeuren van de gebruiker.
   - Voorbeeld:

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

2. **Filteren en rangschikken**:
   - Filter irrelevante items eruit en rangschik de overgebleven items op basis van hun relevantiescores.
   - Voorbeeld:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **Natuurlijke taalverwerking (NLP)**:
   - Gebruik NLP-technieken om de query van de gebruiker te begrijpen en relevante informatie op te halen.
   - Voorbeeld:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **Gebruikersfeedback integreren**:
   - Verzamel feedback van gebruikers over de verstrekte aanbevelingen en gebruik die om toekomstige relevantiebeoordelingen aan te passen.
   - Voorbeeld:

     ```python
     def adjust_based_on_feedback(feedback, items):
         for item in items:
             if item['name'] in feedback['liked']:
                 item['relevance'] += 1
             if item['name'] in feedback['disliked']:
                 item['relevance'] -= 1
         return items
     ```

#### Voorbeeld: relevantie beoordelen bij een reisagent

Hier volgt een praktisch voorbeeld van hoe een reisagent de relevantie van reisaanbevelingen kan beoordelen:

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

### Zoeken op basis van intentie

Zoeken op basis van intentie houdt in dat je het onderliggende doel achter een query van een gebruiker begrijpt en interpreteert, zodat je de meest relevante en nuttige informatie kunt ophalen en genereren. Deze aanpak gaat verder dan het simpelweg matchen van trefwoorden en richt zich op het begrijpen van de werkelijke behoeften en context van de gebruiker.

#### Belangrijke concepten bij zoeken op basis van intentie

1. **Gebruikersintentie begrijpen**:
   - Gebruikersintentie kan worden onderverdeeld in drie hoofdtypen: informatief, navigerend en transactioneel.
     - **Informatieve intentie**: De gebruiker zoekt informatie over een onderwerp (bijvoorbeeld: "Wat zijn de beste musea in Parijs?").
     - **Navigerende intentie**: De gebruiker wil naar een specifieke website of pagina gaan (bijvoorbeeld: "Officiële website van het Louvre").
     - **Transactionele intentie**: De gebruiker wil een transactie uitvoeren, zoals een vlucht boeken of een aankoop doen (bijvoorbeeld: "Boek een vlucht naar Parijs").

2. **Contextbewustzijn**:
   - Door de context van de query van de gebruiker te analyseren, kan diens intentie nauwkeurig worden vastgesteld. Hierbij wordt rekening gehouden met eerdere interacties, gebruikersvoorkeuren en de specifieke details van de huidige query.

3. **Natuurlijke taalverwerking (NLP)**:
   - NLP-technieken worden gebruikt om de natuurlijke taalqueries van gebruikers te begrijpen en te interpreteren. Hierbij gaat het onder andere om entiteitsherkenning, sentimentanalyse en het ontleden van queries.

4. **Personalisatie**:
   - Door zoekresultaten te personaliseren op basis van de geschiedenis, voorkeuren en feedback van de gebruiker, wordt de relevantie van de opgehaalde informatie vergroot.

#### Praktisch voorbeeld: zoeken op basis van intentie bij een reisagent

Laten we reisagenten als voorbeeld nemen en bekijken hoe zoeken op basis van intentie kan worden geïmplementeerd.

1. **Gebruikersvoorkeuren verzamelen**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **De intentie van de gebruiker begrijpen**

   ```python
   def identify_intent(query):
       if "book" in query or "purchase" in query:
           return "transactional"
       elif "website" in query or "official" in query:
           return "navigational"
       else:
           return "informational"
   ```

3. **Bewustzijn van de context**

   ```python
   def analyze_context(query, user_history):
       # Combine current query with user history to understand context
       context = {
           "current_query": query,
           "user_history": user_history
       }
       return context
   ```

4. **Resultaten zoeken en personaliseren**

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

5. **Voorbeeldgebruik**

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

## 4. Code genereren als hulpmiddel

Codegenererende agents gebruiken AI-modellen om code te schrijven en uit te voeren, complexe problemen op te lossen en taken te automatiseren.

### Codegenererende agents

Codegenererende agents gebruiken generatieve AI-modellen om code te schrijven en uit te voeren. Deze agents kunnen complexe problemen oplossen, taken automatiseren en waardevolle inzichten bieden door code in verschillende programmeertalen te genereren en uit te voeren.

#### Praktische toepassingen

1. **Geautomatiseerde codegeneratie**: Genereer codefragmenten voor specifieke taken, zoals gegevensanalyse, webscraping of machine learning.
2. **SQL als RAG**: Gebruik SQL-query's om gegevens uit databases op te halen en te bewerken.
3. **Probleemoplossing**: Maak en voer code uit om specifieke problemen op te lossen, zoals het optimaliseren van algoritmen of het analyseren van gegevens.

#### Voorbeeld: codegenererende agent voor gegevensanalyse

Stel dat je een codegenererende agent ontwerpt. Zo zou die kunnen werken:

1. **Taak**: Analyseer een gegevensset om trends en patronen te identificeren.
2. **Stappen**:
   - Laad de gegevensset in een tool voor gegevensanalyse.
   - Genereer SQL-query's om de gegevens te filteren en samen te voegen.
   - Voer de query's uit en haal de resultaten op.
   - Gebruik de resultaten om visualisaties en inzichten te genereren.
3. **Vereiste resources**: Toegang tot de gegevensset, tools voor gegevensanalyse en SQL-functionaliteit.
4. **Ervaring**: Gebruik eerdere analyseresultaten om de nauwkeurigheid en relevantie van toekomstige analyses te verbeteren.

### Voorbeeld: codegenererende agent voor een reisagent

In dit voorbeeld ontwerpen we een codegenererende agent, Travel Agent, om gebruikers te helpen hun reis te plannen door code te genereren en uit te voeren. Deze agent kan taken uitvoeren zoals reisopties ophalen, resultaten filteren en een reisplan samenstellen met behulp van generatieve AI.

#### Overzicht van de codegenererende agent

1. **Gebruikersvoorkeuren verzamelen**: Verzamelt invoer van de gebruiker, zoals bestemming, reisdata, budget en interesses.
2. **Code genereren om gegevens op te halen**: Genereert codefragmenten om gegevens over vluchten, hotels en attracties op te halen.
3. **Gegenereerde code uitvoeren**: Voert de gegenereerde code uit om realtime informatie op te halen.
4. **Reisplan genereren**: Verwerkt de opgehaalde gegevens tot een persoonlijk reisplan.
5. **Aanpassen op basis van feedback**: Ontvangt feedback van de gebruiker en genereert indien nodig opnieuw code om de resultaten te verfijnen.

#### Stapsgewijze implementatie

1. **Gebruikersvoorkeuren verzamelen**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Code genereren om gegevens op te halen**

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

3. **Gegenereerde code uitvoeren**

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

4. **Reisplan genereren**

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

5. **Aanpassen op basis van feedback**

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

### Omgevingsbewustzijn en redeneren benutten

Op basis van het schema van de tabel kan het querygeneratieproces inderdaad worden verbeterd door omgevingsbewustzijn en redeneren te benutten.

Zo kan dat worden gedaan:

1. **Het schema begrijpen**: Het systeem begrijpt het schema van de tabel en gebruikt deze informatie als basis voor het genereren van query's.
2. **Aanpassen op basis van feedback**: Het systeem past gebruikersvoorkeuren aan op basis van feedback en redeneert over welke velden in het schema moeten worden bijgewerkt.
3. **Query's genereren en uitvoeren**: Het systeem genereert en voert query's uit om bijgewerkte vlucht- en hotelgegevens op te halen op basis van de nieuwe voorkeuren.

Hier is een bijgewerkt Python-codevoorbeeld waarin deze concepten zijn opgenomen:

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

#### Uitleg - Boeken op basis van feedback

1. **Schema-bewustzijn**: Het woordenboek `schema` bepaalt hoe voorkeuren moeten worden aangepast op basis van feedback. Het bevat velden zoals `favorites` en `avoid`, met de bijbehorende aanpassingen.
2. **Voorkeuren aanpassen (`adjust_based_on_feedback`-methode)**: Deze methode past voorkeuren aan op basis van gebruikersfeedback en het schema.
3. **Omgevingsgebonden aanpassingen (`adjust_based_on_environment`-methode)**: Deze methode stemt de aanpassingen af op basis van het schema en de feedback.
4. **Query's genereren en uitvoeren**: Het systeem genereert code om bijgewerkte vlucht- en hotelgegevens op te halen op basis van de aangepaste voorkeuren en simuleert de uitvoering van deze query's.
5. **Reisplan genereren**: Het systeem maakt een bijgewerkt reisplan op basis van de nieuwe vlucht-, hotel- en attractiegegevens.

Door het systeem omgevingsbewust te maken en te laten redeneren op basis van het schema, kan het nauwkeurigere en relevantere query's genereren, wat leidt tot betere reisaanbevelingen en een meer gepersonaliseerde gebruikerservaring.

### SQL gebruiken als een Retrieval-Augmented Generation-techniek (RAG)

SQL (Structured Query Language) is een krachtig hulpmiddel voor interactie met databases. Wanneer SQL wordt gebruikt als onderdeel van een Retrieval-Augmented Generation-aanpak (RAG), kan het relevante gegevens uit databases ophalen om antwoorden of acties van AI-agents te onderbouwen en te genereren. Laten we onderzoeken hoe SQL kan worden gebruikt als RAG-techniek in de context van Travel Agent.

#### Belangrijke concepten

1. **Database-interactie**:
   - SQL wordt gebruikt om databases te doorzoeken, relevante informatie op te halen en gegevens te bewerken.
   - Voorbeeld: Vluchtgegevens, hotelinformatie en attracties ophalen uit een reisdatabase.

2. **Integratie met RAG**:
   - SQL-query's worden gegenereerd op basis van invoer en voorkeuren van de gebruiker.
   - De opgehaalde gegevens worden vervolgens gebruikt om gepersonaliseerde aanbevelingen of acties te genereren.

3. **Dynamische querygeneratie**:
   - De AI-agent genereert dynamische SQL-query's op basis van de context en de behoeften van de gebruiker.
   - Voorbeeld: SQL-query's aanpassen om resultaten te filteren op basis van budget, data en interesses.

#### Toepassingen

- **Geautomatiseerde codegeneratie**: Genereer codefragmenten voor specifieke taken.
- **SQL als RAG**: Gebruik SQL-query's om gegevens te bewerken.
- **Probleemoplossing**: Maak en voer code uit om problemen op te lossen.

**Voorbeeld**:
Een agent voor gegevensanalyse:

1. **Taak**: Analyseer een gegevensset om trends te vinden.
2. **Stappen**:
   - Laad de gegevensset.
   - Genereer SQL-query's om gegevens te filteren.
   - Voer de query's uit en haal de resultaten op.
   - Genereer visualisaties en inzichten.
3. **Resources**: Toegang tot de gegevensset, SQL-functionaliteit.
4. **Ervaring**: Gebruik eerdere resultaten om toekomstige analyses te verbeteren.

#### Praktisch voorbeeld: SQL gebruiken in Travel Agent

1. **Gebruikersvoorkeuren verzamelen**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **SQL-query's genereren**

   ```python
   def generate_sql_query(table, preferences):
       query = f"SELECT * FROM {table} WHERE "
       conditions = []
       for key, value in preferences.items():
           conditions.append(f"{key}='{value}'")
       query += " AND ".join(conditions)
       return query
   ```

3. **SQL-query's uitvoeren**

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

4. **Aanbevelingen genereren**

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

#### Voorbeeld-SQL-query's

1. **Vluchtenquery**

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. **Hotelquery**

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. **Attractiequery**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

Door SQL te benutten als onderdeel van de Retrieval-Augmented Generation-techniek (RAG), kunnen AI-agents zoals Travel Agent relevante gegevens dynamisch ophalen en gebruiken om nauwkeurige en gepersonaliseerde aanbevelingen te doen.

### Voorbeeld van metacognitie

Laten we dus, om een implementatie van metacognitie te demonstreren, een eenvoudige agent maken die *zijn besluitvormingsproces overdenkt* terwijl hij een probleem oplost. In dit voorbeeld bouwen we een systeem waarin een agent de keuze van een hotel probeert te optimaliseren, maar vervolgens zijn eigen redenering evalueert en zijn strategie aanpast wanneer hij fouten maakt of suboptimale keuzes maakt.

We simuleren dit met een eenvoudig voorbeeld waarin de agent hotels selecteert op basis van een combinatie van prijs en kwaliteit, maar zijn beslissingen zal 'overdenken' en dienovereenkomstig aanpassen.

#### Hoe dit metacognitie illustreert:

1. **Eerste beslissing**: De agent kiest het goedkoopste hotel, zonder te begrijpen wat de invloed op de kwaliteit is.
2. **Reflectie en evaluatie**: Na de eerste keuze controleert de agent met behulp van gebruikersfeedback of het hotel een 'slechte' keuze is. Als blijkt dat de kwaliteit van het hotel te laag was, denkt de agent na over zijn redenering.
3. **Strategie aanpassen**: De agent past zijn strategie aan op basis van zijn reflectie en schakelt over van 'goedkoopste' naar 'hoogste_kwaliteit', waardoor zijn besluitvormingsproces in toekomstige iteraties verbetert.

Hier is een voorbeeld:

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

#### Metacognitieve vaardigheden van agents

Het belangrijkste hierbij is het vermogen van de agent om:
- Eerdere keuzes en het besluitvormingsproces te evalueren.
- Zijn strategie aan te passen op basis van die reflectie, oftewel metacognitie in actie.

Dit is een eenvoudige vorm van metacognitie waarbij het systeem zijn redeneerproces kan aanpassen op basis van interne feedback.

### Conclusie

Metacognitie is een krachtig hulpmiddel dat de mogelijkheden van AI-agents aanzienlijk kan verbeteren. Door metacognitieve processen op te nemen, kun je agents ontwerpen die intelligenter, flexibeler en efficiënter zijn. Gebruik de aanvullende resources om de fascinerende wereld van metacognitie in AI-agents verder te verkennen.

### Heb je meer vragen over het ontwerppatroon voor metacognitie?

Word lid van de [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) om andere cursisten te ontmoeten, deel te nemen aan spreekuren en antwoord te krijgen op je vragen over AI-agents.

## Vorige les

[Ontwerppatroon voor multi-agentsystemen](../08-multi-agent/README.md)

## Volgende les

[AI-agents in productie](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->