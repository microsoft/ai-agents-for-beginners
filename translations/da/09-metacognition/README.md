[![Design af multiagenter](../../../translated_images/da/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(Klik på billedet ovenfor for at se en video af denne lektion)_
# Metakognition i AI-agenter

## Introduktion

Den [Python-notesbog](./code_samples/09-python-agent-framework.ipynb) kører i et Foundry-projekt med dit CLI-login. Følg [opsætningen af kurset](../00-course-setup/README.md#verify-your-setup); API-nøglen, der vises i et separat eksempel nedenfor, er ikke nødvendig til notesbogen.

Velkommen til lektionen om metakognition i AI-agenter! Dette kapitel er beregnet til begyndere, der er nysgerrige efter at lære, hvordan AI-agenter kan tænke over deres egne tankeprocesser. Når du er færdig med lektionen, vil du forstå de vigtigste begreber og være rustet med praktiske eksempler, du kan bruge til at anvende metakognition i design af AI-agenter.

## Læringsmål

Når du har gennemført denne lektion, vil du kunne:

1. Forstå konsekvenserne af ræsonneringssløjfer i agentdefinitioner.
2. Bruge planlægnings- og evalueringsteknikker til at hjælpe selvkorrigerende agenter.
3. Oprette dine egne agenter, der kan manipulere kode for at udføre opgaver.

## Introduktion til metakognition

Metakognition henviser til kognitive processer på højere niveau, der indebærer, at man tænker over sin egen tænkning. For AI-agenter betyder det, at de kan evaluere og justere deres handlinger ud fra selvindsigt og tidligere erfaringer. Metakognition, eller »at tænke over tænkning«, er et vigtigt begreb i udviklingen af agentiske AI-systemer. Det indebærer, at AI-systemer er bevidste om deres egne indre processer og kan overvåge, regulere og tilpasse deres adfærd derefter. Lidt ligesom når vi aflæser stemningen i et rum eller ser på et problem. Denne selvbevidsthed kan hjælpe AI-systemer med at træffe bedre beslutninger, identificere fejl og forbedre deres ydeevne over tid – igen med forbindelse til Turing-testen og debatten om, hvorvidt AI vil overtage verden.

I forbindelse med agentiske AI-systemer kan metakognition hjælpe med at håndtere flere udfordringer, f.eks.:
- Gennemsigtighed: At sikre, at AI-systemer kan forklare deres ræsonnementer og beslutninger.
- Ræsonnering: At forbedre AI-systemers evne til at sammenfatte information og træffe velbegrundede beslutninger.
- Tilpasning: At gøre det muligt for AI-systemer at tilpasse sig nye miljøer og skiftende forhold.
- Perception: At forbedre AI-systemers præcision i genkendelsen og fortolkningen af data fra deres omgivelser.

### Hvad er metakognition?

Metakognition, eller »at tænke over tænkning«, er en kognitiv proces på højere niveau, der indebærer selvbevidsthed og selvregulering af ens kognitive processer. Inden for AI gør metakognition agenter i stand til at evaluere og tilpasse deres strategier og handlinger, hvilket forbedrer deres evne til problemløsning og beslutningstagning. Ved at forstå metakognition kan du designe AI-agenter, der ikke blot er mere intelligente, men også mere tilpasningsdygtige og effektive. Ved ægte metakognition ville man se AI'en ræsonnere eksplicit om sit eget ræsonnement.

Eksempel: »Jeg prioriterede billigere fly, fordi … Måske går jeg glip af direkte fly, så lad mig tjekke igen.«.
At holde styr på, hvordan eller hvorfor den valgte en bestemt rute.
- At bemærke, at den begik fejl, fordi den lagde for stor vægt på brugerens præferencer fra sidste gang, og derfor ændrer sin beslutningsstrategi – ikke kun den endelige anbefaling.
- At diagnosticere mønstre såsom: »Når jeg ser brugeren nævne, at der er for mange mennesker, skal jeg ikke blot fjerne visse seværdigheder, men også overveje, om min metode til at vælge de største seværdigheder er mangelfuld, hvis jeg altid rangerer efter popularitet.«

### Hvorfor metakognition er vigtig i AI-agenter

Metakognition spiller en afgørende rolle i design af AI-agenter af flere årsager:

![Metakognitionens betydning](../../../translated_images/da/importance-of-metacognition.b381afe9aae352f7.webp)

- Selvrefleksion: Agenter kan vurdere deres egen ydeevne og identificere områder, der kan forbedres.
- Tilpasningsevne: Agenter kan ændre deres strategier på baggrund af tidligere erfaringer og skiftende miljøer.
- Fejlkorrektion: Agenter kan selv opdage og rette fejl, hvilket fører til mere præcise resultater.
- Ressourcestyring: Agenter kan optimere brugen af ressourcer såsom tid og computerkraft ved at planlægge og evaluere deres handlinger.

## Komponenter i en AI-agent

Før vi går i dybden med metakognitive processer, er det vigtigt at forstå de grundlæggende komponenter i en AI-agent. En AI-agent består typisk af:

- Persona: Agentens personlighed og egenskaber, som bestemmer, hvordan den interagerer med brugerne.
- Værktøjer: De funktioner og muligheder, agenten kan benytte.
- Færdigheder: Den viden og ekspertise, agenten besidder.

Disse komponenter arbejder sammen om at skabe en »ekspertiseenhed«, der kan udføre specifikke opgaver.

**Eksempel**:
Forestil dig en rejseagent – en agenttjeneste, der ikke blot planlægger din ferie, men også tilpasser sin rute ud fra data i realtid og erfaringer fra tidligere kunderejser.

### Eksempel: Metakognition i en rejseagenttjeneste

Forestil dig, at du designer en AI-drevet rejseagenttjeneste. Denne agent, »Travel Agent«, hjælper brugere med at planlægge deres ferier. For at indarbejde metakognition skal Travel Agent evaluere og justere sine handlinger ud fra selvindsigt og tidligere erfaringer. Her er nogle måder, metakognition kan spille en rolle på:

#### Aktuel opgave

Den aktuelle opgave er at hjælpe en bruger med at planlægge en rejse til Paris.

#### Trin til at fuldføre opgaven

1. **Indsaml brugerens præferencer**: Spørg brugeren om rejsedatoer, budget og interesser (f.eks. museer, mad og shopping), samt eventuelle særlige krav.
2. **Hent oplysninger**: Søg efter flymuligheder, overnatningssteder, seværdigheder og restauranter, der passer til brugerens præferencer.
3. **Udarbejd anbefalinger**: Udarbejd en personlig rejseplan med flyoplysninger, hotelreservationer og forslag til aktiviteter.
4. **Tilpas ud fra feedback**: Bed brugeren om feedback på anbefalingerne, og foretag de nødvendige justeringer.

#### Nødvendige ressourcer

- Adgang til databaser med fly- og hotelreservationer.
- Oplysninger om seværdigheder og restauranter i Paris.
- Brugerfeedback fra tidligere interaktioner.

#### Erfaring og selvrefleksion

Travel Agent bruger metakognition til at evaluere sin ydeevne og lære af tidligere erfaringer. For eksempel:

1. **Analyse af brugerfeedback**: Travel Agent gennemgår brugerfeedback for at finde ud af, hvilke anbefalinger der blev godt modtaget, og hvilke der ikke gjorde. Den tilpasser sine fremtidige forslag derefter.
2. **Tilpasningsevne**: Hvis en bruger tidligere har nævnt, at vedkommende ikke bryder sig om steder med mange mennesker, vil Travel Agent fremover undgå at anbefale populære turiststeder i myldretiden.
3. **Fejlkorrektion**: Hvis Travel Agent har begået en fejl i en tidligere reservation, f.eks. foreslået et hotel, der var fuldt booket, lærer den at kontrollere tilgængeligheden grundigere, inden den kommer med anbefalinger.

#### Praktisk eksempel for udviklere

Her er et forenklet eksempel på, hvordan Travel Agents kode kunne se ud, når metakognition indarbejdes:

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

#### Hvorfor metakognition er vigtig

- **Selvrefleksion**: Agenter kan analysere deres ydeevne og identificere områder, der kan forbedres.
- **Tilpasningsevne**: Agenter kan ændre strategier på baggrund af feedback og skiftende forhold.
- **Fejlkorrektion**: Agenter kan selv opdage og rette fejl.
- **Ressourcestyring**: Agenter kan optimere brugen af ressourcer såsom tid og computerkraft.

Ved at indarbejde metakognition kan Travel Agent give mere personlige og præcise rejseanbefalinger og dermed forbedre brugeroplevelsen som helhed.

---

## 2. Planlægning i agenter

Planlægning er en afgørende del af AI-agenters adfærd. Den indebærer, at man skitserer de trin, der er nødvendige for at nå et mål, og tager højde for den aktuelle situation, ressourcer og mulige forhindringer.

### Planlægningens elementer

- **Aktuel opgave**: Definér opgaven tydeligt.
- **Trin til at fuldføre opgaven**: Opdel opgaven i håndterbare trin.
- **Nødvendige ressourcer**: Identificér de nødvendige ressourcer.
- **Erfaring**: Brug tidligere erfaringer som grundlag for planlægningen.

**Eksempel**:
Her er de trin, Travel Agent skal følge for at hjælpe en bruger med at planlægge sin rejse effektivt:

### Trin for Travel Agent

1. **Indsaml brugerens præferencer**
   - Bed brugeren om oplysninger om rejsedatoer, budget, interesser og eventuelle særlige krav.
   - Eksempler: »Hvornår planlægger du at rejse?« »Hvad er dit budget?« »Hvilke aktiviteter kan du lide på ferien?«

2. **Hent oplysninger**
   - Søg efter relevante rejsemuligheder ud fra brugerens præferencer.
   - **Fly**: Find tilgængelige fly inden for brugerens budget og på de foretrukne rejsedatoer.
   - **Overnatningssteder**: Find hoteller eller ferieboliger, der passer til brugerens præferencer med hensyn til beliggenhed, pris og faciliteter.
   - **Seværdigheder og restauranter**: Find populære seværdigheder, aktiviteter og spisesteder, der passer til brugerens interesser.

3. **Udarbejd anbefalinger**
   - Saml de indhentede oplysninger i en personlig rejseplan.
   - Giv oplysninger såsom flymuligheder, hotelreservationer og forslag til aktiviteter, og sørg for at tilpasse anbefalingerne til brugerens præferencer.

4. **Præsentér rejseplanen for brugeren**
   - Del det foreslåede rejseprogram med brugeren, så vedkommende kan gennemgå det.
   - Eksempel: »Her er et forslag til en rejseplan for din tur til Paris. Den indeholder flyoplysninger, hotelreservationer og en liste over anbefalede aktiviteter og restauranter. Fortæl mig, hvad du synes!"

5. **Indhent feedback**
   - Bed brugeren om feedback på det foreslåede rejseprogram.
   - Eksempler: »Kan du lide flymulighederne?« »Passer hotellet til dine behov?« »Er der aktiviteter, du gerne vil tilføje eller fjerne?«

6. **Tilpas ud fra feedback**
   - Tilpas rejseplanen ud fra brugerens feedback.
   - Foretag de nødvendige ændringer af anbefalingerne til fly, overnatningssteder og aktiviteter, så de passer bedre til brugerens præferencer.

7. **Endelig bekræftelse**
   - Præsentér den opdaterede rejseplan for brugeren til endelig bekræftelse.
   - Eksempel: »Jeg har foretaget ændringerne ud fra din feedback. Her er den opdaterede rejseplan. Ser det hele godt ud?«

8. **Bestil og bekræft reservationer**
   - Når brugeren har godkendt rejseplanen, skal du fortsætte med at bestille fly, overnatningssteder og eventuelle planlagte aktiviteter.
   - Send bekræftelsesoplysninger til brugeren.

9. **Tilbyd løbende hjælp**
   - Vær klar til at hjælpe brugeren med ændringer eller yderligere ønsker før og under rejsen.
   - Eksempel: »Hvis du har brug for yderligere hjælp under rejsen, er du velkommen til at kontakte mig når som helst!"

### Eksempel på en interaktion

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

## 3. Korrigerende RAG-system

Lad os først begynde med at forstå forskellen mellem RAG-værktøj og forebyggende kontekstindlæsning

![RAG kontra kontekstindlæsning](../../../translated_images/da/rag-vs-context.9eae588520c00921.webp)

### Generering med hentning af information (RAG)

RAG kombinerer et hentningssystem med en generativ model. Når der sendes en forespørgsel, henter systemet relevante dokumenter eller data fra en ekstern kilde, og disse oplysninger bruges til at supplere inputtet til den generative model. Det hjælper modellen med at generere mere præcise og kontekstuelt relevante svar.

I et RAG-system henter agenten relevante oplysninger fra en vidensbase og bruger dem til at generere passende svar eller handlinger.

### Korrigerende RAG-tilgang

Den korrigerende RAG-tilgang fokuserer på at bruge RAG-teknikker til at rette fejl og forbedre AI-agenters præcision. Det indebærer:

1. **Promptteknik**: At bruge specifikke prompts til at vejlede agenten i at hente relevante oplysninger.
2. **Værktøj**: At implementere algoritmer og mekanismer, der gør agenten i stand til at vurdere relevansen af de hentede oplysninger og generere præcise svar.
3. **Evaluering**: Løbende at vurdere agentens ydeevne og foretage justeringer for at forbedre dens præcision og effektivitet.

#### Eksempel: Korrigerende RAG i en søgeagent

Forestil dig en søgeagent, der henter oplysninger fra nettet for at besvare brugerforespørgsler. Den korrigerende RAG-tilgang kunne indebære:

1. **Promptteknik**: At formulere søgeforespørgsler ud fra brugerens input.
2. **Værktøj**: At bruge algoritmer inden for naturlig sprogbehandling og maskinlæring til at rangere og filtrere søgeresultater.
3. **Evaluering**: At analysere brugerfeedback for at identificere og rette unøjagtigheder i de hentede oplysninger.

### Korrigerende RAG i Travel Agent

Korrigerende RAG (Generering med hentning af information) forbedrer en AI's evne til at hente og generere oplysninger, samtidig med at unøjagtigheder rettes. Lad os se, hvordan Travel Agent kan bruge den korrigerende RAG-tilgang til at give mere præcise og relevante rejseanbefalinger.

Det indebærer:

- **Promptteknik:** At bruge specifikke prompts til at vejlede agenten i at hente relevante oplysninger.
- **Værktøj:** At implementere algoritmer og mekanismer, der gør agenten i stand til at vurdere relevansen af de hentede oplysninger og generere præcise svar.
- **Evaluering:** Løbende at vurdere agentens ydeevne og foretage justeringer for at forbedre dens præcision og effektivitet.

#### Trin til implementering af korrigerende RAG i Travel Agent

1. **Indledende brugerinteraktion**
   - Travel Agent indsamler brugerens indledende præferencer, f.eks. destination, rejsedatoer, budget og interesser.
   - Eksempel:

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. **Hentning af oplysninger**
   - Travel Agent henter oplysninger om fly, overnatningssteder, seværdigheder og restauranter ud fra brugerens præferencer.
   - Eksempel:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **Udarbejdelse af indledende anbefalinger**
   - Travel Agent bruger de hentede oplysninger til at udarbejde en personlig rejseplan.
   - Eksempel:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **Indhentning af brugerfeedback**
   - Travel Agent beder brugeren om feedback på de indledende anbefalinger.
   - Eksempel:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **Korrigerende RAG-proces**
   - **Promptteknik**: Travel Agent formulerer nye søgeforespørgsler ud fra brugerens feedback.
     - Eksempel:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **Værktøj**: Travel Agent bruger algoritmer til at rangere og filtrere nye søgeresultater med vægt på relevans ud fra brugerens feedback.
     - Eksempel:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **Evaluering**: Travel Agent vurderer løbende relevansen og præcisionen af sine anbefalinger ved at analysere brugerfeedback og foretage de nødvendige justeringer.
     - Eksempel:

       ```python
       def adjust_preferences(preferences, feedback):
           if "liked" in feedback:
               preferences["favorites"] = feedback["liked"]
           if "disliked" in feedback:
               preferences["avoid"] = feedback["disliked"]
           return preferences

       preferences = adjust_preferences(preferences, feedback)
       ```

#### Praktisk eksempel

Her er et forenklet eksempel på Python-kode, der indarbejder den korrigerende RAG-tilgang i Travel Agent:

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

### Forudindlæsning af kontekst

Forudindlæsning af kontekst indebærer, at relevant kontekst eller baggrundsinformation indlæses i modellen, før en forespørgsel behandles. Det betyder, at modellen har adgang til disse oplysninger fra starten, hvilket kan hjælpe den med at generere mere velinformerede svar uden at skulle hente yderligere data undervejs.

Her er et forenklet eksempel på, hvordan forudindlæsning af kontekst kunne se ud i en rejsebureauapplikation i Python:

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

#### Forklaring

1. **Initialiserings (`__init__` metoden)**: Klassen `TravelAgent` forudindlæser en ordbog med oplysninger om populære rejsemål som Paris, Tokyo, New York og Sydney. Ordbogen indeholder oplysninger som land, valuta, sprog og større seværdigheder for hvert rejsemål.

2. **Hentning af oplysninger (`get_destination_info` metoden)**: Når en bruger spørger om et bestemt rejsemål, henter `get_destination_info` metoden de relevante oplysninger fra den forudindlæste kontekstordbog.

Ved at forudindlæse konteksten kan rejsebureauapplikationen hurtigt besvare brugerforespørgsler uden at skulle hente oplysningerne fra en ekstern kilde i realtid. Det gør applikationen mere effektiv og responsiv.

### Start planen med et mål, før du itererer

At starte en plan med et mål indebærer, at man tager udgangspunkt i et klart formål eller et ønsket resultat. Ved at fastlægge målet på forhånd kan modellen bruge det som et ledende princip gennem hele den iterative proces. Det er med til at sikre, at hver iteration bringer processen tættere på det ønskede resultat, så den bliver mere effektiv og fokuseret.

Her er et eksempel på, hvordan man kan starte en rejseplan med et mål, før man itererer, for et rejsebureau i Python:

### Scenarie

Et rejsebureau vil planlægge en skræddersyet ferie for en kunde. Målet er at udarbejde en rejseplan, der maksimerer kundens tilfredshed ud fra vedkommendes præferencer og budget.

### Trin

1. Fastlæg kundens præferencer og budget.
2. Start den indledende plan ud fra disse præferencer.
3. Iterér for at forbedre planen og optimere kundens tilfredshed.

#### Python-kode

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

#### Forklaring af koden

1. **Initialiserings (`__init__` metoden)**: Klassen `TravelAgent` initialiseres med en liste over mulige rejsemål, som hver har attributter som navn, pris og aktivitetstype.

2. **Start af planen (`bootstrap_plan` metoden)**: Denne metode opretter en indledende rejseplan ud fra kundens præferencer og budget. Den gennemgår listen over rejsemål og føjer dem til planen, hvis de passer til kundens præferencer og budget.

3. **Matchning af præferencer (`match_preferences` metoden)**: Denne metode kontrollerer, om et rejsemål passer til kundens præferencer.

4. **Iteration af planen (`iterate_plan` metoden)**: Denne metode forbedrer den indledende plan ved at forsøge at erstatte hvert rejsemål i planen med et bedre match under hensyntagen til kundens præferencer og budgetbegrænsninger.

5. **Beregning af omkostninger (`calculate_cost` metoden)**: Denne metode beregner de samlede omkostninger for den aktuelle plan, inklusive et muligt nyt rejsemål.

#### Eksempel på brug

- **Indledende plan**: Rejsebureauet opretter en indledende plan ud fra kundens præferencer for sightseeing og et budget på $2000.
- **Forbedret plan**: Rejsebureauet itererer planen og optimerer den ud fra kundens præferencer og budget.

Ved at starte planen med et klart mål (f.eks. at maksimere kundetilfredsheden) og iterere for at forbedre den kan rejsebureauet udarbejde en skræddersyet og optimeret rejseplan for kunden. Denne tilgang sikrer, at rejseplanen fra starten passer til kundens præferencer og budget og bliver bedre for hver iteration.

### Udnyt LLM til omrangering og scoring

Store sprogmodeller (LLM'er) kan bruges til omrangering og scoring ved at vurdere relevansen og kvaliteten af hentede dokumenter eller genererede svar. Sådan fungerer det:

**Hentning:** Det indledende hentningstrin finder et sæt kandidater blandt dokumenter eller svar ud fra forespørgslen.

**Omrangering:** LLM'en evaluerer disse kandidater og omrangerer dem efter relevans og kvalitet. Dette trin sikrer, at de mest relevante oplysninger af høj kvalitet vises først.

**Scoring:** LLM'en tildeler hver kandidat en score, der afspejler dens relevans og kvalitet. Det hjælper med at vælge det bedste svar eller dokument til brugeren.

Ved at udnytte LLM'er til omrangering og scoring kan systemet levere mere præcise og kontekstuelt relevante oplysninger og dermed forbedre den samlede brugeroplevelse.

Her er et eksempel på, hvordan et rejsebureau kan bruge en stor sprogmodel (LLM) til at omrangere og score rejsemål ud fra brugerpræferencer i Python:

#### Scenarie – rejser ud fra præferencer

Et rejsebureau vil anbefale de bedste rejsemål til en kunde ud fra kundens præferencer. LLM'en hjælper med at omrangere og score rejsemålene, så de mest relevante muligheder vises.

#### Trin:

1. Indsaml brugerens præferencer.
2. Hent en liste over mulige rejsemål.
3. Brug LLM'en til at omrangere og score rejsemålene ud fra brugerens præferencer.

Sådan kan du opdatere det forrige eksempel, så det bruger Azure OpenAI Services:

#### Krav

1. Du skal have et Azure-abonnement.
2. Opret en Azure OpenAI-ressource, og få din API-nøgle.

#### Eksempel på Python-kode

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

#### Forklaring af koden – Preference Booker

1. **Initialisering**: Klassen `TravelAgent` initialiseres med en liste over mulige rejsemål, som hver har attributter som navn og beskrivelse.

2. **Hentning af anbefalinger (`get_recommendations` metoden)**: Denne metode genererer en prompt til Azure OpenAI-tjenesten ud fra brugerens præferencer og sender en HTTP POST-forespørgsel til Azure OpenAI API for at få omrangede og scorede rejsemål.

3. **Generering af prompt (`generate_prompt` metoden)**: Denne metode udformer en prompt til Azure OpenAI, som indeholder brugerens præferencer og listen over rejsemål. Prompten vejleder modellen i at omrangere og score rejsemålene ud fra de angivne præferencer.

4. **API-kald**: Biblioteket `requests` bruges til at sende en HTTP POST-forespørgsel til Azure OpenAI API-slutpunktet. Svaret indeholder de omrangede og scorede rejsemål.

5. **Eksempel på brug**: Rejsebureauet indsamler brugerens præferencer (f.eks. interesse for sightseeing og forskellige kulturer) og bruger Azure OpenAI-tjenesten til at få omrangede og scorede rejseanbefalinger.

Sørg for at erstatte `your_azure_openai_api_key` med din faktiske Azure OpenAI API-nøgle og `https://your-endpoint.com/...` med den faktiske slutpunkts-URL for din Azure OpenAI-implementering.

Ved at udnytte LLM'en til omrangering og scoring kan rejsebureauet give kunderne mere personlige og relevante rejseanbefalinger og forbedre deres samlede oplevelse.

### RAG: promptteknik eller værktøj

Retrieval-Augmented Generation (RAG) kan både være en promptteknik og et værktøj i udviklingen af AI-agenter. Hvis du forstår forskellen mellem de to, kan du udnytte RAG mere effektivt i dine projekter.

#### RAG som promptteknik

**Hvad er det?**

- Som promptteknik indebærer RAG, at man formulerer specifikke forespørgsler eller prompts, der styrer hentningen af relevante oplysninger fra et stort korpus eller en database. Oplysningerne bruges derefter til at generere svar eller handlinger.

**Sådan fungerer det:**

1. **Formulering af prompts**: Opret velstrukturerede prompts eller forespørgsler ud fra den aktuelle opgave eller brugerens input.
2. **Hentning af oplysninger**: Brug prompts til at søge efter relevante data i en eksisterende vidensbase eller et datasæt.
3. **Generering af svar**: Kombinér de hentede oplysninger med generative AI-modeller for at skabe et omfattende og sammenhængende svar.

**Eksempel med rejsebureau**:

- Brugerinput: "Jeg vil besøge museer i Paris."
- Prompt: "Find de bedste museer i Paris."
- Hentede oplysninger: Oplysninger om Louvre, Musée d'Orsay osv.
- Genereret svar: "Her er nogle af de bedste museer i Paris: Louvre, Musée d'Orsay og Centre Pompidou."

#### RAG som værktøj

**Hvad er det?**

- Som værktøj er RAG et integreret system, der automatiserer processen med hentning og generering. Det gør det nemmere for udviklere at implementere komplekse AI-funktioner uden manuelt at skulle udforme prompts til hver forespørgsel.

**Sådan fungerer det:**

1. **Integration**: Integrér RAG i AI-agentens arkitektur, så den automatisk kan håndtere opgaverne med hentning og generering.
2. **Automatisering**: Værktøjet styrer hele processen, fra modtagelse af brugerinput til generering af det endelige svar, uden at der kræves eksplicitte prompts til hvert trin.
3. **Effektivitet**: Forbedrer agentens ydeevne ved at strømline processen med hentning og generering, så svarene bliver hurtigere og mere præcise.

**Eksempel med rejsebureau**:

- Brugerinput: "Jeg vil besøge museer i Paris."
- RAG-værktøj: Henter automatisk oplysninger om museer og genererer et svar.
- Genereret svar: "Her er nogle af de bedste museer i Paris: Louvre, Musée d'Orsay og Centre Pompidou."

### Sammenligning

| Aspekt                 | Promptteknik                                        | Værktøj                                                  |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **Manuel kontra automatisk**| Manuel formulering af prompts til hver forespørgsel.               | Automatiseret proces til hentning og generering.       |
| **Kontrol**            | Giver større kontrol over hentningsprocessen.             | Strømliner og automatiserer hentning og generering.|
| **Fleksibilitet**        | Gør det muligt at tilpasse prompts efter specifikke behov.      | Mere effektivt til implementeringer i stor skala.       |
| **Kompleksitet**         | Kræver, at prompts udformes og finjusteres.                  | Nemmere at integrere i en AI-agents arkitektur. |

### Praktiske eksempler

**Eksempel på promptteknik:**

```python
def search_museums_in_paris():
    prompt = "Find top museums in Paris"
    search_results = search_web(prompt)
    return search_results

museums = search_museums_in_paris()
print("Top Museums in Paris:", museums)
```

**Eksempel på værktøj:**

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

### Evaluering af relevans

Evaluering af relevans er en afgørende del af en AI-agents ydeevne. Den sikrer, at de oplysninger, agenten henter og genererer, er passende, korrekte og nyttige for brugeren. Lad os se på, hvordan man evaluerer relevans i AI-agenter, herunder praktiske eksempler og teknikker.

#### Centrale begreber ved evaluering af relevans

1. **Kontekstbevidsthed**:
   - Agenten skal forstå konteksten for brugerens forespørgsel for at kunne hente og generere relevante oplysninger.
   - Eksempel: Hvis en bruger spørger efter "de bedste restauranter i Paris", bør agenten tage hensyn til brugerens præferencer, f.eks. køkkentype og budget.

2. **Nøjagtighed**:
   - De oplysninger, agenten giver, skal være faktuelt korrekte og opdaterede.
   - Eksempel: Anbefal restauranter, der har åbent nu og gode anmeldelser, frem for forældede eller lukkede steder.

3. **Brugerens hensigt**:
   - Agenten bør udlede brugerens hensigt med forespørgslen for at give de mest relevante oplysninger.
   - Eksempel: Hvis en bruger spørger efter "budgetvenlige hoteller", bør agenten prioritere billige muligheder.

4. **Feedbacksløjfe**:
   - Løbende indsamling og analyse af brugerfeedback hjælper agenten med at forbedre sin relevansvurdering.
   - Eksempel: Inddrag brugerbedømmelser og feedback på tidligere anbefalinger for at forbedre fremtidige svar.

#### Praktiske teknikker til evaluering af relevans

1. **Relevansscoring**:
   - Tildel hvert hentet element en relevansscore ud fra, hvor godt det passer til brugerens forespørgsel og præferencer.
   - Eksempel:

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

2. **Filtrering og rangering**:
   - Filtrér irrelevante elementer fra, og rangér de resterende ud fra deres relevansscore.
   - Eksempel:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **Natural Language Processing (NLP)**:
   - Brug NLP-teknikker til at forstå brugerens forespørgsel og hente relevante oplysninger.
   - Eksempel:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **Integration af brugerfeedback**:
   - Indsaml brugerfeedback om de givne anbefalinger, og brug den til at justere fremtidige relevansvurderinger.
   - Eksempel:

     ```python
     def adjust_based_on_feedback(feedback, items):
         for item in items:
             if item['name'] in feedback['liked']:
                 item['relevance'] += 1
             if item['name'] in feedback['disliked']:
                 item['relevance'] -= 1
         return items
     ```

#### Eksempel: Evaluering af relevans i et rejsebureau

Her er et praktisk eksempel på, hvordan Travel Agent kan evaluere relevansen af rejseanbefalinger:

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

### Søgning efter hensigt

Søgning efter hensigt indebærer, at man forstår og fortolker det underliggende formål eller mål med brugerens forespørgsel for at hente og generere de mest relevante og nyttige oplysninger. Denne tilgang går videre end blot at matche søgeord og fokuserer på at forstå brugerens faktiske behov og kontekst.

#### Centrale begreber ved søgning efter hensigt

1. **Forståelse af brugerens hensigt**:
   - Brugerens hensigt kan inddeles i tre hovedtyper: informationssøgning, navigation og transaktion.
     - **Informationssøgende hensigt**: Brugeren søger oplysninger om et emne (f.eks. "Hvilke museer er de bedste i Paris?").
     - **Navigationshensigt**: Brugeren vil navigere til et bestemt websted eller en bestemt side (f.eks. "Louvre-museets officielle websted").
     - **Transaktionshensigt**: Brugeren vil gennemføre en transaktion, f.eks. bestille en flyrejse eller foretage et køb (f.eks. "Bestil en flyrejse til Paris").

2. **Kontekstbevidsthed**:
   - Analyse af konteksten for brugerens forespørgsel hjælper med at identificere brugerens hensigt præcist. Det indebærer blandt andet at tage højde for tidligere interaktioner, brugerpræferencer og de specifikke detaljer i den aktuelle forespørgsel.

3. **Natural Language Processing (NLP)**:
   - NLP-teknikker bruges til at forstå og fortolke brugernes forespørgsler på naturligt sprog. Det omfatter opgaver som genkendelse af entiteter, sentimentanalyse og fortolkning af forespørgsler.

4. **Personalisering**:
   - Personlige søgeresultater baseret på brugerens historik, præferencer og feedback øger relevansen af de hentede oplysninger.

#### Praktisk eksempel: Søgning efter hensigt i et rejsebureau

Lad os bruge Travel Agent som eksempel på, hvordan søgning efter hensigt kan implementeres.

1. **Indsamling af brugerpræferencer**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Forståelse af brugerens hensigt**

   ```python
   def identify_intent(query):
       if "book" in query or "purchase" in query:
           return "transactional"
       elif "website" in query or "official" in query:
           return "navigational"
       else:
           return "informational"
   ```

3. **Kontekstbevidsthed**

   ```python
   def analyze_context(query, user_history):
       # Combine current query with user history to understand context
       context = {
           "current_query": query,
           "user_history": user_history
       }
       return context
   ```

4. **Søgning og personalisering af resultater**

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

5. **Eksempel på brug**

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

## 4. Kodegenerering som værktøj

Kodegenererende agenter bruger AI-modeller til at skrive og udføre kode, løse komplekse problemer og automatisere opgaver.

### Kodegenererende agenter

Kodegenererende agenter bruger generative AI-modeller til at skrive og udføre kode. Disse agenter kan løse komplekse problemer, automatisere opgaver og give værdifuld indsigt ved at generere og køre kode på forskellige programmeringssprog.

#### Praktiske anvendelser

1. **Automatisk kodegenerering**: Generér kodestykker til specifikke opgaver, f.eks. dataanalyse, webscraping eller maskinlæring.
2. **SQL som RAG**: Brug SQL-forespørgsler til at hente og manipulere data fra databaser.
3. **Problemløsning**: Opret og udfør kode for at løse specifikke problemer, f.eks. ved at optimere algoritmer eller analysere data.

#### Eksempel: Kodegenererende agent til dataanalyse

Forestil dig, at du designer en kodegenererende agent. Sådan kunne den fungere:

1. **Opgave**: Analysér et datasæt for at identificere tendenser og mønstre.
2. **Trin**:
   - Indlæs datasættet i et dataanalyseværktøj.
   - Generér SQL-forespørgsler for at filtrere og aggregere dataene.
   - Udfør forespørgslerne, og hent resultaterne.
   - Brug resultaterne til at generere visualiseringer og indsigt.
3. **Nødvendige ressourcer**: Adgang til datasættet, dataanalyseværktøjer og SQL-funktioner.
4. **Erfaring**: Brug tidligere analyseresultater til at forbedre nøjagtigheden og relevansen af fremtidige analyser.

### Eksempel: Kodegenererende rejseagent

I dette eksempel designer vi en kodegenererende agent, Travel Agent, som hjælper brugere med at planlægge deres rejser ved at generere og udføre kode. Agenten kan håndtere opgaver som at hente rejsemuligheder, filtrere resultater og sammensætte en rejseplan ved hjælp af generativ AI.

#### Overblik over den kodegenererende agent

1. **Indsamling af brugerpræferencer**: Indsamler brugerinput såsom destination, rejsedatoer, budget og interesser.
2. **Generering af kode til datahentning**: Genererer kodestykker til at hente data om fly, hoteller og seværdigheder.
3. **Udførelse af genereret kode**: Kører den genererede kode for at hente oplysninger i realtid.
4. **Udarbejdelse af rejseplan**: Sammensætter de hentede data til en personlig rejseplan.
5. **Tilpasning efter feedback**: Modtager brugerfeedback og genererer om nødvendigt koden igen for at finjustere resultaterne.

#### Trinvis implementering

1. **Indsamling af brugerpræferencer**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Generering af kode til datahentning**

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

3. **Udførelse af genereret kode**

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

4. **Udarbejdelse af rejseplan**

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

5. **Tilpasning efter feedback**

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

### Udnyttelse af miljøbevidsthed og ræsonnement

Forespørgselsgenereringen kan forbedres ved at udnytte miljøbevidsthed og ræsonnement baseret på tabellens skema.

Her er et eksempel på, hvordan det kan gøres:

1. **Forståelse af skemaet**: Systemet vil forstå tabellens skema og bruge disse oplysninger som grundlag for forespørgselsgenereringen.
2. **Tilpasning efter feedback**: Systemet vil justere brugerpræferencerne ud fra feedback og ræsonnere over, hvilke felter i skemaet der skal opdateres.
3. **Generering og udførelse af forespørgsler**: Systemet vil generere og udføre forespørgsler for at hente opdaterede data om fly og hoteller baseret på de nye præferencer.

Her er et opdateret Python-kodeeksempel, der inddrager disse begreber:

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

#### Forklaring – booking baseret på feedback

1. **Skemabevidsthed**: Den `schema` ordbog definerer, hvordan præferencer skal justeres ud fra feedback. Den indeholder felter som `favorites` og `avoid`, med tilhørende justeringer.
2. **Justering af præferencer (`adjust_based_on_feedback` metode)**: Denne metode justerer præferencer ud fra brugerfeedback og skemaet.
3. **Miljøbaserede justeringer (`adjust_based_on_environment` metode)**: Denne metode tilpasser justeringerne ud fra skemaet og feedbacken.
4. **Generering og udførelse af forespørgsler**: Systemet genererer kode til at hente opdaterede data om fly og hoteller ud fra de justerede præferencer og simulerer udførelsen af disse forespørgsler.
5. **Udarbejdelse af rejseplan**: Systemet opretter en opdateret rejseplan baseret på de nye data om fly, hoteller og seværdigheder.

Ved at gøre systemet miljøbevidst og lade det ræsonnere ud fra skemaet kan det generere mere præcise og relevante forespørgsler, hvilket fører til bedre rejseanbefalinger og en mere personlig brugeroplevelse.

### Brug af SQL som retrieval-augmented generation (RAG) -teknik

SQL (Structured Query Language) er et effektivt værktøj til at arbejde med databaser. Når SQL bruges som en del af en retrieval-augmented generation- (RAG) -tilgang, kan SQL hente relevante data fra databaser, som kan bruges til at informere og generere svar eller handlinger i AI-agenter. Lad os se nærmere på, hvordan SQL kan bruges som en RAG-teknik i forbindelse med Travel Agent.

#### Nøglebegreber

1. **Databaseinteraktion**:
   - SQL bruges til at forespørge databaser, hente relevante oplysninger og manipulere data.
   - Eksempel: Hentning af flyoplysninger, hotelinformation og seværdigheder fra en rejsedatabase.

2. **Integration med RAG**:
   - SQL-forespørgsler genereres ud fra brugerinput og præferencer.
   - De hentede data bruges derefter til at generere personlige anbefalinger eller handlinger.

3. **Dynamisk generering af forespørgsler**:
   - AI-agenten genererer dynamiske SQL-forespørgsler ud fra konteksten og brugerens behov.
   - Eksempel: Tilpasning af SQL-forespørgsler for at filtrere resultater ud fra budget, datoer og interesser.

#### Anvendelser

- **Automatisk kodegenerering**: Generér kodestykker til specifikke opgaver.
- **SQL som RAG**: Brug SQL-forespørgsler til at manipulere data.
- **Problemløsning**: Opret og udfør kode for at løse problemer.

**Eksempel**:
En dataanalyseagent:

1. **Opgave**: Analysér et datasæt for at finde tendenser.
2. **Trin**:
   - Indlæs datasættet.
   - Generér SQL-forespørgsler for at filtrere data.
   - Udfør forespørgslerne, og hent resultaterne.
   - Generér visualiseringer og indsigt.
3. **Ressourcer**: Adgang til datasættet og SQL-funktioner.
4. **Erfaring**: Brug tidligere resultater til at forbedre fremtidige analyser.

#### Praktisk eksempel: Brug af SQL i Travel Agent

1. **Indsamling af brugerpræferencer**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Generering af SQL-forespørgsler**

   ```python
   def generate_sql_query(table, preferences):
       query = f"SELECT * FROM {table} WHERE "
       conditions = []
       for key, value in preferences.items():
           conditions.append(f"{key}='{value}'")
       query += " AND ".join(conditions)
       return query
   ```

3. **Udførelse af SQL-forespørgsler**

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

4. **Generering af anbefalinger**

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

#### Eksempler på SQL-forespørgsler

1. **Flyforespørgsel**

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. **Hotelforespørgsel**

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. **Forespørgsel om seværdigheder**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

Ved at udnytte SQL som en del af retrieval-augmented generation- (RAG) -teknikken kan AI-agenter som Travel Agent dynamisk hente og bruge relevante data til at give præcise og personlige anbefalinger.

### Eksempel på metakognition

For at demonstrere en implementering af metakognition kan vi oprette en simpel agent, der *reflekterer over sin beslutningsproces* mens den løser et problem. I dette eksempel bygger vi et system, hvor en agent forsøger at vælge det bedste hotel, men derefter evaluerer sin egen ræsonnering og justerer sin strategi, når den begår fejl eller træffer mindre optimale valg.

Vi simulerer dette med et enkelt eksempel, hvor agenten vælger hoteller ud fra en kombination af pris og kvalitet, men samtidig "reflekterer" over sine beslutninger og justerer dem efterfølgende.

#### Sådan illustrerer dette metakognition:

1. **Indledende beslutning**: Agenten vælger det billigste hotel uden at tage højde for kvalitetens betydning.
2. **Refleksion og evaluering**: Efter det indledende valg undersøger agenten ved hjælp af brugerfeedback, om hotellet er et "dårligt" valg. Hvis den finder ud af, at hotellets kvalitet var for lav, reflekterer den over sin ræsonnering.
3. **Justering af strategi**: Agenten justerer sin strategi ud fra sin refleksion og skifter fra "billigst" til "highest_quality", hvilket forbedrer dens beslutningsproces i fremtidige iterationer.

Her er et eksempel:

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

#### Agenters metakognitive evner

Nøglen her er agentens evne til at:
- Evaluere sine tidligere valg og beslutningsproces.
- Justere sin strategi ud fra denne refleksion, dvs. metakognition i praksis.

Dette er en enkel form for metakognition, hvor systemet er i stand til at justere sin ræsonneringsproces ud fra intern feedback.

### Konklusion

Metakognition er et effektivt værktøj, der kan forbedre AI-agenters evner betydeligt. Ved at indarbejde metakognitive processer kan du designe agenter, der er mere intelligente, tilpasningsdygtige og effektive. Brug de supplerende ressourcer til at udforske den fascinerende verden af metakognition i AI-agenter yderligere.

### Har du flere spørgsmål om designmønstret metakognition?

Bliv en del af [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for at møde andre, der lærer om emnet, deltage i åbne spørgetimer og få svar på dine spørgsmål om AI-agenter.

## Forrige lektion

[Designmønster for multiagent-systemer](../08-multi-agent/README.md)

## Næste lektion

[AI-agenter i produktion](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->