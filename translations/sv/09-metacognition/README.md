[![Design med flera agenter](../../../translated_images/sv/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(Klicka på bilden ovan för att se en video av den här lektionen)_
# Metakognition i AI-agenter

## Introduktion

[Python-anteckningsboken](./code_samples/09-python-agent-framework.ipynb) körs i ett Foundry-projekt med din CLI-inloggning. Följ [kurskonfigurationen](../00-course-setup/README.md#verify-your-setup); API-nyckeln som visas i ett separat exempel nedan behövs inte för anteckningsboken.

Välkommen till lektionen om metakognition i AI-agenter! Det här kapitlet är utformat för nybörjare som är nyfikna på hur AI-agenter kan tänka kring sina egna tankeprocesser. I slutet av lektionen kommer du att förstå viktiga begrepp och ha praktiska exempel till hands för att tillämpa metakognition i utformningen av AI-agenter.

## Lärandemål

När du har slutfört lektionen kommer du att kunna:

1. Förstå konsekvenserna av resonemangsslingor i agentdefinitioner.
2. Använda planerings- och utvärderingstekniker för att hjälpa självkorrigerande agenter.
3. Skapa egna agenter som kan manipulera kod för att utföra uppgifter.

## Introduktion till metakognition

Metakognition syftar på kognitiva processer på högre nivå som innebär att tänka på sitt eget tänkande. För AI-agenter innebär det att kunna utvärdera och justera sina handlingar utifrån självinsikt och tidigare erfarenheter. Metakognition, eller ”att tänka på tänkandet”, är ett viktigt begrepp i utvecklingen av agentiska AI-system. Det innebär att AI-system är medvetna om sina egna interna processer och kan övervaka, reglera och anpassa sitt beteende därefter. Ungefär som när vi läser av stämningen i rummet eller betraktar ett problem. Denna självinsikt kan hjälpa AI-system att fatta bättre beslut, identifiera fel och förbättra sina prestationer över tid – vilket återigen kopplar tillbaka till Turingtestet och debatten om huruvida AI kommer att ta över.

I samband med agentiska AI-system kan metakognition hjälpa till att hantera flera utmaningar, till exempel:
- Transparens: Säkerställa att AI-system kan förklara sina resonemang och beslut.
- Resonemang: Förbättra AI-systemens förmåga att sammanställa information och fatta välgrundade beslut.
- Anpassning: Göra det möjligt för AI-system att anpassa sig till nya miljöer och förändrade förhållanden.
- Perception: Förbättra AI-systemens träffsäkerhet när de känner igen och tolkar data från omgivningen.

### Vad är metakognition?

Metakognition, eller ”att tänka på tänkandet”, är en kognitiv process på högre nivå som innebär självinsikt och självreglering av de egna kognitiva processerna. Inom AI gör metakognition det möjligt för agenter att utvärdera och anpassa sina strategier och handlingar, vilket förbättrar deras förmåga att lösa problem och fatta beslut. Genom att förstå metakognition kan du utforma AI-agenter som inte bara är mer intelligenta, utan också mer anpassningsbara och effektiva. Vid verklig metakognition skulle du se AI:n uttryckligen resonera kring sitt eget resonemang.

Exempel: ”Jag prioriterade billigare flyg eftersom… Jag kanske går miste om direktflyg, så låt mig kontrollera igen.”
Hålla reda på hur eller varför den valde en viss rutt.
- Notera att den gjorde misstag eftersom den förlitade sig för mycket på användarens önskemål från förra gången, och därför ändrar sin beslutsstrategi – inte bara den slutliga rekommendationen.
- Diagnostisera mönster som ”När användaren nämner ’för mycket folk’ bör jag inte bara ta bort vissa sevärdheter, utan också inse att min metod för att välja ’de främsta sevärdheterna’ är bristfällig om jag alltid rangordnar efter popularitet.”

### Metakognitionens betydelse för AI-agenter

Metakognition spelar en avgörande roll i utformningen av AI-agenter av flera skäl:

![Metakognitionens betydelse](../../../translated_images/sv/importance-of-metacognition.b381afe9aae352f7.webp)

- Självreflektion: Agenter kan bedöma sina egna prestationer och identifiera områden som kan förbättras.
- Anpassningsförmåga: Agenter kan ändra sina strategier utifrån tidigare erfarenheter och förändrade miljöer.
- Felkorrigering: Agenter kan upptäcka och korrigera fel självständigt, vilket leder till mer träffsäkra resultat.
- Resurshantering: Agenter kan optimera användningen av resurser, som tid och beräkningskraft, genom att planera och utvärdera sina handlingar.

## En AI-agents komponenter

Innan vi går in på metakognitiva processer är det viktigt att förstå de grundläggande komponenterna i en AI-agent. En AI-agent består vanligtvis av:

- Persona: Agentens personlighet och egenskaper, som avgör hur den interagerar med användare.
- Verktyg: Agentens förmågor och funktioner.
- Färdigheter: Agentens kunskap och expertis.

Dessa komponenter samverkar för att skapa en ”expertisenhet” som kan utföra specifika uppgifter.

**Exempel**:
Tänk dig en reseagenttjänst som inte bara planerar din semester, utan också anpassar sin rutt utifrån realtidsdata och tidigare kunders reseupplevelser.

### Exempel: Metakognition i en reseagenttjänst

Föreställ dig att du utformar en AI-driven reseagenttjänst. Agenten, ”Reseagenten”, hjälper användare att planera sina semestrar. För att införliva metakognition behöver Reseagenten utvärdera och anpassa sina handlingar utifrån självinsikt och tidigare erfarenheter. Så här kan metakognition spela en roll:

#### Aktuell uppgift

Den aktuella uppgiften är att hjälpa en användare att planera en resa till Paris.

#### Steg för att slutföra uppgiften

1. **Samla in användarens önskemål**: Fråga användaren om resedatum, budget, intressen (t.ex. museer, mat, shopping) och eventuella särskilda krav.
2. **Hämta information**: Sök efter flygalternativ, boenden, sevärdheter och restauranger som motsvarar användarens önskemål.
3. **Ta fram rekommendationer**: Ge en personlig resplan med flyginformation, hotellbokningar och förslag på aktiviteter.
4. **Justera utifrån återkoppling**: Be användaren om återkoppling på rekommendationerna och gör nödvändiga justeringar.

#### Nödvändiga resurser

- Tillgång till databaser för flyg- och hotellbokningar.
- Information om sevärdheter och restauranger i Paris.
- Återkopplingsdata från användare från tidigare interaktioner.

#### Erfarenhet och självreflektion

Reseagenten använder metakognition för att utvärdera sina prestationer och lära av tidigare erfarenheter. Till exempel:

1. **Analysera användarens återkoppling**: Reseagenten granskar användarens återkoppling för att avgöra vilka rekommendationer som uppskattades och vilka som inte gjorde det. Den anpassar sina framtida förslag därefter.
2. **Anpassningsförmåga**: Om en användare tidigare har nämnt att hen ogillar platser med mycket folk, kommer Reseagenten framöver att undvika att rekommendera populära turistmål under rusningstid.
3. **Felkorrigering**: Om Reseagenten gjorde ett misstag vid en tidigare bokning, till exempel föreslog ett fullbokat hotell, lär den sig att kontrollera tillgängligheten noggrannare innan den ger rekommendationer.

#### Praktiskt utvecklarexempel

Här är ett förenklat exempel på hur Reseagentens kod kan se ut när metakognition införlivas:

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

#### Varför metakognition är viktig

- **Självreflektion**: Agenter kan analysera sina prestationer och identifiera områden som kan förbättras.
- **Anpassningsförmåga**: Agenter kan ändra strategier utifrån återkoppling och förändrade förhållanden.
- **Felkorrigering**: Agenter kan självständigt upptäcka och korrigera misstag.
- **Resurshantering**: Agenter kan optimera resursanvändningen, till exempel av tid och beräkningskraft.

Genom att införliva metakognition kan Reseagenten ge mer personliga och träffsäkra reserekommendationer och förbättra den övergripande användarupplevelsen.

---

## 2. Planering i agenter

Planering är en viktig del av AI-agenters beteende. Den innebär att beskriva stegen som behövs för att nå ett mål, med hänsyn till det aktuella läget, tillgängliga resurser och möjliga hinder.

### Planeringens delar

- **Aktuell uppgift**: Definiera uppgiften tydligt.
- **Steg för att slutföra uppgiften**: Dela upp uppgiften i hanterbara steg.
- **Nödvändiga resurser**: Identifiera vilka resurser som behövs.
- **Erfarenhet**: Använd tidigare erfarenheter som underlag för planeringen.

**Exempel**:
Här är stegen som Reseagenten behöver ta för att hjälpa en användare att planera sin resa på ett effektivt sätt:

### Steg för Reseagenten

1. **Samla in användarens önskemål**
   - Fråga användaren om resedatum, budget, intressen och eventuella särskilda krav.
   - Exempel: ”När planerar du att resa?” ”Vilket budgetintervall har du?” ”Vilka aktiviteter tycker du om på semestern?”

2. **Hämta information**
   - Sök efter relevanta resealternativ utifrån användarens önskemål.
   - **Flyg**: Leta efter tillgängliga flyg inom användarens budget och på de önskade resedatumen.
   - **Boenden**: Hitta hotell eller hyrboenden som motsvarar användarens önskemål om läge, pris och bekvämligheter.
   - **Sevärdheter och restauranger**: Identifiera populära sevärdheter, aktiviteter och matställen som passar användarens intressen.

3. **Ta fram rekommendationer**
   - Sammanställ den hämtade informationen till en personlig resplan.
   - Ge information om exempelvis flygalternativ, hotellbokningar och förslag på aktiviteter. Anpassa rekommendationerna efter användarens önskemål.

4. **Visa resplanen för användaren**
   - Dela den föreslagna resplanen med användaren så att hen kan granska den.
   - Exempel: ”Här är ett förslag på resplan för din resa till Paris. Den innehåller flyginformation, hotellbokningar och en lista med rekommenderade aktiviteter och restauranger. Berätta gärna vad du tycker!”

5. **Samla in återkoppling**
   - Be användaren om återkoppling på den föreslagna resplanen.
   - Exempel: ”Tycker du om flygalternativen?” ”Passar hotellet dina behov?” ”Finns det några aktiviteter som du vill lägga till eller ta bort?”

6. **Justera utifrån återkoppling**
   - Ändra resplanen utifrån användarens återkoppling.
   - Gör nödvändiga ändringar i rekommendationerna för flyg, boende och aktiviteter så att de bättre motsvarar användarens önskemål.

7. **Slutlig bekräftelse**
   - Visa den uppdaterade resplanen för användaren för slutlig bekräftelse.
   - Exempel: ”Jag har gjort ändringarna utifrån din återkoppling. Här är den uppdaterade resplanen. Ser allt bra ut?”

8. **Boka och bekräfta reservationer**
   - När användaren har godkänt resplanen går du vidare med att boka flyg, boenden och eventuella planerade aktiviteter.
   - Skicka bekräftelseuppgifterna till användaren.

9. **Erbjud löpande stöd**
   - Var tillgänglig för att hjälpa användaren med eventuella ändringar eller ytterligare önskemål före och under resan.
   - Exempel: ”Om du behöver ytterligare hjälp under resan är du välkommen att kontakta mig när som helst!”

### Exempel på interaktion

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

## 3. Korrigerande RAG-system

Låt oss först börja med att förstå skillnaden mellan ett RAG-verktyg och förhandsladdning av kontext

![RAG jämfört med kontextladdning](../../../translated_images/sv/rag-vs-context.9eae588520c00921.webp)

### Retrieval-Augmented Generation (RAG)

RAG kombinerar ett hämtningssystem med en generativ modell. När en fråga ställs hämtar hämtningssystemet relevanta dokument eller data från en extern källa, och den hämtade informationen används för att komplettera den generativa modellens indata. Detta hjälper modellen att generera mer träffsäkra och kontextuellt relevanta svar.

I ett RAG-system hämtar agenten relevant information från en kunskapsbas och använder den för att generera lämpliga svar eller utföra lämpliga åtgärder.

### Korrigerande RAG-metod

Den korrigerande RAG-metoden fokuserar på att använda RAG-tekniker för att rätta till fel och förbättra AI-agenters träffsäkerhet. Detta innebär:

1. **Promptteknik**: Använda specifika prompter för att vägleda agenten när den hämtar relevant information.
2. **Verktyg**: Implementera algoritmer och mekanismer som gör det möjligt för agenten att bedöma hur relevant den hämtade informationen är och generera träffsäkra svar.
3. **Utvärdering**: Kontinuerligt bedöma agentens prestationer och göra justeringar för att förbättra dess träffsäkerhet och effektivitet.

#### Exempel: Korrigerande RAG i en sökagent

Tänk dig en sökagent som hämtar information från webben för att besvara användarfrågor. Den korrigerande RAG-metoden kan omfatta:

1. **Promptteknik**: Formulera sökfrågor utifrån användarens inmatning.
2. **Verktyg**: Använda algoritmer för naturlig språkbehandling och maskininlärning för att rangordna och filtrera sökresultat.
3. **Utvärdering**: Analysera användaråterkoppling för att identifiera och rätta till felaktigheter i den hämtade informationen.

### Korrigerande RAG i Reseagenten

Korrigerande RAG (Retrieval-Augmented Generation) förbättrar AI:ns förmåga att hämta och generera information samtidigt som eventuella felaktigheter rättas till. Låt oss se hur Reseagenten kan använda den korrigerande RAG-metoden för att ge mer träffsäkra och relevanta reserekommendationer.

Detta innebär:

- **Promptteknik:** Använda specifika prompter för att vägleda agenten när den hämtar relevant information.
- **Verktyg:** Implementera algoritmer och mekanismer som gör det möjligt för agenten att bedöma hur relevant den hämtade informationen är och generera träffsäkra svar.
- **Utvärdering:** Kontinuerligt bedöma agentens prestationer och göra justeringar för att förbättra dess träffsäkerhet och effektivitet.

#### Steg för att implementera korrigerande RAG i Reseagenten

1. **Första interaktionen med användaren**
   - Reseagenten samlar in användarens första önskemål, till exempel destination, resedatum, budget och intressen.
   - Exempel:

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. **Hämtning av information**
   - Reseagenten hämtar information om flyg, boenden, sevärdheter och restauranger utifrån användarens önskemål.
   - Exempel:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **Ta fram de första rekommendationerna**
   - Reseagenten använder den hämtade informationen för att skapa en personlig resplan.
   - Exempel:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **Samla in återkoppling från användaren**
   - Reseagenten ber användaren om återkoppling på de första rekommendationerna.
   - Exempel:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **Korrigerande RAG-process**
   - **Promptteknik**: Reseagenten formulerar nya sökfrågor utifrån användarens återkoppling.
     - Exempel:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **Verktyg**: Reseagenten använder algoritmer för att rangordna och filtrera nya sökresultat, med betoning på relevans utifrån användarens återkoppling.
     - Exempel:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **Utvärdering**: Reseagenten bedömer kontinuerligt rekommendationernas relevans och träffsäkerhet genom att analysera användarens återkoppling och göra nödvändiga justeringar.
     - Exempel:

       ```python
       def adjust_preferences(preferences, feedback):
           if "liked" in feedback:
               preferences["favorites"] = feedback["liked"]
           if "disliked" in feedback:
               preferences["avoid"] = feedback["disliked"]
           return preferences

       preferences = adjust_preferences(preferences, feedback)
       ```

#### Praktiskt exempel

Här är ett förenklat exempel på Python-kod där den korrigerande RAG-metoden används i Reseagenten:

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

### Förhandsinläsning av kontext

Förhandsinläsning av kontext innebär att relevant kontext eller bakgrundsinformation läses in i modellen innan en fråga behandlas. Det betyder att modellen har tillgång till informationen från början, vilket kan hjälpa den att generera mer välgrundade svar utan att behöva hämta ytterligare data under processen.

Här är ett förenklat exempel på hur en förhandsinläsning av kontext kan se ut för en resebyråapplikation i Python:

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

#### Förklaring

1. **Initiering (`__init__`-metoden)**: Klassen `TravelAgent` läser in en ordbok i förväg med information om populära resmål som Paris, Tokyo, New York och Sydney. Ordboken innehåller uppgifter som land, valuta, språk och större sevärdheter för varje resmål.

2. **Hämta information (`get_destination_info`-metoden)**: När en användare frågar om ett specifikt resmål hämtar metoden `get_destination_info` relevant information från den förinlästa kontextordboken.

Genom att läsa in kontexten i förväg kan resebyråapplikationen snabbt svara på användarfrågor utan att behöva hämta informationen från en extern källa i realtid. Detta gör applikationen effektivare och mer responsiv.

### Börja med ett mål innan planen itereras

Att börja med ett mål när man tar fram en plan innebär att utgå från ett tydligt syfte eller önskat resultat. Genom att definiera målet från början kan modellen använda det som en vägledande princip genom hela den iterativa processen. Det bidrar till att varje iteration för processen närmare det önskade resultatet och gör den effektivare och mer fokuserad.

Här är ett exempel på hur du kan ta fram en reseplan med ett mål innan du itererar för en resebyrå i Python:

### Scenario

En resebyrå vill planera en skräddarsydd semester åt en kund. Målet är att skapa en resplan som maximerar kundens nöjdhet utifrån kundens preferenser och budget.

### Steg

1. Definiera kundens preferenser och budget.
2. Ta fram en första plan utifrån dessa preferenser.
3. Iterera för att finslipa planen och optimera den utifrån kundens nöjdhet.

#### Python-kod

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

#### Kodförklaring

1. **Initiering (`__init__`-metoden)**: Klassen `TravelAgent` initieras med en lista över möjliga resmål, där varje resmål har attribut som namn, kostnad och aktivitetstyp.

2. **Ta fram planen (`bootstrap_plan`-metoden)**: Den här metoden skapar en första reseplan utifrån kundens preferenser och budget. Den går igenom listan över resmål och lägger till dem i planen om de matchar kundens preferenser och ryms inom budgeten.

3. **Matcha preferenser (`match_preferences`-metoden)**: Den här metoden kontrollerar om ett resmål matchar kundens preferenser.

4. **Iterera planen (`iterate_plan`-metoden)**: Den här metoden finslipar den första planen genom att försöka ersätta varje resmål i planen med ett bättre alternativ, med hänsyn till kundens preferenser och budgetbegränsningar.

5. **Beräkna kostnad (`calculate_cost`-metoden)**: Den här metoden beräknar den aktuella planens totala kostnad, inklusive ett eventuellt nytt resmål.

#### Exempel på användning

- **Första plan**: Resebyrån skapar en första plan utifrån kundens preferenser för sightseeing och en budget på 2 000 dollar.
- **Finslipad plan**: Resebyrån itererar planen och optimerar den utifrån kundens preferenser och budget.

Genom att börja med ett tydligt mål (t.ex. att maximera kundens nöjdhet) och iterera för att finslipa planen kan resebyrån skapa en skräddarsydd och optimerad resplan åt kunden. Det här tillvägagångssättet säkerställer att reseplanen utgår från kundens preferenser och budget och förbättras för varje iteration.

### Utnyttja LLM för omrankning och poängsättning

Stora språkmodeller (LLM:er) kan användas för omrankning och poängsättning genom att bedöma relevansen och kvaliteten hos hämtade dokument eller genererade svar. Så här fungerar det:

**Hämtning:** Det första hämtningssteget hämtar en uppsättning kandidater i form av dokument eller svar, baserat på frågan.

**Omrankning:** LLM:en bedömer kandidaterna och rangordnar om dem utifrån relevans och kvalitet. Det här steget säkerställer att den mest relevanta informationen av högsta kvalitet visas först.

**Poängsättning:** LLM:en tilldelar varje kandidat ett poängtal som återspeglar dess relevans och kvalitet. Det hjälper till att välja det bästa svaret eller dokumentet för användaren.

Genom att utnyttja LLM:er för omrankning och poängsättning kan systemet tillhandahålla mer korrekt och kontextuellt relevant information, vilket förbättrar användarupplevelsen överlag.

Här är ett exempel på hur en resebyrå kan använda en stor språkmodell (LLM) för att omrangera och poängsätta resmål utifrån användarens preferenser i Python:

#### Scenario – Resor utifrån preferenser

En resebyrå vill rekommendera de bästa resmålen till en kund utifrån kundens preferenser. LLM:en hjälper till att rangordna resmålen på nytt och poängsätta dem, så att de mest relevanta alternativen visas.

#### Steg:

1. Samla in användarens preferenser.
2. Hämta en lista över möjliga resmål.
3. Använd LLM:en för att rangordna resmålen på nytt och poängsätta dem utifrån användarens preferenser.

Så här kan du uppdatera det föregående exemplet så att det använder Azure OpenAI Services:

#### Krav

1. Du behöver ha en Azure-prenumeration.
2. Skapa en Azure OpenAI-resurs och hämta din API-nyckel.

#### Exempel på Python-kod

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

#### Kodförklaring – Preference Booker

1. **Initiering**: Klassen `TravelAgent` initieras med en lista över möjliga resmål, där varje resmål har attribut som namn och beskrivning.

2. **Hämta rekommendationer (`get_recommendations`-metoden)**: Den här metoden genererar en prompt för Azure OpenAI-tjänsten utifrån användarens preferenser och skickar en HTTP POST-begäran till Azure OpenAI API för att få resmål som har omrangordnats och poängsatts.

3. **Generera prompt (`generate_prompt`-metoden)**: Den här metoden utformar en prompt för Azure OpenAI, med användarens preferenser och listan över resmål. Prompten vägleder modellen att rangordna resmålen på nytt och poängsätta dem utifrån de angivna preferenserna.

4. **API-anrop**: Biblioteket `requests` används för att skicka en HTTP POST-begäran till Azure OpenAI API-slutpunkten. Svaret innehåller resmålen som har omrangordnats och poängsatts.

5. **Exempel på användning**: Resebyrån samlar in användarens preferenser (t.ex. intresse för sightseeing och mångsidig kultur) och använder Azure OpenAI-tjänsten för att få omrangordnade och poängsatta rekommendationer på resmål.

Se till att ersätta `your_azure_openai_api_key` med din faktiska Azure OpenAI API-nyckel och `https://your-endpoint.com/...` med den faktiska slutpunkts-URL:en för din Azure OpenAI-distribution.

Genom att utnyttja LLM:en för omrankning och poängsättning kan resebyrån ge kunderna mer personliga och relevanta reserrekommendationer och förbättra deras upplevelse överlag.

### RAG: promptteknik kontra verktyg

Retrieval-Augmented Generation (RAG) kan vara både en promptteknik och ett verktyg vid utveckling av AI-agenter. Om du förstår skillnaden mellan de två kan du utnyttja RAG mer effektivt i dina projekt.

#### RAG som promptteknik

**Vad är det?**

- Som promptteknik innebär RAG att formulera specifika frågor eller promptar för att styra hämtningen av relevant information från en stor korpus eller databas. Informationen används sedan för att generera svar eller åtgärder.

**Så fungerar det:**

1. **Formulera promptar**: Skapa välstrukturerade promptar eller frågor utifrån uppgiften eller användarens indata.
2. **Hämta information**: Använd promptarna för att söka efter relevanta data i en befintlig kunskapsbas eller datamängd.
3. **Generera svar**: Kombinera den hämtade informationen med generativa AI-modeller för att skapa ett omfattande och sammanhängande svar.

**Exempel från en resebyrå**:

- Användarindata: "Jag vill besöka museer i Paris."
- Prompt: "Hitta de bästa museerna i Paris."
- Hämtad information: Uppgifter om Louvren, Musée d'Orsay med flera.
- Genererat svar: "Här är några av de bästa museerna i Paris: Louvren, Musée d'Orsay och Centre Pompidou."

#### RAG som verktyg

**Vad är det?**

- Som verktyg är RAG ett integrerat system som automatiserar hämtningen och genereringen, vilket gör det enklare för utvecklare att implementera komplexa AI-funktioner utan att manuellt utforma promptar för varje fråga.

**Så fungerar det:**

1. **Integrering**: Bygg in RAG i AI-agentens arkitektur så att den automatiskt kan hantera hämtning och generering.
2. **Automatisering**: Verktyget hanterar hela processen, från att ta emot användarindata till att generera det slutliga svaret, utan att det behövs uttryckliga promptar för varje steg.
3. **Effektivitet**: Förbättrar agentens prestanda genom att effektivisera hämtningen och genereringen, vilket möjliggör snabbare och mer korrekta svar.

**Exempel från en resebyrå**:

- Användarindata: "Jag vill besöka museer i Paris."
- RAG-verktyg: Hämtar automatiskt information om museer och genererar ett svar.
- Genererat svar: "Här är några av de bästa museerna i Paris: Louvren, Musée d'Orsay och Centre Pompidou."

### Jämförelse

| Aspekt                 | Promptteknik                                                | Verktyg                                               |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **Manuellt kontra automatiskt**| Manuell utformning av promptar för varje fråga.               | Automatiserad hämtning och generering.       |
| **Kontroll**            | Ger större kontroll över hämtningsprocessen.             | Effektiviserar och automatiserar hämtning och generering.|
| **Flexibilitet**        | Gör det möjligt att anpassa promptar efter specifika behov.      | Effektivare vid storskaliga implementeringar.       |
| **Komplexitet**         | Kräver att promptar utformas och finjusteras.                  | Enklare att integrera i en AI-agents arkitektur. |

### Praktiska exempel

**Exempel på promptteknik:**

```python
def search_museums_in_paris():
    prompt = "Find top museums in Paris"
    search_results = search_web(prompt)
    return search_results

museums = search_museums_in_paris()
print("Top Museums in Paris:", museums)
```

**Exempel på verktyg:**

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

### Utvärdera relevans

Utvärdering av relevans är en avgörande aspekt av AI-agentens prestanda. Den säkerställer att informationen som agenten hämtar och genererar är lämplig, korrekt och användbar för användaren. Låt oss undersöka hur man utvärderar relevans i AI-agenter, bland annat med praktiska exempel och tekniker.

#### Centrala begrepp vid utvärdering av relevans

1. **Kontextmedvetenhet**:
   - Agenten måste förstå sammanhanget för användarens fråga för att kunna hämta och generera relevant information.
   - Exempel: Om en användare frågar efter "de bästa restaurangerna i Paris" bör agenten ta hänsyn till användarens preferenser, till exempel typ av mat och budget.

2. **Korrekthet**:
   - Informationen som agenten tillhandahåller bör vara sakligt korrekt och uppdaterad.
   - Exempel: Rekommendera restauranger som är öppna för närvarande och har bra recensioner i stället för inaktuella eller stängda alternativ.

3. **Användarens avsikt**:
   - Agenten bör härleda användarens avsikt med frågan för att ge den mest relevanta informationen.
   - Exempel: Om en användare frågar efter "prisvärda hotell" bör agenten prioritera alternativ med låga priser.

4. **Återkopplingsloop**:
   - Genom att kontinuerligt samla in och analysera användarfeedback kan agenten finslipa sin relevansbedömning.
   - Exempel: Ta hänsyn till användarbetyg och feedback på tidigare rekommendationer för att förbättra framtida svar.

#### Praktiska tekniker för att utvärdera relevans

1. **Relevanspoäng**:
   - Tilldela varje hämtat objekt en relevanspoäng utifrån hur väl det matchar användarens fråga och preferenser.
   - Exempel:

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

2. **Filtrering och rangordning**:
   - Filtrera bort irrelevanta objekt och rangordna de återstående utifrån deras relevanspoäng.
   - Exempel:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **Natural Language Processing (NLP)**:
   - Använd NLP-tekniker för att förstå användarens fråga och hämta relevant information.
   - Exempel:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **Integrering av användarfeedback**:
   - Samla in användarfeedback om rekommendationerna och använd den för att justera framtida relevansbedömningar.
   - Exempel:

     ```python
     def adjust_based_on_feedback(feedback, items):
         for item in items:
             if item['name'] in feedback['liked']:
                 item['relevance'] += 1
             if item['name'] in feedback['disliked']:
                 item['relevance'] -= 1
         return items
     ```

#### Exempel: Utvärdera relevans hos en resebyrå

Här är ett praktiskt exempel på hur Travel Agent kan utvärdera relevansen hos reserrekommendationer:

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

### Sökning utifrån avsikt

Sökning utifrån avsikt innebär att förstå och tolka det underliggande syftet eller målet bakom en användares fråga för att hämta och generera den mest relevanta och användbara informationen. Detta tillvägagångssätt går längre än att bara matcha nyckelord och fokuserar på att förstå användarens faktiska behov och sammanhang.

#### Centrala begrepp vid sökning utifrån avsikt

1. **Förstå användarens avsikt**:
   - Användarens avsikt kan delas in i tre huvudtyper: informationssökande, navigerande och transaktionell.
     - **Informationssökande avsikt**: Användaren söker information om ett ämne (t.ex. "Vilka är de bästa museerna i Paris?").
     - **Navigerande avsikt**: Användaren vill gå till en viss webbplats eller sida (t.ex. "Louvren officiella webbplats").
     - **Transaktionell avsikt**: Användaren vill genomföra en transaktion, till exempel boka ett flyg eller göra ett köp (t.ex. "Boka ett flyg till Paris").

2. **Kontextmedvetenhet**:
   - Genom att analysera sammanhanget för användarens fråga blir det lättare att identifiera avsikten korrekt. Det innebär att ta hänsyn till tidigare interaktioner, användarens preferenser och de specifika detaljerna i den aktuella frågan.

3. **Natural Language Processing (NLP)**:
   - NLP-tekniker används för att förstå och tolka frågor som användare ställer på naturligt språk. Det omfattar uppgifter som entitetsigenkänning, sentimentanalys och frågeparsning.

4. **Personalisering**:
   - Genom att anpassa sökresultaten efter användarens historik, preferenser och feedback blir den hämtade informationen mer relevant.

#### Praktiskt exempel: Sökning utifrån avsikt i Travel Agent

Låt oss använda Travel Agent som exempel och se hur sökning utifrån avsikt kan implementeras.

1. **Insamling av användarpreferenser**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Förstå användarens avsikt**

   ```python
   def identify_intent(query):
       if "book" in query or "purchase" in query:
           return "transactional"
       elif "website" in query or "official" in query:
           return "navigational"
       else:
           return "informational"
   ```

3. **Kontextmedvetenhet**

   ```python
   def analyze_context(query, user_history):
       # Combine current query with user history to understand context
       context = {
           "current_query": query,
           "user_history": user_history
       }
       return context
   ```

4. **Sök och anpassa resultat**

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

5. **Exempel på användning**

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

## 4. Kodgenerering som ett verktyg

Kodgenererande agenter använder AI-modeller för att skriva och köra kod, lösa komplexa problem och automatisera uppgifter.

### Kodgenererande agenter

Kodgenererande agenter använder generativa AI-modeller för att skriva och köra kod. Dessa agenter kan lösa komplexa problem, automatisera uppgifter och ge värdefulla insikter genom att generera och köra kod i olika programmeringsspråk.

#### Praktiska tillämpningar

1. **Automatisk kodgenerering**: Generera kodsnuttar för specifika uppgifter, till exempel dataanalys, webbskrapning eller maskininlärning.
2. **SQL som RAG**: Använd SQL-frågor för att hämta och manipulera data från databaser.
3. **Problemlösning**: Skapa och kör kod för att lösa specifika problem, till exempel att optimera algoritmer eller analysera data.

#### Exempel: Kodgenererande agent för dataanalys

Föreställ dig att du utformar en kodgenererande agent. Så här skulle den kunna fungera:

1. **Uppgift**: Analysera en datauppsättning för att identifiera trender och mönster.
2. **Steg**:
   - Läs in datauppsättningen i ett dataanalysverktyg.
   - Generera SQL-frågor för att filtrera och aggregera data.
   - Kör frågorna och hämta resultaten.
   - Använd resultaten för att skapa visualiseringar och insikter.
3. **Nödvändiga resurser**: Åtkomst till datauppsättningen, dataanalysverktyg och SQL-funktioner.
4. **Erfarenhet**: Använd tidigare analysresultat för att förbättra framtida analysers noggrannhet och relevans.

### Exempel: Kodgenererande reseagent

I det här exemplet utformar vi en kodgenererande agent, Travel Agent, som hjälper användare att planera sina resor genom att generera och köra kod. Den här agenten kan hantera uppgifter som att hämta resealternativ, filtrera resultat och sammanställa en resplan med hjälp av generativ AI.

#### Översikt över den kodgenererande agenten

1. **Insamling av användarpreferenser**: Samlar in användarens uppgifter, till exempel resmål, resdatum, budget och intressen.
2. **Generering av kod för att hämta data**: Genererar kodsnuttar för att hämta data om flyg, hotell och sevärdheter.
3. **Körning av genererad kod**: Kör den genererade koden för att hämta information i realtid.
4. **Generering av resplan**: Sammanställer den hämtade datan till en personlig resplan.
5. **Justering utifrån återkoppling**: Tar emot användarens återkoppling och genererar om kod vid behov för att förfina resultaten.

#### Stegvis implementering

1. **Insamling av användarpreferenser**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Generering av kod för att hämta data**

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

3. **Körning av genererad kod**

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

4. **Generering av resplan**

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

5. **Justering utifrån återkoppling**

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

### Utnyttja miljömedvetenhet och resonemang

Att utgå från tabellens schema kan faktiskt förbättra processen för frågegenerering genom att utnyttja miljömedvetenhet och resonemang.

Här är ett exempel på hur det kan göras:

1. **Förstå schemat**: Systemet förstår tabellens schema och använder den här informationen som grund för frågegenereringen.
2. **Justering utifrån återkoppling**: Systemet justerar användarpreferenser utifrån återkoppling och resonerar kring vilka fält i schemat som behöver uppdateras.
3. **Generering och körning av frågor**: Systemet genererar och kör frågor för att hämta uppdaterade flyg- och hotelluppgifter baserat på de nya preferenserna.

Här är ett uppdaterat Python-kodexempel som införlivar dessa begrepp:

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

#### Förklaring – bokning baserad på återkoppling

1. **Schemakännedom**: Ordboken `schema` definierar hur preferenser ska justeras utifrån återkoppling. Den innehåller fält som `favorites` och `avoid`, med motsvarande justeringar.
2. **Justering av preferenser (`adjust_based_on_feedback`-metoden)**: Den här metoden justerar preferenser utifrån användarens återkoppling och schemat.
3. **Miljöbaserade justeringar (`adjust_based_on_environment`-metoden)**: Den här metoden anpassar justeringarna utifrån schemat och återkopplingen.
4. **Generering och körning av frågor**: Systemet genererar kod för att hämta uppdaterade flyg- och hotelluppgifter baserat på de justerade preferenserna och simulerar körningen av dessa frågor.
5. **Generering av resplan**: Systemet skapar en uppdaterad resplan baserat på de nya uppgifterna om flyg, hotell och sevärdheter.

Genom att göra systemet miljömedvetet och låta det resonera utifrån schemat kan det generera mer exakta och relevanta frågor, vilket leder till bättre reserekommendationer och en mer personlig användarupplevelse.

### Använda SQL som en teknik för Retrieval-Augmented Generation (RAG)

SQL (Structured Query Language) är ett kraftfullt verktyg för att interagera med databaser. När SQL används som en del av en Retrieval-Augmented Generation-metod (RAG) kan det hämta relevanta data från databaser för att informera och generera svar eller åtgärder i AI-agenter. Låt oss utforska hur SQL kan användas som en RAG-teknik i sammanhanget Travel Agent.

#### Nyckelbegrepp

1. **Databasinteraktion**:
   - SQL används för att fråga databaser, hämta relevant information och manipulera data.
   - Exempel: Hämta flyguppgifter, hotellinformation och sevärdheter från en resedatabas.

2. **Integrering med RAG**:
   - SQL-frågor genereras utifrån användarens indata och preferenser.
   - De hämtade uppgifterna används sedan för att generera personliga rekommendationer eller åtgärder.

3. **Dynamisk frågegenerering**:
   - AI-agenten genererar dynamiska SQL-frågor utifrån sammanhanget och användarens behov.
   - Exempel: Anpassa SQL-frågor för att filtrera resultat utifrån budget, datum och intressen.

#### Tillämpningar

- **Automatisk kodgenerering**: Generera kodsnuttar för specifika uppgifter.
- **SQL som RAG**: Använd SQL-frågor för att manipulera data.
- **Problemlösning**: Skapa och kör kod för att lösa problem.

**Exempel**:
En dataanalysagent:

1. **Uppgift**: Analysera en datauppsättning för att hitta trender.
2. **Steg**:
   - Läs in datauppsättningen.
   - Generera SQL-frågor för att filtrera data.
   - Kör frågorna och hämta resultaten.
   - Skapa visualiseringar och insikter.
3. **Resurser**: Åtkomst till datauppsättning, SQL-funktioner.
4. **Erfarenhet**: Använd tidigare resultat för att förbättra framtida analyser.

#### Praktiskt exempel: Använda SQL i Travel Agent

1. **Insamling av användarpreferenser**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Generering av SQL-frågor**

   ```python
   def generate_sql_query(table, preferences):
       query = f"SELECT * FROM {table} WHERE "
       conditions = []
       for key, value in preferences.items():
           conditions.append(f"{key}='{value}'")
       query += " AND ".join(conditions)
       return query
   ```

3. **Körning av SQL-frågor**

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

4. **Generering av rekommendationer**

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

#### Exempel på SQL-frågor

1. **Flygfråga**

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. **Hotellfråga**

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. **Fråga om sevärdheter**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

Genom att använda SQL som en del av tekniken Retrieval-Augmented Generation (RAG) kan AI-agenter som Travel Agent dynamiskt hämta och använda relevanta data för att ge exakta och personliga rekommendationer.

### Exempel på metakognition

För att demonstrera en implementering av metakognition skapar vi alltså en enkel agent som *reflekterar över sin beslutsprocess* medan den löser ett problem. I det här exemplet bygger vi ett system där en agent försöker optimera valet av hotell, men sedan utvärderar sitt eget resonemang och justerar sin strategi när den gör misstag eller suboptimala val.

Vi simulerar detta med ett grundläggande exempel där agenten väljer hotell utifrån en kombination av pris och kvalitet, men den kommer att ”reflektera” över sina beslut och justera sig därefter.

#### Så här illustrerar detta metakognition:

1. **Ursprungligt beslut**: Agenten väljer det billigaste hotellet utan att förstå hur det påverkar kvaliteten.
2. **Reflektion och utvärdering**: Efter det ursprungliga valet kontrollerar agenten med hjälp av användarens återkoppling om hotellet är ett ”dåligt” val. Om den upptäcker att hotellets kvalitet var för låg reflekterar den över sitt resonemang.
3. **Justering av strategi**: Agenten justerar sin strategi utifrån sin reflektion och byter från ”billigast” till ”högsta_kvalitet”, vilket förbättrar beslutsprocessen i framtida iterationer.

Här är ett exempel:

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

#### Agenters metakognitiva förmågor

Det centrala här är agentens förmåga att:
- Utvärdera sina tidigare val och sin beslutsprocess.
- Justera sin strategi utifrån den reflektionen, det vill säga metakognition i praktiken.

Detta är en enkel form av metakognition där systemet kan justera sin resonemangsprocess utifrån intern återkoppling.

### Slutsats

Metakognition är ett kraftfullt verktyg som avsevärt kan förbättra AI-agenters förmågor. Genom att införliva metakognitiva processer kan du utforma agenter som är intelligentare, mer anpassningsbara och effektivare. Använd de ytterligare resurserna för att utforska den fascinerande världen av metakognition i AI-agenter vidare.

### Har du fler frågor om designmönstret metakognition?

Gå med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) för att träffa andra som lär sig, delta i öppna frågestunder och få svar på dina frågor om AI-agenter.

## Föregående lektion

[Designmönster för multiagent](../08-multi-agent/README.md)

## Nästa lektion

[AI-agenter i produktion](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->