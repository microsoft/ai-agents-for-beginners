[![Design af multiagent](../../../translated_images/da/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(Klik på billedet ovenfor for at se videoen til denne lektion)_
# Metakognition i AI-agenter

## Introduktion

[Python-notesbogen](./code_samples/09-python-agent-framework.ipynb) kører i et Foundry-projekt ved hjælp af dit CLI-login. Følg [kursusopsætningen](../00-course-setup/README.md#verify-your-setup); API-nøglen, der vises i et separat eksempel nedenfor, er ikke nødvendig til notesbogen.

Velkommen til lektionen om metakognition i AI-agenter! Dette kapitel er beregnet til begyndere, der er nysgerrige efter, hvordan AI-agenter kan tænke over deres egne tankeprocesser. Når du er færdig med denne lektion, vil du forstå centrale begreber og være klædt på med praktiske eksempler, som du kan bruge til at anvende metakognition i design af AI-agenter.

## Læringsmål

Når du har gennemført denne lektion, vil du kunne:

1. Forstå betydningen af ræsonnementsløkker i agentdefinitioner.
2. Bruge planlægnings- og evalueringsteknikker til at hjælpe selvkorrigerende agenter.
3. Oprette dine egne agenter, der kan manipulere kode for at udføre opgaver.

## Introduktion til metakognition

Metakognition henviser til kognitive processer på højere niveau, der indebærer at tænke over sin egen tænkning. For AI-agenter betyder det, at de kan evaluere og justere deres handlinger baseret på selvbevidsthed og tidligere erfaringer. Metakognition, eller "at tænke over tænkning", er et vigtigt begreb i udviklingen af agentiske AI-systemer. Det indebærer, at AI-systemer er bevidste om deres egne interne processer og kan overvåge, regulere og tilpasse deres adfærd derefter. Lidt ligesom når vi aflæser stemningen i et rum eller ser på et problem. Denne selvbevidsthed kan hjælpe AI-systemer med at træffe bedre beslutninger, identificere fejl og forbedre deres ydeevne over tid – og knytter sig igen til Turing-testen og debatten om, hvorvidt AI kommer til at overtage.

I forbindelse med agentiske AI-systemer kan metakognition hjælpe med at løse flere udfordringer, såsom:
- Gennemsigtighed: Sikring af, at AI-systemer kan forklare deres ræsonnement og beslutninger.
- Ræsonnement: Forbedring af AI-systemers evne til at sammenfatte information og træffe velbegrundede beslutninger.
- Tilpasning: Gøre det muligt for AI-systemer at tilpasse sig nye miljøer og ændrede forhold.
- Perception: Forbedring af AI-systemers nøjagtighed, når de genkender og fortolker data fra deres omgivelser.

### Hvad er metakognition?

Metakognition, eller "at tænke over tænkning", er en kognitiv proces på højere niveau, der indebærer selvbevidsthed og selvregulering af ens kognitive processer. Inden for AI giver metakognition agenter mulighed for at evaluere og tilpasse deres strategier og handlinger, hvilket forbedrer deres evne til problemløsning og beslutningstagning. Ved at forstå metakognition kan du designe AI-agenter, der ikke blot er mere intelligente, men også mere tilpasningsdygtige og effektive. Ved ægte metakognition ville man se AI'en ræsonnere eksplicit over sit eget ræsonnement.

Eksempel: “Jeg prioriterede billigere fly, fordi… Jeg går måske glip af direkte fly, så lad mig tjekke igen.”.
Holder styr på, hvordan eller hvorfor den valgte en bestemt rute.
- Bemærker, at den begik fejl, fordi den i for høj grad byggede på brugerpræferencer fra sidste gang, og ændrer derfor sin beslutningsstrategi – ikke kun den endelige anbefaling.
- Diagnosticerer mønstre som: “Når jeg ser brugeren nævne ‘for overfyldt’, skal jeg ikke kun fjerne bestemte seværdigheder, men også overveje, om min metode til at vælge ‘topseværdigheder’ er mangelfuld, hvis jeg altid rangerer efter popularitet.”

### Betydningen af metakognition i AI-agenter

Metakognition spiller en afgørende rolle i design af AI-agenter af flere årsager:

![Betydningen af metakognition](../../../translated_images/da/importance-of-metacognition.b381afe9aae352f7.webp)

- Selvrefleksion: Agenter kan vurdere deres egen ydeevne og identificere områder, der kan forbedres.
- Tilpasningsevne: Agenter kan ændre deres strategier ud fra tidligere erfaringer og ændringer i omgivelserne.
- Fejlkorrektion: Agenter kan selvstændigt opdage og rette fejl, hvilket fører til mere nøjagtige resultater.
- Ressourcestyring: Agenter kan optimere brugen af ressourcer, såsom tid og computerkraft, ved at planlægge og evaluere deres handlinger.

## Komponenter i en AI-agent

Før vi dykker ned i metakognitive processer, er det vigtigt at forstå de grundlæggende komponenter i en AI-agent. En AI-agent består typisk af:

- Persona: Agentens personlighed og karakteristika, som definerer, hvordan den interagerer med brugere.
- Værktøjer: Agentens funktioner og muligheder.
- Færdigheder: Den viden og ekspertise, agenten besidder.

Disse komponenter arbejder sammen om at skabe en "ekspertiseenhed", der kan udføre specifikke opgaver.

**Eksempel**:
Forestil dig en rejsebureauagent, en agenttjeneste, der ikke blot planlægger din ferie, men også tilpasser sin kurs ud fra data i realtid og tidligere kundeoplevelser.

### Eksempel: Metakognition i en rejsebureauagent

Forestil dig, at du designer en AI-drevet rejsebureauagent. Denne agent, "Travel Agent", hjælper brugere med at planlægge deres ferier. For at indarbejde metakognition skal Travel Agent evaluere og justere sine handlinger baseret på selvbevidsthed og tidligere erfaringer. Sådan kan metakognition spille en rolle:

#### Aktuel opgave

Den aktuelle opgave er at hjælpe en bruger med at planlægge en rejse til Paris.

#### Trin til at fuldføre opgaven

1. **Indsaml brugerens præferencer**: Spørg brugeren om rejsedatoer, budget, interesser (f.eks. museer, mad, shopping) og eventuelle specifikke krav.
2. **Hent oplysninger**: Søg efter flymuligheder, overnatningssteder, seværdigheder og restauranter, der matcher brugerens præferencer.
3. **Udarbejd anbefalinger**: Giv en personlig rejseplan med flyoplysninger, hotelreservationer og forslag til aktiviteter.
4. **Tilpas ud fra feedback**: Bed brugeren om feedback på anbefalingerne, og foretag de nødvendige justeringer.

#### Nødvendige ressourcer

- Adgang til databaser over fly- og hotelreservationer.
- Oplysninger om seværdigheder og restauranter i Paris.
- Brugerfeedback fra tidligere interaktioner.

#### Erfaring og selvrefleksion

Travel Agent bruger metakognition til at evaluere sin ydeevne og lære af tidligere erfaringer. For eksempel:

1. **Analyse af brugerfeedback**: Travel Agent gennemgår brugerfeedback for at afgøre, hvilke anbefalinger der blev godt modtaget, og hvilke der ikke gjorde. Den tilpasser sine fremtidige forslag i overensstemmelse hermed.
2. **Tilpasningsevne**: Hvis en bruger tidligere har nævnt, at vedkommende ikke bryder sig om overfyldte steder, vil Travel Agent fremover undgå at anbefale populære turiststeder i myldretiden.
3. **Fejlkorrektion**: Hvis Travel Agent begik en fejl i en tidligere reservation, f.eks. foreslog et hotel, der var fuldt booket, lærer den at kontrollere tilgængeligheden mere grundigt, før den kommer med anbefalinger.

#### Praktisk eksempel for udviklere

Her er et forenklet eksempel på, hvordan koden til Travel Agent kunne se ud, når metakognition indarbejdes:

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
- **Tilpasningsevne**: Agenter kan ændre strategier ud fra feedback og ændrede forhold.
- **Fejlkorrektion**: Agenter kan selvstændigt opdage og rette fejl.
- **Ressourcestyring**: Agenter kan optimere ressourceforbruget, såsom tid og computerkraft.

Ved at indarbejde metakognition kan Travel Agent give mere personlige og nøjagtige rejseanbefalinger og forbedre brugeroplevelsen som helhed.

---

## 2. Planlægning i agenter

Planlægning er en afgørende del af AI-agenters adfærd. Det indebærer at skitsere de trin, der er nødvendige for at nå et mål, under hensyntagen til den aktuelle tilstand, ressourcer og mulige forhindringer.

### Elementer i planlægning

- **Aktuel opgave**: Definer opgaven tydeligt.
- **Trin til at fuldføre opgaven**: Opdel opgaven i overskuelige trin.
- **Nødvendige ressourcer**: Identificer de nødvendige ressourcer.
- **Erfaring**: Brug tidligere erfaringer til at informere planlægningen.

**Eksempel**:
Her er de trin, Travel Agent skal følge for effektivt at hjælpe en bruger med at planlægge sin rejse:

### Trin for Travel Agent

1. **Indsaml brugerens præferencer**
   - Spørg brugeren om detaljer vedrørende rejsedatoer, budget, interesser og eventuelle specifikke krav.
   - Eksempler: "Hvornår planlægger du at rejse?" "Hvad er dit budget?" "Hvilke aktiviteter kan du lide at lave på ferien?"

2. **Hent oplysninger**
   - Søg efter relevante rejsemuligheder baseret på brugerens præferencer.
   - **Fly**: Se efter ledige fly inden for brugerens budget og foretrukne rejsedatoer.
   - **Overnatningssteder**: Find hoteller eller ferieboliger, der matcher brugerens præferencer for beliggenhed, pris og faciliteter.
   - **Seværdigheder og restauranter**: Find populære seværdigheder, aktiviteter og spisesteder, der passer til brugerens interesser.

3. **Udarbejd anbefalinger**
   - Saml de hentede oplysninger i en personlig rejseplan.
   - Giv oplysninger om flymuligheder, hotelreservationer og forslag til aktiviteter, og sørg for at tilpasse anbefalingerne til brugerens præferencer.

4. **Præsenter rejseplanen for brugeren**
   - Del den foreslåede rejseplan med brugeren, så vedkommende kan gennemgå den.
   - Eksempel: "Her er et forslag til en rejseplan for din tur til Paris. Den indeholder flyoplysninger, hotelreservationer og en liste over anbefalede aktiviteter og restauranter. Fortæl mig, hvad du synes!"

5. **Indhent feedback**
   - Bed brugeren om feedback på den foreslåede rejseplan.
   - Eksempler: "Kan du lide flymulighederne?" "Passer hotellet til dine behov?" "Er der aktiviteter, du gerne vil tilføje eller fjerne?"

6. **Tilpas ud fra feedback**
   - Tilpas rejseplanen ud fra brugerens feedback.
   - Foretag de nødvendige ændringer af anbefalinger til fly, overnatningssteder og aktiviteter, så de passer bedre til brugerens præferencer.

7. **Endelig bekræftelse**
   - Præsenter den opdaterede rejseplan for brugeren til endelig bekræftelse.
   - Eksempel: "Jeg har foretaget ændringerne ud fra din feedback. Her er den opdaterede rejseplan. Ser alt godt ud?"

8. **Bestil og bekræft reservationer**
   - Når brugeren har godkendt rejseplanen, fortsætter du med at bestille fly, overnatningssteder og eventuelle planlagte aktiviteter.
   - Send bekræftelsesoplysninger til brugeren.

9. **Yd løbende support**
   - Vær til rådighed for at hjælpe brugeren med ændringer eller yderligere ønsker før og under rejsen.
   - Eksempel: "Hvis du har brug for yderligere hjælp under rejsen, er du velkommen til at kontakte mig når som helst!"

### Eksempel på interaktion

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

Lad os først begynde med at forstå forskellen mellem RAG-værktøjet og forudindlæsning af kontekst

![RAG vs. kontekstindlæsning](../../../translated_images/da/rag-vs-context.9eae588520c00921.webp)

### Retrieval-Augmented Generation (RAG)

RAG kombinerer et hentningssystem med en generativ model. Når der sendes en forespørgsel, henter hentningssystemet relevante dokumenter eller data fra en ekstern kilde, og de hentede oplysninger bruges til at udvide inputtet til den generative model. Det hjælper modellen med at generere mere nøjagtige og kontekstuelt relevante svar.

I et RAG-system henter agenten relevante oplysninger fra en vidensbase og bruger dem til at generere passende svar eller handlinger.

### Korrigerende RAG-tilgang

Den korrigerende RAG-tilgang fokuserer på at bruge RAG-teknikker til at rette fejl og forbedre AI-agenters nøjagtighed. Det indebærer:

1. **Promptteknik**: Brug af specifikke prompter til at vejlede agenten i at hente relevante oplysninger.
2. **Værktøj**: Implementering af algoritmer og mekanismer, der gør det muligt for agenten at evaluere relevansen af de hentede oplysninger og generere nøjagtige svar.
3. **Evaluering**: Løbende vurdering af agentens ydeevne og foretagelse af justeringer for at forbedre dens nøjagtighed og effektivitet.

#### Eksempel: Korrigerende RAG i en søgeagent

Forestil dig en søgeagent, der henter oplysninger fra internettet for at besvare brugerforespørgsler. Den korrigerende RAG-tilgang kan indebære:

1. **Promptteknik**: Formulering af søgeforespørgsler baseret på brugerens input.
2. **Værktøj**: Brug af algoritmer inden for naturlig sprogbehandling og maskinlæring til at rangere og filtrere søgeresultater.
3. **Evaluering**: Analyse af brugerfeedback for at identificere og rette unøjagtigheder i de hentede oplysninger.

### Korrigerende RAG i Travel Agent

Korrigerende RAG (Retrieval-Augmented Generation) forbedrer AI'ens evne til at hente og generere oplysninger, samtidig med at eventuelle unøjagtigheder korrigeres. Lad os se, hvordan Travel Agent kan bruge den korrigerende RAG-tilgang til at give mere nøjagtige og relevante rejseanbefalinger.

Det indebærer:

- **Promptteknik:** Brug af specifikke prompter til at vejlede agenten i at hente relevante oplysninger.
- **Værktøj:** Implementering af algoritmer og mekanismer, der gør det muligt for agenten at evaluere relevansen af de hentede oplysninger og generere nøjagtige svar.
- **Evaluering:** Løbende vurdering af agentens ydeevne og foretagelse af justeringer for at forbedre dens nøjagtighed og effektivitet.

#### Trin til implementering af korrigerende RAG i Travel Agent

1. **Indledende brugerinteraktion**
   - Travel Agent indsamler brugerens indledende præferencer, såsom destination, rejsedatoer, budget og interesser.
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

   - **Værktøj**: Travel Agent bruger algoritmer til at rangere og filtrere nye søgeresultater og lægger vægt på relevansen ud fra brugerens feedback.
     - Eksempel:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **Evaluering**: Travel Agent vurderer løbende relevansen og nøjagtigheden af sine anbefalinger ved at analysere brugerfeedback og foretage de nødvendige justeringer.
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

### Forudgående indlæsning af kontekst

Forudgående indlæsning af kontekst indebærer, at relevant kontekst eller baggrundsinformation indlæses i modellen, før en forespørgsel behandles. Det betyder, at modellen har adgang til disse oplysninger fra starten, hvilket kan hjælpe den med at generere mere velinformerede svar uden at skulle hente yderligere data undervejs.

Her er et forenklet eksempel på, hvordan en forudgående indlæsning af kontekst kunne se ud for en rejsebureautjeneste i Python:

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

1. **Initialisering (`__init__`-metoden)**: Klassen `TravelAgent` indlæser på forhånd en ordbog med oplysninger om populære rejsemål som Paris, Tokyo, New York og Sydney. Denne ordbog indeholder oplysninger som land, valuta, sprog og de vigtigste seværdigheder for hvert rejsemål.

2. **Hentning af oplysninger (`get_destination_info`-metoden)**: Når en bruger spørger om et bestemt rejsemål, henter metoden `get_destination_info` de relevante oplysninger fra den forudindlæste kontekstordbog.

Ved at indlæse konteksten på forhånd kan rejsebureauapplikationen hurtigt besvare brugerforespørgsler uden at skulle hente oplysningerne fra en ekstern kilde i realtid. Det gør applikationen mere effektiv og responsiv.

### Opstart af planen med et mål før iteration

At starte en plan med et mål indebærer, at man begynder med et klart formål eller et ønsket resultat for øje. Ved at definere målet på forhånd kan modellen bruge det som et ledende princip gennem hele den iterative proces. Det er med til at sikre, at hver iteration bringer processen tættere på det ønskede resultat, så den bliver mere effektiv og fokuseret.

Her er et eksempel på, hvordan du kan starte en rejseplan med et mål, før du itererer, for en rejsebureautjeneste i Python:

### Scenarie

En rejsebureauagent vil planlægge en skræddersyet ferie for en kunde. Målet er at lave en rejseplan, der maksimerer kundens tilfredshed på baggrund af kundens præferencer og budget.

### Trin

1. Definer kundens præferencer og budget.
2. Start den indledende plan ud fra disse præferencer.
3. Iterer for at finpudse planen og optimere den med henblik på kundens tilfredshed.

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

1. **Initialisering (`__init__`-metoden)**: Klassen `TravelAgent` initialiseres med en liste over mulige rejsemål, som hver har attributter som navn, pris og aktivitetstype.

2. **Opstart af planen (`bootstrap_plan`-metoden)**: Denne metode opretter en indledende rejseplan baseret på kundens præferencer og budget. Den gennemgår listen over rejsemål og føjer dem til planen, hvis de passer til kundens præferencer og holder sig inden for budgettet.

3. **Matchning af præferencer (`match_preferences`-metoden)**: Denne metode kontrollerer, om et rejsemål passer til kundens præferencer.

4. **Iteration af planen (`iterate_plan`-metoden)**: Denne metode finpudser den indledende plan ved at forsøge at erstatte hvert rejsemål i planen med et bedre match under hensyntagen til kundens præferencer og budgetbegrænsninger.

5. **Beregning af omkostninger (`calculate_cost`-metoden)**: Denne metode beregner de samlede omkostninger for den aktuelle plan, inklusive et eventuelt nyt rejsemål.

#### Eksempel på anvendelse

- **Indledende plan**: Rejsebureauagenten opretter en indledende plan baseret på kundens præferencer for sightseeing og et budget på 2000 $.
- **Finpudset plan**: Rejsebureauagenten itererer planen og optimerer den efter kundens præferencer og budget.

Ved at starte planen med et klart mål (f.eks. at maksimere kundetilfredsheden) og iterere for at finpudse den kan rejsebureauagenten lave en skræddersyet og optimeret rejseplan til kunden. Denne tilgang sikrer, at rejseplanen fra begyndelsen stemmer overens med kundens præferencer og budget, og at den forbedres med hver iteration.

### Udnyttelse af LLM'er til omrangering og scoring

Store sprogmodeller (LLM'er) kan bruges til omrangering og scoring ved at evaluere relevansen og kvaliteten af hentede dokumenter eller genererede svar. Sådan fungerer det:

**Hentning:** Det indledende hentningstrin finder et sæt kandidater af dokumenter eller svar på baggrund af forespørgslen.

**Omrangering:** LLM'en evaluerer disse kandidater og rangerer dem på ny ud fra deres relevans og kvalitet. Dette trin sikrer, at de mest relevante oplysninger af højeste kvalitet vises først.

**Scoring:** LLM'en tildeler hver kandidat en score, der afspejler dens relevans og kvalitet. Det hjælper med at vælge det bedste svar eller dokument til brugeren.

Ved at udnytte LLM'er til omrangering og scoring kan systemet give mere nøjagtige og kontekstuelt relevante oplysninger og dermed forbedre den samlede brugeroplevelse.

Her er et eksempel på, hvordan en rejsebureauagent kan bruge en stor sprogmodel (LLM) til at omrangere og score rejsemål ud fra brugerpræferencer i Python:

#### Scenarie – Rejser baseret på præferencer

En rejsebureauagent vil anbefale de bedste rejsemål til en kunde på baggrund af kundens præferencer. LLM'en hjælper med at omrangere og score rejsemålene for at sikre, at de mest relevante muligheder præsenteres.

#### Trin:

1. Indsaml brugerpræferencer.
2. Hent en liste over mulige rejsemål.
3. Brug LLM'en til at omrangere og score rejsemålene ud fra brugerpræferencerne.

Sådan kan du opdatere det forrige eksempel, så det bruger Azure OpenAI Services:

#### Krav

1. Du skal have et Azure-abonnement.
2. Opret en Azure OpenAI-ressource, og hent din API-nøgle.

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

#### Forklaring af koden – præferencevælger

1. **Initialisering**: Klassen `TravelAgent` initialiseres med en liste over mulige rejsemål, som hver har attributter som navn og beskrivelse.

2. **Hentning af anbefalinger (`get_recommendations`-metoden)**: Denne metode genererer en prompt til Azure OpenAI-tjenesten baseret på brugerens præferencer og sender en HTTP POST-anmodning til Azure OpenAI API'et for at hente omrangerede og scorede rejsemål.

3. **Generering af prompt (`generate_prompt`-metoden)**: Denne metode udformer en prompt til Azure OpenAI, der indeholder brugerens præferencer og listen over rejsemål. Prompten vejleder modellen i at omrangere og score rejsemålene på baggrund af de angivne præferencer.

4. **API-kald**: Biblioteket `requests` bruges til at sende en HTTP POST-anmodning til Azure OpenAI API-endpointet. Svaret indeholder de omrangerede og scorede rejsemål.

5. **Eksempel på anvendelse**: Rejsebureauagenten indsamler brugerpræferencer (f.eks. interesse for sightseeing og forskellige kulturer) og bruger Azure OpenAI-tjenesten til at hente omrangerede og scorede anbefalinger til rejsemål.

Sørg for at erstatte `your_azure_openai_api_key` med din faktiske Azure OpenAI API-nøgle og `https://your-endpoint.com/...` med den faktiske endpoint-URL for din Azure OpenAI-udrulning.

Ved at udnytte LLM'en til omrangering og scoring kan rejsebureauagenten give kunderne mere personlige og relevante rejseanbefalinger og dermed forbedre deres samlede oplevelse.

### RAG: Promptteknik kontra værktøj

Retrieval-Augmented Generation (RAG) kan både være en promptteknik og et værktøj i udviklingen af AI-agenter. Hvis du forstår forskellen mellem de to, kan du udnytte RAG mere effektivt i dine projekter.

#### RAG som promptteknik

**Hvad er det?**

- Som promptteknik indebærer RAG, at man formulerer specifikke forespørgsler eller prompts, der styrer hentningen af relevante oplysninger fra et stort korpus eller en database. Disse oplysninger bruges derefter til at generere svar eller handlinger.

**Sådan fungerer det:**

1. **Formuler prompts**: Opret velstrukturerede prompts eller forespørgsler ud fra den aktuelle opgave eller brugerens input.
2. **Hent oplysninger**: Brug prompts til at søge efter relevante data i en eksisterende vidensbase eller et datasæt.
3. **Generer svar**: Kombiner de hentede oplysninger med generative AI-modeller for at udarbejde et omfattende og sammenhængende svar.

**Eksempel fra et rejsebureau**:

- Brugerinput: "Jeg vil gerne besøge museer i Paris."
- Prompt: "Find de bedste museer i Paris."
- Hentede oplysninger: Oplysninger om Louvre, Musée d'Orsay osv.
- Genereret svar: "Her er nogle af de bedste museer i Paris: Louvre, Musée d'Orsay og Centre Pompidou."

#### RAG som værktøj

**Hvad er det?**

- Som værktøj er RAG et integreret system, der automatiserer hentnings- og genereringsprocessen. Det gør det nemmere for udviklere at implementere komplekse AI-funktioner uden manuelt at udforme prompts til hver forespørgsel.

**Sådan fungerer det:**

1. **Integration**: Integrer RAG i AI-agentens arkitektur, så den automatisk kan håndtere hentnings- og genereringsopgaverne.
2. **Automatisering**: Værktøjet håndterer hele processen, fra modtagelse af brugerinput til generering af det endelige svar, uden at det kræver eksplicitte prompts til hvert trin.
3. **Effektivitet**: Forbedrer agentens ydeevne ved at strømline hentnings- og genereringsprocessen, så svarene bliver hurtigere og mere nøjagtige.

**Eksempel fra et rejsebureau**:

- Brugerinput: "Jeg vil gerne besøge museer i Paris."
- RAG-værktøj: Henter automatisk oplysninger om museer og genererer et svar.
- Genereret svar: "Her er nogle af de bedste museer i Paris: Louvre, Musée d'Orsay og Centre Pompidou."

### Sammenligning

| Aspekt                 | Promptteknik                                                | Værktøj                                                |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **Manuel kontra automatisk**| Manuel formulering af prompts til hver forespørgsel.               | Automatiseret hentnings- og genereringsproces.       |
| **Kontrol**            | Giver større kontrol over hentningsprocessen.             | Strømliner og automatiserer hentning og generering.|
| **Fleksibilitet**        | Muliggør tilpassede prompts baseret på specifikke behov.      | Mere effektivt til implementeringer i stor skala.       |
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

Evaluering af relevans er et afgørende aspekt af AI-agenters ydeevne. Den sikrer, at de oplysninger, agenten henter og genererer, er passende, nøjagtige og nyttige for brugeren. Lad os se nærmere på, hvordan man evaluerer relevans i AI-agenter, herunder praktiske eksempler og teknikker.

#### Centrale begreber i evaluering af relevans

1. **Kontekstbevidsthed**:
   - Agenten skal forstå konteksten for brugerens forespørgsel for at kunne hente og generere relevante oplysninger.
   - Eksempel: Hvis en bruger spørger efter "de bedste restauranter i Paris", bør agenten tage højde for brugerens præferencer, såsom køkkentype og budget.

2. **Nøjagtighed**:
   - Oplysningerne fra agenten bør være faktuelt korrekte og opdaterede.
   - Eksempel: Anbefal restauranter, der har åbent nu og gode anmeldelser, frem for forældede eller lukkede muligheder.

3. **Brugerhensigt**:
   - Agenten bør udlede brugerens hensigt med forespørgslen for at kunne give de mest relevante oplysninger.
   - Eksempel: Hvis en bruger spørger efter "budgetvenlige hoteller", bør agenten prioritere overkommelige muligheder.

4. **Feedbackloop**:
   - Kontinuerlig indsamling og analyse af brugerfeedback hjælper agenten med at forbedre sin proces for relevansevaluering.
   - Eksempel: Indarbejd brugervurderinger og feedback på tidligere anbefalinger for at forbedre fremtidige svar.

#### Praktiske teknikker til evaluering af relevans

1. **Relevansscoring**:
   - Tildel hvert hentet element en relevansscore ud fra, hvor godt det matcher brugerens forespørgsel og præferencer.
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
   - Filtrer irrelevante elementer fra, og ranger de resterende ud fra deres relevansscore.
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
   - Indsaml brugerfeedback på de givne anbefalinger, og brug den til at justere fremtidige relevansevalueringer.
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

#### Eksempel: Evaluering af relevans i en rejsebureauagent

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

Søgning efter hensigt indebærer, at man forstår og fortolker det underliggende formål eller mål med en brugers forespørgsel for at hente og generere de mest relevante og nyttige oplysninger. Denne tilgang går videre end blot at matche nøgleord og fokuserer på at forstå brugerens faktiske behov og kontekst.

#### Centrale begreber i søgning efter hensigt

1. **Forståelse af brugerhensigt**:
   - Brugerhensigt kan inddeles i tre hovedtyper: informationssøgning, navigation og transaktion.
     - **Informationssøgning**: Brugeren søger oplysninger om et emne (f.eks. "Hvad er de bedste museer i Paris?").
     - **Navigation**: Brugeren vil navigere til et bestemt websted eller en bestemt side (f.eks. "Louvre-museets officielle websted").
     - **Transaktion**: Brugeren vil gennemføre en transaktion, f.eks. bestille en flyrejse eller foretage et køb (f.eks. "Bestil en flyrejse til Paris").

2. **Kontekstbevidsthed**:
   - Analyse af konteksten for brugerens forespørgsel hjælper med at identificere brugerens hensigt nøjagtigt. Det indebærer blandt andet at tage højde for tidligere interaktioner, brugerpræferencer og de specifikke detaljer i den aktuelle forespørgsel.

3. **Natural Language Processing (NLP)**:
   - NLP-teknikker bruges til at forstå og fortolke de forespørgsler på naturligt sprog, som brugerne indsender. Det omfatter opgaver som entitetsgenkendelse, sentimentanalyse og fortolkning af forespørgsler.

4. **Personalisering**:
   - Personalisering af søgeresultaterne ud fra brugerens historik, præferencer og feedback øger relevansen af de hentede oplysninger.

#### Praktisk eksempel: Søgning efter hensigt i en rejsebureauagent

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

5. **Eksempel på anvendelse**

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

## 4. Generering af kode som et værktøj

Kodegenererende agenter bruger AI-modeller til at skrive og udføre kode, løse komplekse problemer og automatisere opgaver.

### Kodegenererende agenter

Kodegenererende agenter bruger generative AI-modeller til at skrive og udføre kode. Disse agenter kan løse komplekse problemer, automatisere opgaver og give værdifuld indsigt ved at generere og køre kode på forskellige programmeringssprog.

#### Praktiske anvendelser

1. **Automatisk kodegenerering**: Generer kodestykker til specifikke opgaver, f.eks. dataanalyse, webscraping eller maskinlæring.
2. **SQL som RAG**: Brug SQL-forespørgsler til at hente og manipulere data fra databaser.
3. **Problemløsning**: Opret og udfør kode for at løse specifikke problemer, f.eks. optimere algoritmer eller analysere data.

#### Eksempel: Kodegenererende agent til dataanalyse

Forestil dig, at du designer en kodegenererende agent. Sådan kan den fungere:

1. **Opgave**: Analysér et datasæt for at identificere tendenser og mønstre.
2. **Trin**:
   - Indlæs datasættet i et dataanalyseværktøj.
   - Generer SQL-forespørgsler for at filtrere og aggregere dataene.
   - Udfør forespørgslerne, og hent resultaterne.
   - Brug resultaterne til at generere visualiseringer og indsigt.
3. **Nødvendige ressourcer**: Adgang til datasættet, dataanalyseværktøjer og SQL-funktioner.
4. **Erfaring**: Brug tidligere analyseresultater til at forbedre nøjagtigheden og relevansen af fremtidige analyser.

### Eksempel: Kodegenererende rejseagent

I dette eksempel designer vi en kodegenererende agent, rejseagenten, der skal hjælpe brugere med at planlægge deres rejser ved at generere og udføre kode. Denne agent kan håndtere opgaver som at hente rejsemuligheder, filtrere resultater og udarbejde en rejseplan ved hjælp af generativ AI.

#### Oversigt over den kodegenererende agent

1. **Indsamling af brugerpræferencer**: Indsamler brugerinput såsom destination, rejsedatoer, budget og interesser.
2. **Generering af kode til datahentning**: Genererer kodestykker til at hente data om flyrejser, hoteller og seværdigheder.
3. **Udførelse af genereret kode**: Kører den genererede kode for at hente oplysninger i realtid.
4. **Generering af rejseplan**: Samler de hentede data i en personlig rejseplan.
5. **Tilpasning baseret på feedback**: Modtager brugerfeedback og genererer om nødvendigt kode igen for at forfine resultaterne.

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

4. **Generering af rejseplan**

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

5. **Tilpasning baseret på feedback**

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

At basere processen på tabellens skema kan bestemt forbedre genereringen af forespørgsler ved at udnytte miljøbevidsthed og ræsonnement.

Her er et eksempel på, hvordan det kan gøres:

1. **Forståelse af skemaet**: Systemet forstår tabellens skema og bruger disse oplysninger som grundlag for genereringen af forespørgsler.
2. **Tilpasning baseret på feedback**: Systemet justerer brugerpræferencer baseret på feedback og vurderer, hvilke felter i skemaet der skal opdateres.
3. **Generering og udførelse af forespørgsler**: Systemet genererer og udfører forespørgsler for at hente opdaterede fly- og hoteldata baseret på de nye præferencer.

Her er et opdateret Python-kodeeksempel, der indeholder disse begreber:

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

#### Forklaring - Booking baseret på feedback

1. **Skemabevidsthed**: Ordbogen `schema` definerer, hvordan præferencer skal justeres baseret på feedback. Den indeholder felter som `favorites` og `avoid` med tilsvarende justeringer.
2. **Justering af præferencer (`adjust_based_on_feedback`-metoden)**: Denne metode justerer præferencer baseret på brugerfeedback og skemaet.
3. **Miljøbaserede justeringer (`adjust_based_on_environment`-metoden)**: Denne metode tilpasser justeringerne baseret på skemaet og feedback.
4. **Generering og udførelse af forespørgsler**: Systemet genererer kode til at hente opdaterede fly- og hoteldata baseret på de justerede præferencer og simulerer udførelsen af disse forespørgsler.
5. **Generering af rejseplan**: Systemet opretter en opdateret rejseplan baseret på de nye data om fly, hoteller og seværdigheder.

Ved at gøre systemet miljøbevidst og lade det ræsonnere ud fra skemaet kan det generere mere nøjagtige og relevante forespørgsler, hvilket fører til bedre rejseanbefalinger og en mere personlig brugeroplevelse.

### Brug af SQL som en RAG-teknik (Retrieval-Augmented Generation)

SQL (Structured Query Language) er et effektivt værktøj til at interagere med databaser. Når SQL bruges som en del af en RAG-tilgang (Retrieval-Augmented Generation), kan det hente relevante data fra databaser, som kan bruges til at informere og generere svar eller handlinger i AI-agenter. Lad os undersøge, hvordan SQL kan bruges som en RAG-teknik i forbindelse med rejseagenten.

#### Nøglebegreber

1. **Databaseinteraktion**:
   - SQL bruges til at forespørge databaser, hente relevante oplysninger og manipulere data.
   - Eksempel: Hentning af flyoplysninger, hoteloplysninger og seværdigheder fra en rejsedatabase.

2. **Integration med RAG**:
   - SQL-forespørgsler genereres på baggrund af brugerinput og -præferencer.
   - De hentede data bruges derefter til at generere personlige anbefalinger eller handlinger.

3. **Dynamisk generering af forespørgsler**:
   - AI-agenten genererer dynamiske SQL-forespørgsler baseret på konteksten og brugerens behov.
   - Eksempel: Tilpasning af SQL-forespørgsler for at filtrere resultater ud fra budget, datoer og interesser.

#### Anvendelser

- **Automatisk kodegenerering**: Generer kodestykker til specifikke opgaver.
- **SQL som RAG**: Brug SQL-forespørgsler til at manipulere data.
- **Problemløsning**: Opret og udfør kode for at løse problemer.

**Eksempel**:
En dataanalyseagent:

1. **Opgave**: Analysér et datasæt for at finde tendenser.
2. **Trin**:
   - Indlæs datasættet.
   - Generer SQL-forespørgsler for at filtrere data.
   - Udfør forespørgslerne, og hent resultaterne.
   - Generer visualiseringer og indsigt.
3. **Ressourcer**: Adgang til datasættet, SQL-funktioner.
4. **Erfaring**: Brug tidligere resultater til at forbedre fremtidige analyser.

#### Praktisk eksempel: Brug af SQL i rejseagenten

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

3. **Forespørgsel efter seværdigheder**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

Ved at udnytte SQL som en del af RAG-teknikken (Retrieval-Augmented Generation) kan AI-agenter som rejseagenten dynamisk hente og bruge relevante data til at give nøjagtige og personlige anbefalinger.

### Eksempel på metakognition

For at demonstrere en implementering af metakognition kan vi oprette en enkel agent, der *reflekterer over sin beslutningsproces*, mens den løser et problem. I dette eksempel bygger vi et system, hvor en agent forsøger at optimere valget af et hotel, men derefter evaluerer sit eget ræsonnement og tilpasser sin strategi, når den begår fejl eller træffer mindre optimale valg.

Vi simulerer dette med et grundlæggende eksempel, hvor agenten vælger hoteller ud fra en kombination af pris og kvalitet, men den vil "reflektere" over sine beslutninger og tilpasse sig derefter.

#### Sådan illustrerer dette metakognition:

1. **Indledende beslutning**: Agenten vælger det billigste hotel uden at forstå, hvordan det påvirker kvaliteten.
2. **Refleksion og evaluering**: Efter det første valg undersøger agenten ved hjælp af brugerfeedback, om hotellet er et "dårligt" valg. Hvis den finder ud af, at hotellets kvalitet var for lav, reflekterer den over sit ræsonnement.
3. **Tilpasning af strategi**: Agenten tilpasser sin strategi på baggrund af sin refleksion og skifter fra "billigste" til "højeste_kvalitet", hvilket forbedrer dens beslutningsproces i fremtidige iterationer.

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
- Tilpasse sin strategi på baggrund af denne refleksion, dvs. metakognition i praksis.

Dette er en enkel form for metakognition, hvor systemet kan tilpasse sin ræsonneringsproces ud fra intern feedback.

### Konklusion

Metakognition er et effektivt værktøj, der kan forbedre AI-agenters funktioner betydeligt. Ved at indarbejde metakognitive processer kan du designe agenter, der er mere intelligente, tilpasningsdygtige og effektive. Brug de yderligere ressourcer til at udforske den fascinerende verden af metakognition i AI-agenter nærmere.

### Har du flere spørgsmål om designmønsteret for metakognition?

Deltag i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for at møde andre kursister, deltage i spørgetimer og få svar på dine spørgsmål om AI-agenter.

## Forrige lektion

[Designmønster for multiagenter](../08-multi-agent/README.md)

## Næste lektion

[AI-agenter i produktion](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->