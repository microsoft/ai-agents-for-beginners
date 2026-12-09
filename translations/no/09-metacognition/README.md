[![Multi-Agent Design](../../../translated_images/no/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(Klikk på bildet ovenfor for å se videoen av denne leksjonen)_
# Metakognisjon i AI-agenter

## Introduksjon

[Python-notatboken](./code_samples/09-python-agent-framework.ipynb) kjører i et Foundry-prosjekt ved hjelp av CLI-påloggingen din. Følg [kursoppsettet](../00-course-setup/README.md#verify-your-setup); API-nøkkelen som vises i et separat eksempel nedenfor, er ikke nødvendig for notatboken.

Velkommen til leksjonen om metakognisjon i AI-agenter! Dette kapittelet er laget for nybegynnere som er nysgjerrige på hvordan AI-agenter kan tenke over sine egne tankeprosesser. Når du er ferdig med leksjonen, vil du forstå sentrale begreper og være rustet med praktiske eksempler på hvordan du kan bruke metakognisjon i utformingen av AI-agenter.

## Læringsmål

Når du har fullført denne leksjonen, vil du kunne:

1. Forstå konsekvensene av resonneringssløyfer i agentdefinisjoner.
2. Bruke planleggings- og evalueringsteknikker for å hjelpe selvkorrigerende agenter.
3. Lage dine egne agenter som kan manipulere kode for å utføre oppgaver.

## Introduksjon til metakognisjon

Metakognisjon viser til kognitive prosesser på høyere nivå som innebærer å tenke over sin egen tenkning. For AI-agenter betyr dette å kunne evaluere og justere handlingene sine basert på selvinnsikt og tidligere erfaringer. Metakognisjon, eller «å tenke over tenkningen», er et viktig begrep i utviklingen av agentiske AI-systemer. Det innebærer at AI-systemer er bevisste på sine egne interne prosesser og kan overvåke, regulere og tilpasse atferden sin deretter. Litt som når vi leser rommet eller ser på et problem. Denne selvinnsikten kan hjelpe AI-systemer med å ta bedre beslutninger, oppdage feil og forbedre ytelsen over tid – og knytter seg igjen til Turing-testen og debatten om hvorvidt AI kommer til å ta over.

I sammenheng med agentiske AI-systemer kan metakognisjon bidra til å håndtere flere utfordringer, for eksempel:
- Åpenhet: Sikre at AI-systemer kan forklare resonnementene og beslutningene sine.
- Resonnering: Forbedre AI-systemers evne til å syntetisere informasjon og ta velbegrunnede beslutninger.
- Tilpasning: La AI-systemer tilpasse seg nye miljøer og endrede forhold.
- Persepsjon: Forbedre AI-systemers nøyaktighet når de gjenkjenner og tolker data fra omgivelsene.

### Hva er metakognisjon?

Metakognisjon, eller «å tenke over tenkningen», er en kognitiv prosess på høyere nivå som innebærer selvinnsikt og selvregulering av ens egne kognitive prosesser. Innen AI gjør metakognisjon det mulig for agenter å evaluere og tilpasse strategiene og handlingene sine, noe som fører til bedre evne til problemløsning og beslutningstaking. Ved å forstå metakognisjon kan du utforme AI-agenter som ikke bare er mer intelligente, men også mer tilpasningsdyktige og effektive. Med ekte metakognisjon ville du sett AI-en eksplisitt resonnere over sin egen resonnering.

Eksempel: «Jeg prioriterte billigere flyreiser fordi … Jeg går kanskje glipp av direktefly, så la meg sjekke på nytt.».
Holder oversikt over hvordan eller hvorfor den valgte en bestemt rute.
- Legger merke til at den gjorde feil fordi den stolte for mye på brukerens preferanser fra forrige gang, og endrer derfor beslutningsstrategien sin – ikke bare den endelige anbefalingen.
- Oppdager mønstre som «Når jeg ser at brukeren sier «for folksomt», bør jeg ikke bare fjerne enkelte attraksjoner, men også tenke over om metoden min for å velge «de beste attraksjonene» er mangelfull når jeg alltid rangerer etter popularitet.»

### Betydningen av metakognisjon i AI-agenter

Metakognisjon spiller en avgjørende rolle i utformingen av AI-agenter av flere grunner:

![Betydningen av metakognisjon](../../../translated_images/no/importance-of-metacognition.b381afe9aae352f7.webp)

- Selvrefleksjon: Agenter kan vurdere sin egen ytelse og identifisere områder som kan forbedres.
- Tilpasningsevne: Agenter kan endre strategiene sine basert på tidligere erfaringer og endringer i omgivelsene.
- Feilretting: Agenter kan oppdage og rette feil autonomt, noe som gir mer nøyaktige resultater.
- Ressursstyring: Agenter kan optimalisere bruken av ressurser, som tid og datakraft, ved å planlegge og evaluere handlingene sine.

## Komponenter i en AI-agent

Før vi går nærmere inn på metakognitive prosesser, er det viktig å forstå de grunnleggende komponentene i en AI-agent. En AI-agent består vanligvis av:

- Persona: Agentens personlighet og egenskaper, som bestemmer hvordan den samhandler med brukere.
- Verktøy: Agentens funksjoner og muligheter.
- Ferdigheter: Kunnskapen og ekspertisen agenten har.

Disse komponentene arbeider sammen for å skape en «ekspertiseenhet» som kan utføre bestemte oppgaver.

**Eksempel**:
Tenk deg en reiseagenttjeneste som ikke bare planlegger ferien din, men også justerer kursen basert på sanntidsdata og tidligere erfaringer fra kundereiser.

### Eksempel: Metakognisjon i en reiseagenttjeneste

Tenk deg at du utformer en AI-drevet reiseagenttjeneste. Denne agenten, «Travel Agent», hjelper brukere med å planlegge feriene sine. For å ta i bruk metakognisjon må Travel Agent evaluere og justere handlingene sine basert på selvinnsikt og tidligere erfaringer. Slik kan metakognisjon spille en rolle:

#### Gjeldende oppgave

Den gjeldende oppgaven er å hjelpe en bruker med å planlegge en reise til Paris.

#### Trinn for å fullføre oppgaven

1. **Innhent brukerens preferanser**: Spør brukeren om reisedatoer, budsjett, interesser (f.eks. museer, mat, shopping) og eventuelle spesifikke behov.
2. **Hent informasjon**: Søk etter flyalternativer, overnattingssteder, attraksjoner og restauranter som passer til brukerens preferanser.
3. **Lag anbefalinger**: Lag en personlig reiserute med flyinformasjon, hotellbestillinger og forslag til aktiviteter.
4. **Juster basert på tilbakemeldinger**: Be brukeren om tilbakemeldinger på anbefalingene, og gjør nødvendige justeringer.

#### Nødvendige ressurser

- Tilgang til databaser for bestilling av flyreiser og hoteller.
- Informasjon om attraksjoner og restauranter i Paris.
- Data om tilbakemeldinger fra brukere etter tidligere samhandlinger.

#### Erfaring og selvrefleksjon

Travel Agent bruker metakognisjon til å evaluere ytelsen sin og lære av tidligere erfaringer. For eksempel:

1. **Analyse av brukertilbakemeldinger**: Travel Agent gjennomgår tilbakemeldinger fra brukere for å finne ut hvilke anbefalinger de likte, og hvilke de ikke likte. Den justerer framtidige forslag deretter.
2. **Tilpasningsevne**: Hvis en bruker tidligere har sagt at hen ikke liker steder med mange mennesker, vil Travel Agent i framtiden unngå å anbefale populære turiststeder i rushtiden.
3. **Feilretting**: Hvis Travel Agent gjorde en feil med en tidligere bestilling, for eksempel ved å foreslå et hotell som var fullbooket, lærer den seg å sjekke tilgjengeligheten grundigere før den kommer med anbefalinger.

#### Praktisk utviklereksempel

Her er et forenklet eksempel på hvordan koden til Travel Agent kan se ut når den bruker metakognisjon:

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

#### Hvorfor metakognisjon er viktig

- **Selvrefleksjon**: Agenter kan analysere ytelsen sin og identifisere områder som kan forbedres.
- **Tilpasningsevne**: Agenter kan endre strategier basert på tilbakemeldinger og endrede forhold.
- **Feilretting**: Agenter kan oppdage og rette feil autonomt.
- **Ressursstyring**: Agenter kan optimalisere bruken av ressurser, som tid og datakraft.

Ved å ta i bruk metakognisjon kan Travel Agent gi mer personlige og nøyaktige reiseanbefalinger og dermed forbedre den samlede brukeropplevelsen.

---

## 2. Planlegging i agenter

Planlegging er en kritisk del av hvordan AI-agenter oppfører seg. Det innebærer å skissere trinnene som trengs for å nå et mål, med hensyn til gjeldende situasjon, ressurser og mulige hindringer.

### Elementer i planlegging

- **Gjeldende oppgave**: Definer oppgaven tydelig.
- **Trinn for å fullføre oppgaven**: Del oppgaven opp i håndterbare trinn.
- **Nødvendige ressurser**: Identifiser nødvendige ressurser.
- **Erfaring**: Bruk tidligere erfaringer som grunnlag for planleggingen.

**Eksempel**:
Her er trinnene Travel Agent må følge for å hjelpe en bruker med å planlegge reisen på en effektiv måte:

### Trinn for Travel Agent

1. **Innhent brukerens preferanser**
   - Be brukeren om informasjon om reisedatoer, budsjett, interesser og eventuelle spesifikke behov.
   - Eksempler: «Når planlegger du å reise?» «Hva er budsjettintervallet ditt?» «Hvilke aktiviteter liker du å gjøre på ferie?»

2. **Hent informasjon**
   - Søk etter relevante reisemuligheter basert på brukerens preferanser.
   - **Flyreiser**: Se etter tilgjengelige flyreiser innenfor brukerens budsjett og på de foretrukne reisedatoene.
   - **Overnatting**: Finn hoteller eller utleieboliger som passer til brukerens preferanser når det gjelder beliggenhet, pris og fasiliteter.
   - **Attraksjoner og restauranter**: Identifiser populære attraksjoner, aktiviteter og spisesteder som samsvarer med brukerens interesser.

3. **Lag anbefalinger**
   - Sett sammen den hentede informasjonen til en personlig reiserute.
   - Oppgi detaljer som flyalternativer, hotellbestillinger og forslag til aktiviteter, og sørg for at anbefalingene er tilpasset brukerens preferanser.

4. **Presenter reiseruten for brukeren**
   - Del den foreslåtte reiseruten med brukeren, slik at hen kan gjennomgå den.
   - Eksempel: «Her er et forslag til reiserute for turen din til Paris. Den inneholder flyinformasjon, hotellbestillinger og en liste over anbefalte aktiviteter og restauranter. Fortell meg gjerne hva du synes!»

5. **Innhent tilbakemeldinger**
   - Be brukeren om tilbakemeldinger på den foreslåtte reiseruten.
   - Eksempler: «Liker du flyalternativene?» «Passer hotellet for behovene dine?» «Er det noen aktiviteter du vil legge til eller fjerne?»

6. **Juster basert på tilbakemeldinger**
   - Endre reiseruten basert på tilbakemeldingene fra brukeren.
   - Gjør nødvendige endringer i forslagene til flyreiser, overnatting og aktiviteter, slik at de passer bedre til brukerens preferanser.

7. **Endelig bekreftelse**
   - Presenter den oppdaterte reiseruten for brukeren, slik at hen kan bekrefte den endelig.
   - Eksempel: «Jeg har gjort endringene basert på tilbakemeldingene dine. Her er den oppdaterte reiseruten. Ser alt bra ut?»

8. **Bestill og bekreft reservasjoner**
   - Når brukeren har godkjent reiseruten, går du videre med å bestille flyreiser, overnatting og eventuelle planlagte aktiviteter.
   - Send bekreftelsesdetaljene til brukeren.

9. **Gi løpende støtte**
   - Vær tilgjengelig for å hjelpe brukeren med eventuelle endringer eller andre forespørsler før og under reisen.
   - Eksempel: «Hvis du trenger mer hjelp under reisen, er det bare å kontakte meg når som helst!»

### Eksempel på samhandling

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

Først skal vi begynne med å forstå forskjellen mellom et RAG-verktøy og forhåndslasting av kontekst.

![RAG kontra kontekstlasting](../../../translated_images/no/rag-vs-context.9eae588520c00921.webp)

### Generering med utvidet informasjonsinnhenting (RAG)

RAG kombinerer et system for informasjonsinnhenting med en generativ modell. Når en forespørsel sendes, henter systemet for informasjonsinnhenting relevante dokumenter eller data fra en ekstern kilde, og denne informasjonen brukes til å utvide inndataene til den generative modellen. Dette hjelper modellen med å generere mer nøyaktige og kontekstuelt relevante svar.

I et RAG-system henter agenten relevant informasjon fra en kunnskapsbase og bruker den til å generere passende svar eller handlinger.

### Tilnærming med korrigerende RAG

Tilnærmingen med korrigerende RAG fokuserer på å bruke RAG-teknikker til å rette feil og forbedre nøyaktigheten til AI-agenter. Dette innebærer:

1. **Spørringsteknikk**: Bruke bestemte spørringer for å veilede agenten i å hente relevant informasjon.
2. **Verktøy**: Implementere algoritmer og mekanismer som gjør det mulig for agenten å vurdere hvor relevant den innhentede informasjonen er, og generere nøyaktige svar.
3. **Evaluering**: Kontinuerlig vurdere agentens ytelse og gjøre justeringer for å forbedre nøyaktigheten og effektiviteten.

#### Eksempel: Korrigerende RAG i en søkeagent

Tenk deg en søkeagent som henter informasjon fra nettet for å svare på brukerforespørsler. Tilnærmingen med korrigerende RAG kan innebære:

1. **Spørringsteknikk**: Utforme søkespørringer basert på brukerens inndata.
2. **Verktøy**: Bruke algoritmer for naturlig språkbehandling og maskinlæring til å rangere og filtrere søkeresultater.
3. **Evaluering**: Analysere tilbakemeldinger fra brukere for å identifisere og rette unøyaktigheter i den innhentede informasjonen.

### Korrigerende RAG i Travel Agent

Korrigerende RAG (generering med utvidet informasjonsinnhenting) forbedrer en AIs evne til å hente og generere informasjon, samtidig som eventuelle unøyaktigheter rettes. La oss se hvordan Travel Agent kan bruke tilnærmingen med korrigerende RAG til å gi mer nøyaktige og relevante reiseanbefalinger.

Dette innebærer:

- **Spørringsteknikk:** Bruke bestemte spørringer for å veilede agenten i å hente relevant informasjon.
- **Verktøy:** Implementere algoritmer og mekanismer som gjør det mulig for agenten å vurdere hvor relevant den innhentede informasjonen er, og generere nøyaktige svar.
- **Evaluering:** Kontinuerlig vurdere agentens ytelse og gjøre justeringer for å forbedre nøyaktigheten og effektiviteten.

#### Trinn for å implementere korrigerende RAG i Travel Agent

1. **Første samhandling med brukeren**
   - Travel Agent innhenter brukerens innledende preferanser, for eksempel reisemål, reisedatoer, budsjett og interesser.
   - Eksempel:

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. **Innhenting av informasjon**
   - Travel Agent henter informasjon om flyreiser, overnatting, attraksjoner og restauranter basert på brukerens preferanser.
   - Eksempel:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **Lage de første anbefalingene**
   - Travel Agent bruker den innhentede informasjonen til å lage en personlig reiserute.
   - Eksempel:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **Innhente tilbakemeldinger fra brukeren**
   - Travel Agent ber brukeren om tilbakemelding på de første anbefalingene.
   - Eksempel:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **Korrigerende RAG-prosess**
   - **Spørringsteknikk**: Travel Agent utformer nye søkespørringer basert på tilbakemeldingene fra brukeren.
     - Eksempel:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **Verktøy**: Travel Agent bruker algoritmer til å rangere og filtrere nye søkeresultater, med vekt på relevans basert på tilbakemeldingene fra brukeren.
     - Eksempel:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **Evaluering**: Travel Agent vurderer kontinuerlig relevansen og nøyaktigheten til anbefalingene sine ved å analysere tilbakemeldinger fra brukeren og gjøre nødvendige justeringer.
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

Her er et forenklet Python-kodeeksempel som bruker tilnærmingen med korrigerende RAG i Travel Agent:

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

### Forhåndslasting av kontekst

Forhåndslasting av kontekst innebærer å laste relevant kontekst eller bakgrunnsinformasjon inn i modellen før en forespørsel behandles. Det betyr at modellen har tilgang til denne informasjonen fra starten av, noe som kan hjelpe den med å generere mer velinformerte svar uten å måtte hente inn flere data underveis.

Her er et forenklet eksempel på hvordan forhåndslasting av kontekst kan se ut for en reiseagentapplikasjon i Python:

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

1. **Initialisering (`__init__`-metoden)**: Klassen `TravelAgent` forhåndslaster en ordbok som inneholder informasjon om populære reisemål som Paris, Tokyo, New York og Sydney. Denne ordboken inneholder informasjon om blant annet land, valuta, språk og store attraksjoner for hvert reisemål.

2. **Henting av informasjon (`get_destination_info`-metoden)**: Når en bruker spør om et bestemt reisemål, henter metoden `get_destination_info` den relevante informasjonen fra den forhåndslastede kontekstordboken.

Ved å forhåndslaste konteksten kan reiseagentapplikasjonen raskt svare på brukerforespørsler uten å måtte hente denne informasjonen fra en ekstern kilde i sanntid. Dette gjør applikasjonen mer effektiv og responsiv.

### Starte planen med et mål før iterering

Å starte en plan med et mål innebærer å begynne med et tydelig formål eller ønsket resultat i tankene. Ved å definere dette målet på forhånd kan modellen bruke det som en ledetråd gjennom hele den iterative prosessen. Dette bidrar til å sikre at hver iterasjon kommer nærmere det ønskede resultatet, slik at prosessen blir mer effektiv og målrettet.

Her er et eksempel på hvordan du kan starte en reiseplan med et mål før iterering for en reiseagent i Python:

### Scenario

En reiseagent ønsker å planlegge en tilpasset ferie for en klient. Målet er å lage en reiserute som maksimerer klientens tilfredshet basert på klientens preferanser og budsjett.

### Fremgangsmåte

1. Definer klientens preferanser og budsjett.
2. Start den første planen basert på disse preferansene.
3. Iterer for å forbedre planen og optimalisere den med tanke på klientens tilfredshet.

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

#### Forklaring av koden

1. **Initialisering (`__init__`-metoden)**: Klassen `TravelAgent` initialiseres med en liste over mulige reisemål, der hvert reisemål har attributter som navn, kostnad og aktivitetstype.

2. **Starte planen (`bootstrap_plan`-metoden)**: Denne metoden oppretter en første reiseplan basert på klientens preferanser og budsjett. Den går gjennom listen over reisemål og legger dem til i planen hvis de samsvarer med klientens preferanser og passer innenfor budsjettet.

3. **Samsvar med preferanser (`match_preferences`-metoden)**: Denne metoden sjekker om et reisemål samsvarer med klientens preferanser.

4. **Iterere planen (`iterate_plan`-metoden)**: Denne metoden forbedrer den første planen ved å prøve å erstatte hvert reisemål i planen med et bedre alternativ, samtidig som klientens preferanser og budsjettbegrensninger tas i betraktning.

5. **Beregne kostnad (`calculate_cost`-metoden)**: Denne metoden beregner den samlede kostnaden for den gjeldende planen, inkludert et eventuelt nytt reisemål.

#### Eksempel på bruk

- **Første plan**: Reiseagenten lager en første plan basert på klientens preferanser for sightseeing og et budsjett på $2000.
- **Forbedret plan**: Reiseagenten itererer planen og optimaliserer den etter klientens preferanser og budsjett.

Ved å starte planen med et tydelig mål (f.eks. å maksimere klientens tilfredshet) og iterere for å forbedre planen kan reiseagenten lage en tilpasset og optimalisert reiserute for klienten. Denne tilnærmingen sikrer at reiseplanen samsvarer med klientens preferanser og budsjett fra starten av, og at den forbedres for hver iterasjon.

### Bruke LLM til omrangering og poenggiving

Store språkmodeller (LLM-er) kan brukes til omrangering og poenggiving ved å evaluere relevansen og kvaliteten på hentede dokumenter eller genererte svar. Slik fungerer det:

**Henting:** Det første hentetrinnet henter et sett med kandidater til dokumenter eller svar basert på forespørselen.

**Omrangering:** LLM-en evaluerer disse kandidatene og rangerer dem på nytt basert på relevans og kvalitet. Dette trinnet sikrer at den mest relevante informasjonen av høyest kvalitet presenteres først.

**Poenggiving:** LLM-en gir hver kandidat en poengsum som gjenspeiler relevansen og kvaliteten. Dette bidrar til å velge det beste svaret eller dokumentet for brukeren.

Ved å bruke LLM-er til omrangering og poenggiving kan systemet gi mer nøyaktig og kontekstuelt relevant informasjon, noe som forbedrer den samlede brukeropplevelsen.

Her er et eksempel på hvordan en reiseagent kan bruke en stor språkmodell (LLM) til å rangere reisemål på nytt og gi dem poeng basert på brukerpreferanser i Python:

#### Scenario – reiser basert på preferanser

En reiseagent ønsker å anbefale de beste reisemålene til en klient basert på klientens preferanser. LLM-en skal bidra til å rangere reisemålene på nytt og gi dem poeng, slik at de mest relevante alternativene presenteres.

#### Fremgangsmåte:

1. Samle inn brukerpreferanser.
2. Hent en liste over mulige reisemål.
3. Bruk LLM-en til å rangere reisemålene på nytt og gi dem poeng basert på brukerpreferansene.

Slik kan du oppdatere det forrige eksemplet for å bruke Azure OpenAI Services:

#### Krav

1. Du må ha et Azure-abonnement.
2. Opprett en Azure OpenAI-ressurs og hent API-nøkkelen din.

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

#### Forklaring av koden – Preference Booker

1. **Initialisering**: Klassen `TravelAgent` initialiseres med en liste over mulige reisemål, som hver har attributter som navn og beskrivelse.

2. **Hente anbefalinger (`get_recommendations`-metoden)**: Denne metoden genererer en ledetekst for Azure OpenAI-tjenesten basert på brukerens preferanser og sender en HTTP POST-forespørsel til Azure OpenAI API for å hente omrangerte reisemål med poeng.

3. **Generere ledetekst (`generate_prompt`-metoden)**: Denne metoden setter sammen en ledetekst for Azure OpenAI, inkludert brukerens preferanser og listen over reisemål. Ledeteksten veileder modellen i å rangere reisemålene på nytt og gi dem poeng basert på de angitte preferansene.

4. **API-kall**: Biblioteket `requests` brukes til å sende en HTTP POST-forespørsel til Azure OpenAI API-endepunktet. Svaret inneholder de omrangerte reisemålene med poeng.

5. **Eksempel på bruk**: Reiseagenten samler inn brukerpreferanser (f.eks. interesse for sightseeing og mangfoldig kultur) og bruker Azure OpenAI-tjenesten til å hente omrangerte anbefalinger for reisemål med poeng.

Sørg for å erstatte `your_azure_openai_api_key` med den faktiske Azure OpenAI API-nøkkelen din og `https://your-endpoint.com/...` med den faktiske endepunkt-URL-en for Azure OpenAI-distribusjonen din.

Ved å bruke LLM-en til omrangering og poenggiving kan reiseagenten gi klientene mer personlige og relevante reiseanbefalinger, noe som forbedrer den samlede opplevelsen deres.

### RAG: teknikk for utforming av ledetekster eller verktøy

Retrieval-Augmented Generation (RAG) kan være både en teknikk for utforming av ledetekster og et verktøy i utviklingen av AI-agenter. Hvis du forstår forskjellen mellom de to, kan du utnytte RAG mer effektivt i prosjektene dine.

#### RAG som teknikk for utforming av ledetekster

**Hva er det?**

- Som teknikk for utforming av ledetekster innebærer RAG å formulere spesifikke forespørsler eller ledetekster for å styre henting av relevant informasjon fra et stort tekstkorpus eller en database. Denne informasjonen brukes deretter til å generere svar eller handlinger.

**Slik fungerer det:**

1. **Formuler ledetekster**: Lag godt strukturerte ledetekster eller forespørsler basert på oppgaven eller brukerens inndata.
2. **Hent informasjon**: Bruk ledetekstene til å søke etter relevante data fra en eksisterende kunnskapsbase eller et datasett.
3. **Generer svar**: Kombiner den hentede informasjonen med generative AI-modeller for å produsere et omfattende og sammenhengende svar.

**Eksempel med en reiseagent**:

- Brukerinndata: "Jeg vil besøke museer i Paris."
- Ledetekst: "Finn de beste museene i Paris."
- Hentet informasjon: Detaljer om Louvre Museum, Musée d'Orsay osv.
- Generert svar: "Her er noen av de beste museene i Paris: Louvre Museum, Musée d'Orsay og Centre Pompidou."

#### RAG som verktøy

**Hva er det?**

- Som verktøy er RAG et integrert system som automatiserer hente- og genereringsprosessen. Det gjør det enklere for utviklere å implementere komplekse AI-funksjoner uten å måtte lage ledetekster manuelt for hver forespørsel.

**Slik fungerer det:**

1. **Integrering**: Bygg inn RAG i AI-agentens arkitektur, slik at den automatisk kan håndtere hente- og genereringsoppgavene.
2. **Automatisering**: Verktøyet håndterer hele prosessen, fra mottak av brukerinndata til generering av det endelige svaret, uten å kreve eksplisitte ledetekster for hvert trinn.
3. **Effektivitet**: Forbedrer agentens ytelse ved å effektivisere hente- og genereringsprosessen, slik at svarene blir raskere og mer nøyaktige.

**Eksempel med en reiseagent**:

- Brukerinndata: "Jeg vil besøke museer i Paris."
- RAG-verktøy: Henter automatisk informasjon om museer og genererer et svar.
- Generert svar: "Her er noen av de beste museene i Paris: Louvre Museum, Musée d'Orsay og Centre Pompidou."

### Sammenligning

| Aspekt                 | Teknikk for utforming av ledetekster                    | Verktøy                                                |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **Manuell vs. automatisk**| Manuell utforming av ledetekster for hver forespørsel.       | Automatisert prosess for henting og generering.       |
| **Kontroll**            | Gir større kontroll over henteprosessen.             | Effektiviserer og automatiserer henting og generering.|
| **Fleksibilitet**        | Gjør det mulig å tilpasse ledetekster etter bestemte behov.      | Mer effektivt ved implementering i stor skala.       |
| **Kompleksitet**         | Krever at ledetekster utformes og justeres.                  | Enklere å integrere i arkitekturen til en AI-agent. |

### Praktiske eksempler

**Eksempel på teknikk for utforming av ledetekster:**

```python
def search_museums_in_paris():
    prompt = "Find top museums in Paris"
    search_results = search_web(prompt)
    return search_results

museums = search_museums_in_paris()
print("Top Museums in Paris:", museums)
```

**Eksempel på verktøy:**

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

### Evaluering av relevans

Evaluering av relevans er et avgjørende aspekt ved AI-agenters ytelse. Det sikrer at informasjonen agenten henter og genererer, er passende, nøyaktig og nyttig for brukeren. La oss se nærmere på hvordan man kan evaluere relevans i AI-agenter, blant annet med praktiske eksempler og teknikker.

#### Nøkkelbegreper for evaluering av relevans

1. **Kontekstforståelse**:
   - Agenten må forstå konteksten for brukerens forespørsel for å hente og generere relevant informasjon.
   - Eksempel: Hvis en bruker spør etter «de beste restaurantene i Paris», bør agenten ta hensyn til brukerens preferanser, for eksempel mattype og budsjett.

2. **Nøyaktighet**:
   - Informasjonen agenten gir, bør være faktuelt korrekt og oppdatert.
   - Eksempel: Anbefal restauranter som er åpne nå og har gode anmeldelser, i stedet for utdaterte eller stengte alternativer.

3. **Brukerens hensikt**:
   - Agenten bør utlede brukerens hensikt bak forespørselen for å gi den mest relevante informasjonen.
   - Eksempel: Hvis en bruker spør etter «rimelige hoteller», bør agenten prioritere rimelige alternativer.

4. **Tilbakemeldingssløyfe**:
   - Kontinuerlig innsamling og analyse av tilbakemeldinger fra brukere hjelper agenten med å forbedre prosessen for relevansevaluering.
   - Eksempel: Ta med brukervurderinger og tilbakemeldinger på tidligere anbefalinger for å forbedre fremtidige svar.

#### Praktiske teknikker for evaluering av relevans

1. **Relevanspoeng**:
   - Gi hvert hentet element en relevanspoengsum basert på hvor godt det samsvarer med brukerens forespørsel og preferanser.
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
   - Filtrer bort irrelevante elementer og ranger de gjenværende etter relevanspoengene deres.
   - Eksempel:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **Naturlig språkbehandling (NLP)**:
   - Bruk NLP-teknikker for å forstå brukerens forespørsel og hente relevant informasjon.
   - Eksempel:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **Integrering av tilbakemeldinger fra brukere**:
   - Samle inn tilbakemeldinger fra brukere om anbefalingene som gis, og bruk dem til å justere fremtidige relevansevalueringer.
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

#### Eksempel: Evaluering av relevans i en reiseagent

Her er et praktisk eksempel på hvordan Travel Agent kan evaluere relevansen til reiseanbefalinger:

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

### Søk med hensikt

Søk med hensikt innebærer å forstå og tolke det underliggende formålet eller målet bak en brukerforespørsel for å hente og generere den mest relevante og nyttige informasjonen. Denne tilnærmingen går lenger enn bare å matche nøkkelord og fokuserer på å forstå brukerens faktiske behov og kontekst.

#### Nøkkelbegreper for søk med hensikt

1. **Forstå brukerens hensikt**:
   - Brukerens hensikt kan deles inn i tre hovedtyper: informasjonsorientert, navigasjonsorientert og transaksjonsorientert.
     - **Informasjonsorientert hensikt**: Brukeren søker informasjon om et emne (f.eks. «Hva er de beste museene i Paris?»).
     - **Navigasjonsorientert hensikt**: Brukeren ønsker å gå til et bestemt nettsted eller en bestemt side (f.eks. «Louvre Museum offisielt nettsted»).
     - **Transaksjonsorientert hensikt**: Brukeren ønsker å gjennomføre en transaksjon, for eksempel å bestille en flyreise eller foreta et kjøp (f.eks. «Bestill en flyreise til Paris»).

2. **Kontekstforståelse**:
   - Analyse av konteksten for brukerens forespørsel bidrar til å identifisere hensikten nøyaktig. Dette innebærer å ta hensyn til tidligere interaksjoner, brukerpreferanser og de konkrete detaljene i den aktuelle forespørselen.

3. **Naturlig språkbehandling (NLP)**:
   - NLP-teknikker brukes til å forstå og tolke forespørsler på naturlig språk fra brukere. Dette omfatter oppgaver som entitetsgjenkjenning, sentimentanalyse og parsing av forespørsler.

4. **Personalisering**:
   - Personalisering av søkeresultatene basert på brukerens historikk, preferanser og tilbakemeldinger gjør den hentede informasjonen mer relevant.

#### Praktisk eksempel: Søk med hensikt i Travel Agent

La oss bruke Travel Agent som eksempel for å se hvordan søk med hensikt kan implementeres.

1. **Innhenting av brukerpreferanser**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Forstå brukerens hensikt**

   ```python
   def identify_intent(query):
       if "book" in query or "purchase" in query:
           return "transactional"
       elif "website" in query or "official" in query:
           return "navigational"
       else:
           return "informational"
   ```

3. **Kontekstbevissthet**

   ```python
   def analyze_context(query, user_history):
       # Combine current query with user history to understand context
       context = {
           "current_query": query,
           "user_history": user_history
       }
       return context
   ```

4. **Søk og tilpass resultater**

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

5. **Eksempel på bruk**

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

## 4. Kodegenerering som et verktøy

Kodegenererende agenter bruker AI-modeller til å skrive og kjøre kode, løse komplekse problemer og automatisere oppgaver.

### Kodegenererende agenter

Kodegenererende agenter bruker generative AI-modeller til å skrive og kjøre kode. Disse agentene kan løse komplekse problemer, automatisere oppgaver og gi verdifull innsikt ved å generere og kjøre kode i ulike programmeringsspråk.

#### Praktiske bruksområder

1. **Automatisk kodegenerering**: Generer kodebiter for bestemte oppgaver, for eksempel dataanalyse, nettskraping eller maskinlæring.
2. **SQL som RAG**: Bruk SQL-spørringer til å hente og manipulere data fra databaser.
3. **Problemløsing**: Opprett og kjør kode for å løse bestemte problemer, for eksempel å optimalisere algoritmer eller analysere data.

#### Eksempel: Kodegenererende agent for dataanalyse

Tenk deg at du utformer en kodegenererende agent. Slik kan den fungere:

1. **Oppgave**: Analyser et datasett for å identifisere trender og mønstre.
2. **Trinn**:
   - Last inn datasettet i et dataanalyseverktøy.
   - Generer SQL-spørringer for å filtrere og aggregere dataene.
   - Kjør spørringene og hent resultatene.
   - Bruk resultatene til å generere visualiseringer og innsikt.
3. **Nødvendige ressurser**: Tilgang til datasettet, dataanalyseverktøy og SQL-funksjonalitet.
4. **Erfaring**: Bruk tidligere analyseresultater til å forbedre nøyaktigheten og relevansen til framtidige analyser.

### Eksempel: Kodegenererende reiseagent

I dette eksemplet utformer vi en kodegenererende agent, Travel Agent, som hjelper brukere med å planlegge reiser ved å generere og kjøre kode. Denne agenten kan håndtere oppgaver som å hente reisealternativer, filtrere resultater og sette sammen en reiserute ved hjelp av generativ AI.

#### Oversikt over den kodegenererende agenten

1. **Innhenting av brukerpreferanser**: Samler inn brukeropplysninger som reisemål, reisedatoer, budsjett og interesser.
2. **Generering av kode for å hente data**: Genererer kodebiter for å hente data om flyreiser, hoteller og attraksjoner.
3. **Kjøring av generert kode**: Kjører den genererte koden for å hente sanntidsinformasjon.
4. **Generering av reiserute**: Setter sammen de innhentede dataene til en personlig reiseplan.
5. **Justering basert på tilbakemeldinger**: Mottar tilbakemeldinger fra brukeren og genererer koden på nytt om nødvendig for å forbedre resultatene.

#### Trinnvis implementering

1. **Innhenting av brukerpreferanser**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Generering av kode for å hente data**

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

3. **Kjøring av generert kode**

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

4. **Generering av reiserute**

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

5. **Justering basert på tilbakemeldinger**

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

### Utnyttelse av miljøbevissthet og resonnering

Det er faktisk mulig å forbedre spørringsgenereringen ved å ta utgangspunkt i tabellens skjema og utnytte miljøbevissthet og resonnering.

Her er et eksempel på hvordan dette kan gjøres:

1. **Forstå skjemaet**: Systemet vil forstå tabellens skjema og bruke denne informasjonen som grunnlag for genereringen av spørringer.
2. **Justering basert på tilbakemeldinger**: Systemet vil justere brukerpreferansene basert på tilbakemeldinger og resonnere seg fram til hvilke felt i skjemaet som må oppdateres.
3. **Generering og kjøring av spørringer**: Systemet vil generere og kjøre spørringer for å hente oppdaterte fly- og hotellopplysninger basert på de nye preferansene.

Her er et oppdatert Python-kodeeksempel som inneholder disse konseptene:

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

#### Forklaring – bestilling basert på tilbakemeldinger

1. **Skjemabevissthet**: Ordboken `schema` definerer hvordan preferanser skal justeres basert på tilbakemeldinger. Den inneholder felt som `favorites` og `avoid` med tilhørende justeringer.
2. **Justering av preferanser (`adjust_based_on_feedback`-metoden)**: Denne metoden justerer preferansene basert på brukertilbakemeldinger og skjemaet.
3. **Miljøbaserte justeringer (`adjust_based_on_environment`-metoden)**: Denne metoden tilpasser justeringene basert på skjemaet og tilbakemeldingene.
4. **Generering og kjøring av spørringer**: Systemet genererer kode for å hente oppdaterte fly- og hotellopplysninger basert på de justerte preferansene, og simulerer kjøringen av disse spørringene.
5. **Generering av reiserute**: Systemet oppretter en oppdatert reiserute basert på de nye opplysningene om flyreiser, hoteller og attraksjoner.

Ved å gjøre systemet miljøbevisst og la det resonnere ut fra skjemaet kan det generere mer nøyaktige og relevante spørringer, noe som gir bedre reiseanbefalinger og en mer personlig brukeropplevelse.

### Bruk av SQL som en teknikk for Retrieval-Augmented Generation (RAG)

SQL (Structured Query Language) er et kraftig verktøy for samhandling med databaser. Når SQL brukes som en del av en Retrieval-Augmented Generation-tilnærming (RAG), kan det hente relevante data fra databaser for å informere og generere svar eller handlinger i AI-agenter. La oss se på hvordan SQL kan brukes som en RAG-teknikk i sammenheng med Travel Agent.

#### Viktige konsepter

1. **Databasesamhandling**:
   - SQL brukes til å spørre databaser, hente relevant informasjon og manipulere data.
   - Eksempel: Henting av flydetaljer, hotellinformasjon og attraksjoner fra en reisedatabase.

2. **Integrering med RAG**:
   - SQL-spørringer genereres basert på brukerens inndata og preferanser.
   - De hentede dataene brukes deretter til å generere personlige anbefalinger eller handlinger.

3. **Dynamisk generering av spørringer**:
   - AI-agenten genererer dynamiske SQL-spørringer basert på konteksten og brukerens behov.
   - Eksempel: Tilpasning av SQL-spørringer for å filtrere resultater etter budsjett, datoer og interesser.

#### Bruksområder

- **Automatisk kodegenerering**: Generer kodebiter for bestemte oppgaver.
- **SQL som RAG**: Bruk SQL-spørringer til å manipulere data.
- **Problemløsing**: Opprett og kjør kode for å løse problemer.

**Eksempel**:
En dataanalyseagent:

1. **Oppgave**: Analyser et datasett for å finne trender.
2. **Trinn**:
   - Last inn datasettet.
   - Generer SQL-spørringer for å filtrere data.
   - Kjør spørringer og hent resultater.
   - Generer visualiseringer og innsikt.
3. **Ressurser**: Tilgang til datasett, SQL-funksjonalitet.
4. **Erfaring**: Bruk tidligere resultater til å forbedre framtidige analyser.

#### Praktisk eksempel: Bruk av SQL i Travel Agent

1. **Innhenting av brukerpreferanser**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Generering av SQL-spørringer**

   ```python
   def generate_sql_query(table, preferences):
       query = f"SELECT * FROM {table} WHERE "
       conditions = []
       for key, value in preferences.items():
           conditions.append(f"{key}='{value}'")
       query += " AND ".join(conditions)
       return query
   ```

3. **Kjøring av SQL-spørringer**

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

4. **Generering av anbefalinger**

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

#### Eksempler på SQL-spørringer

1. **Flyspørring**

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. **Hotellspørring**

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. **Attraksjonsspørring**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

Ved å bruke SQL som en del av teknikken Retrieval-Augmented Generation (RAG) kan AI-agenter som Travel Agent hente og bruke relevante data dynamisk for å gi nøyaktige og personlige anbefalinger.

### Eksempel på metakognisjon

For å demonstrere en implementering av metakognisjon skal vi lage en enkel agent som *reflekterer over beslutningsprosessen sin* mens den løser et problem. I dette eksemplet bygger vi et system der en agent prøver å finne det beste hotellvalget, men deretter evaluerer sin egen resonnering og justerer strategien når den gjør feil eller tar mindre gode valg.

Vi simulerer dette med et grunnleggende eksempel der agenten velger hoteller basert på en kombinasjon av pris og kvalitet, men «reflekterer» over beslutningene sine og justerer dem deretter.

#### Slik illustrerer dette metakognisjon:

1. **Første beslutning**: Agenten velger det billigste hotellet uten å forstå hvordan dette påvirker kvaliteten.
2. **Refleksjon og evaluering**: Etter det første valget undersøker agenten ved hjelp av brukertilbakemeldinger om hotellet er et «dårlig» valg. Hvis den finner ut at hotellets kvalitet var for lav, reflekterer den over resonneringen sin.
3. **Justering av strategi**: Agenten justerer strategien basert på refleksjonen sin og bytter fra «billigst» til «høyest_kvalitet», noe som forbedrer beslutningsprosessen i framtidige iterasjoner.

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

Det viktigste er agentens evne til å:
- Evaluere tidligere valg og beslutningsprosessen sin.
- Justere strategien sin basert på denne refleksjonen, altså metakognisjon i praksis.

Dette er en enkel form for metakognisjon der systemet kan justere resonneringsprosessen sin basert på interne tilbakemeldinger.

### Konklusjon

Metakognisjon er et kraftig verktøy som kan forbedre AI-agenters evner betydelig. Ved å innlemme metakognitive prosesser kan du utforme agenter som er mer intelligente, tilpasningsdyktige og effektive. Bruk de ekstra ressursene til å utforske den fascinerende verdenen av metakognisjon i AI-agenter videre.

### Har du flere spørsmål om designmønsteret for metakognisjon?

Bli med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for å møte andre som lærer, delta på spørretimer og få svar på spørsmålene dine om AI-agenter.

## Forrige leksjon

[Designmønster for multiagent](../08-multi-agent/README.md)

## Neste leksjon

[AI-agenter i produksjon](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->