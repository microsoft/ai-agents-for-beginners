[![Proiectarea sistemelor multi-agent](../../../translated_images/ro/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(Faceți clic pe imaginea de mai sus pentru a viziona videoclipul acestei lecții)_
# Metacogniția în agenții AI

## Introducere

Notebookul [Python](./code_samples/09-python-agent-framework.ipynb) rulează într-un proiect Foundry folosind autentificarea CLI. Urmați [instrucțiunile de configurare a cursului](../00-course-setup/README.md#verify-your-setup); cheia API prezentată într-un exemplu separat mai jos nu este necesară pentru notebook.

Bun venit la lecția despre metacogniția în agenții AI! Acest capitol este conceput pentru începătorii curioși să afle cum pot agenții AI să reflecteze asupra propriilor procese de gândire. La sfârșitul lecției, veți înțelege conceptele-cheie și veți avea la dispoziție exemple practice pe care le puteți aplica în proiectarea agenților AI cu capacități metacognitive.

## Obiective de învățare

După parcurgerea acestei lecții, veți putea:

1. Să înțelegeți implicațiile buclelor de raționament din definițiile agenților.
2. Să folosiți tehnici de planificare și evaluare pentru a ajuta agenții să se corecteze singuri.
3. Să vă creați propriii agenți capabili să manipuleze codul pentru a îndeplini sarcini.

## Introducere în metacogniție

Metacogniția se referă la procesele cognitive de nivel superior care presupun reflectarea asupra propriului mod de a gândi. În cazul agenților AI, aceasta înseamnă capacitatea de a-și evalua și ajusta acțiunile pe baza conștientizării de sine și a experiențelor anterioare. Metacogniția, sau „gândirea despre gândire”, este un concept important în dezvoltarea sistemelor AI bazate pe agenți. Ea presupune ca sistemele AI să fie conștiente de propriile procese interne și să-și poată monitoriza, regla și adapta comportamentul în consecință. La fel cum facem noi când ne dăm seama de atmosfera dintr-o încăpere sau analizăm o problemă. Această conștientizare de sine poate ajuta sistemele AI să ia decizii mai bune, să identifice erori și să-și îmbunătățească performanța în timp — revenind astfel la testul Turing și la dezbaterea privind posibilitatea ca AI să preia controlul.

În contextul sistemelor AI bazate pe agenți, metacogniția poate ajuta la abordarea mai multor provocări, precum:
- Transparență: asigurarea faptului că sistemele AI își pot explica raționamentele și deciziile.
- Raționament: îmbunătățirea capacității sistemelor AI de a sintetiza informații și de a lua decizii bine fundamentate.
- Adaptare: permiterea sistemelor AI să se adapteze la medii noi și la condiții în schimbare.
- Percepție: îmbunătățirea acurateței sistemelor AI în recunoașterea și interpretarea datelor din mediul lor.

### Ce este metacogniția?

Metacogniția, sau „gândirea despre gândire”, este un proces cognitiv de nivel superior care presupune conștientizarea și autoreglarea propriilor procese cognitive. În domeniul AI, metacogniția le permite agenților să-și evalueze și să-și adapteze strategiile și acțiunile, ceea ce duce la capacități mai bune de rezolvare a problemelor și de luare a deciziilor. Înțelegând metacogniția, puteți proiecta agenți AI care nu sunt doar mai inteligenți, ci și mai adaptabili și mai eficienți. În cazul metacogniției autentice, AI-ul ar raționa explicit despre propriul raționament.

Exemplu: „Am prioritizat zborurile mai ieftine pentru că… s-ar putea să fi omis zborurile directe, așa că voi verifica din nou.”.
Urmărirea modului sau motivului pentru care a ales o anumită rută.
- Observarea faptului că a făcut greșeli bazându-se prea mult pe preferințele utilizatorului din interacțiunea anterioară și modificarea strategiei de luare a deciziilor, nu doar a recomandării finale.
- Diagnosticarea unor tipare precum: „Ori de câte ori observ că utilizatorul spune «prea aglomerat», nu ar trebui doar să elimin anumite atracții, ci și să reflectez asupra faptului că metoda mea de selectare a «atracțiilor de top» este defectuoasă dacă le ordonez întotdeauna după popularitate.”

### Importanța metacogniției în agenții AI

Metacogniția joacă un rol esențial în proiectarea agenților AI din mai multe motive:

![Importanța metacogniției](../../../translated_images/ro/importance-of-metacognition.b381afe9aae352f7.webp)

- Auto-reflecție: agenții își pot evalua propria performanță și pot identifica aspectele care necesită îmbunătățiri.
- Adaptabilitate: agenții își pot modifica strategiile pe baza experiențelor anterioare și a schimbărilor din mediu.
- Corectarea erorilor: agenții pot detecta și corecta autonom erorile, obținând astfel rezultate mai precise.
- Gestionarea resurselor: agenții pot optimiza utilizarea resurselor, precum timpul și puterea de calcul, planificându-și și evaluându-și acțiunile.

## Componentele unui agent AI

Înainte de a explora procesele metacognitive, este esențial să înțelegem componentele de bază ale unui agent AI. De regulă, un agent AI este alcătuit din:

- Personalitate: personalitatea și caracteristicile agentului, care definesc modul în care interacționează cu utilizatorii.
- Instrumente: capacitățile și funcțiile pe care le poate îndeplini agentul.
- Competențe: cunoștințele și expertiza agentului.

Aceste componente lucrează împreună pentru a crea o „unitate de expertiză” capabilă să îndeplinească sarcini specifice.

**Exemplu**:
Să luăm exemplul unui agent de turism, un serviciu de agenți care nu doar vă planifică vacanța, ci își adaptează și traseul pe baza datelor în timp real și a experiențelor din călătoriile anterioare ale clienților.

### Exemplu: metacogniția într-un serviciu de agent de turism

Imaginați-vă că proiectați un serviciu de agent de turism bazat pe AI. Acest agent, „Travel Agent”, ajută utilizatorii să-și planifice vacanțele. Pentru a integra metacogniția, Travel Agent trebuie să-și evalueze și să-și ajusteze acțiunile pe baza conștientizării de sine și a experiențelor anterioare. Iată cum ar putea interveni metacogniția:

#### Sarcina curentă

Sarcina curentă este să ajute un utilizator să planifice o călătorie la Paris.

#### Pașii necesari pentru îndeplinirea sarcinii

1. **Colectarea preferințelor utilizatorului**: Întrebați utilizatorul despre datele călătoriei, buget și interese (de exemplu, muzee, gastronomie, cumpărături), precum și despre orice cerințe specifice.
2. **Obținerea informațiilor**: Căutați zboruri, cazări, atracții și restaurante care corespund preferințelor utilizatorului.
3. **Generarea recomandărilor**: Oferiți un itinerar personalizat, cu detalii despre zboruri, rezervări hoteliere și activități sugerate.
4. **Ajustarea pe baza feedbackului**: Cereți utilizatorului feedback despre recomandări și faceți ajustările necesare.

#### Resurse necesare

- Acces la baze de date pentru rezervări de zboruri și hoteluri.
- Informații despre atracțiile și restaurantele din Paris.
- Date despre feedbackul utilizatorilor din interacțiuni anterioare.

#### Experiență și auto-reflecție

Travel Agent folosește metacogniția pentru a-și evalua performanța și a învăța din experiențele anterioare. De exemplu:

1. **Analizarea feedbackului utilizatorilor**: Travel Agent analizează feedbackul utilizatorilor pentru a stabili care recomandări au fost apreciate și care nu. Își ajustează în consecință sugestiile viitoare.
2. **Adaptabilitate**: Dacă un utilizator a menționat anterior că nu-i plac locurile aglomerate, pe viitor Travel Agent va evita să recomande obiective turistice populare în orele de vârf.
3. **Corectarea erorilor**: Dacă Travel Agent a făcut o greșeală la o rezervare anterioară, de exemplu a sugerat un hotel fără locuri disponibile, va învăța să verifice disponibilitatea mai riguros înainte de a face recomandări.

#### Exemplu practic pentru dezvoltatori

Iată un exemplu simplificat al modului în care ar putea arăta codul Travel Agent atunci când integrează metacogniția:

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

#### De ce este importantă metacogniția

- **Auto-reflecție**: Agenții își pot analiza performanța și pot identifica aspectele care necesită îmbunătățiri.
- **Adaptabilitate**: Agenții își pot modifica strategiile în funcție de feedback și de schimbarea condițiilor.
- **Corectarea erorilor**: Agenții pot detecta și corecta autonom greșelile.
- **Gestionarea resurselor**: Agenții pot optimiza utilizarea resurselor, precum timpul și puterea de calcul.

Prin integrarea metacogniției, Travel Agent poate oferi recomandări de călătorie mai personalizate și mai precise, îmbunătățind experiența generală a utilizatorului.

---

## 2. Planificarea în agenți

Planificarea este o componentă esențială a comportamentului agenților AI. Ea presupune stabilirea pașilor necesari pentru atingerea unui obiectiv, ținând cont de starea actuală, de resurse și de posibilele obstacole.

### Elementele planificării

- **Sarcina curentă**: Definiți clar sarcina.
- **Pașii necesari pentru îndeplinirea sarcinii**: Descompuneți sarcina în pași ușor de gestionat.
- **Resurse necesare**: Identificați resursele necesare.
- **Experiență**: Folosiți experiențele anterioare pentru a fundamenta planificarea.

**Exemplu**:
Iată pașii pe care trebuie să-i urmeze Travel Agent pentru a ajuta un utilizator să-și planifice eficient călătoria:

### Pașii pentru Travel Agent

1. **Colectarea preferințelor utilizatorului**
   - Cereți utilizatorului detalii despre datele călătoriei, buget, interese și orice cerințe specifice.
   - Exemple: „Când plănuiți să călătoriți?” „Care este intervalul bugetului dumneavoastră?” „Ce activități vă plac în vacanță?”

2. **Obținerea informațiilor**
   - Căutați opțiuni de călătorie relevante în funcție de preferințele utilizatorului.
   - **Zboruri**: Căutați zboruri disponibile care se încadrează în bugetul utilizatorului și corespund datelor de călătorie preferate.
   - **Cazări**: Găsiți hoteluri sau locuințe de închiriat care corespund preferințelor utilizatorului privind locația, prețul și facilitățile.
   - **Atracții și restaurante**: Identificați atracții populare, activități și opțiuni de luat masa care corespund intereselor utilizatorului.

3. **Generarea recomandărilor**
   - Adunați informațiile obținute într-un itinerar personalizat.
   - Oferiți detalii despre opțiunile de zbor, rezervările hoteliere și activitățile sugerate, adaptând recomandările la preferințele utilizatorului.

4. **Prezentarea itinerarului utilizatorului**
   - Prezentați utilizatorului itinerarul propus, pentru a-l analiza.
   - Exemplu: „Iată un itinerar sugerat pentru călătoria dumneavoastră la Paris. Acesta include detaliile zborurilor, rezervările hoteliere și o listă de activități și restaurante recomandate. Spuneți-mi ce părere aveți!"

5. **Colectarea feedbackului**
   - Cereți utilizatorului feedback despre itinerarul propus.
   - Exemple: „Vă plac opțiunile de zbor?” „Hotelul corespunde nevoilor dumneavoastră?” „Există activități pe care ați dori să le adăugați sau să le eliminați?”

6. **Ajustarea pe baza feedbackului**
   - Modificați itinerarul în funcție de feedbackul utilizatorului.
   - Faceți modificările necesare recomandărilor privind zborurile, cazarea și activitățile, astfel încât acestea să corespundă mai bine preferințelor utilizatorului.

7. **Confirmarea finală**
   - Prezentați utilizatorului itinerarul actualizat pentru confirmarea finală.
   - Exemplu: „Am făcut ajustările pe baza feedbackului dumneavoastră. Iată itinerarul actualizat. Vi se pare totul în regulă?”

8. **Rezervarea și confirmarea rezervărilor**
   - După ce utilizatorul aprobă itinerarul, continuați cu rezervarea zborurilor, a cazărilor și a activităților planificate în avans.
   - Trimiteți utilizatorului detaliile confirmării.

9. **Asistență continuă**
   - Rămâneți la dispoziția utilizatorului pentru orice modificări sau solicitări suplimentare, înaintea călătoriei și pe durata acesteia.
   - Exemplu: „Dacă aveți nevoie de ajutor suplimentar în timpul călătoriei, nu ezitați să mă contactați oricând!"

### Exemplu de interacțiune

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

## 3. Sistem RAG corectiv

Mai întâi, să începem prin a înțelege diferența dintre instrumentul RAG și încărcarea preventivă a contextului

![RAG comparativ cu încărcarea contextului](../../../translated_images/ro/rag-vs-context.9eae588520c00921.webp)

### Generare augmentată prin recuperare (RAG)

RAG combină un sistem de recuperare cu un model generativ. Atunci când se primește o interogare, sistemul de recuperare preia documente sau date relevante dintr-o sursă externă, iar informațiile obținute sunt folosite pentru a completa intrarea modelului generativ. Astfel, modelul poate genera răspunsuri mai precise și mai relevante contextual.

Într-un sistem RAG, agentul preia informații relevante dintr-o bază de cunoștințe și le folosește pentru a genera răspunsuri sau acțiuni adecvate.

### Abordarea RAG corectivă

Abordarea RAG corectivă se concentrează pe utilizarea tehnicilor RAG pentru a corecta erorile și a îmbunătăți acuratețea agenților AI. Aceasta presupune:

1. **Tehnica de formulare a prompturilor**: Folosirea unor prompturi specifice pentru a ghida agentul în recuperarea informațiilor relevante.
2. **Instrument**: Implementarea unor algoritmi și mecanisme care îi permit agentului să evalueze relevanța informațiilor recuperate și să genereze răspunsuri precise.
3. **Evaluare**: Evaluarea continuă a performanței agentului și efectuarea de ajustări pentru a-i îmbunătăți acuratețea și eficiența.

#### Exemplu: RAG corectiv într-un agent de căutare

Să luăm exemplul unui agent de căutare care preia informații de pe web pentru a răspunde la interogările utilizatorilor. Abordarea RAG corectivă ar putea presupune:

1. **Tehnica de formulare a prompturilor**: Formularea interogărilor de căutare pe baza solicitării utilizatorului.
2. **Instrument**: Folosirea algoritmilor de procesare a limbajului natural și de învățare automată pentru a ordona și filtra rezultatele căutării.
3. **Evaluare**: Analizarea feedbackului utilizatorilor pentru a identifica și corecta inexactitățile informațiilor recuperate.

### RAG corectiv în Travel Agent

RAG corectiv (Generarea augmentată prin recuperare) îmbunătățește capacitatea unui sistem AI de a recupera și genera informații, corectând totodată eventualele inexactități. Să vedem cum poate folosi Travel Agent abordarea RAG corectivă pentru a oferi recomandări de călătorie mai precise și mai relevante.

Aceasta presupune:

- **Tehnica de formulare a prompturilor:** Folosirea unor prompturi specifice pentru a ghida agentul în recuperarea informațiilor relevante.
- **Instrument:** Implementarea unor algoritmi și mecanisme care îi permit agentului să evalueze relevanța informațiilor recuperate și să genereze răspunsuri precise.
- **Evaluare:** Evaluarea continuă a performanței agentului și efectuarea de ajustări pentru a-i îmbunătăți acuratețea și eficiența.

#### Pașii pentru implementarea RAG corectiv în Travel Agent

1. **Interacțiunea inițială cu utilizatorul**
   - Travel Agent colectează preferințele inițiale ale utilizatorului, precum destinația, datele călătoriei, bugetul și interesele.
   - Exemplu:

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. **Recuperarea informațiilor**
   - Travel Agent preia informații despre zboruri, cazări, atracții și restaurante în funcție de preferințele utilizatorului.
   - Exemplu:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **Generarea recomandărilor inițiale**
   - Travel Agent folosește informațiile recuperate pentru a genera un itinerar personalizat.
   - Exemplu:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **Colectarea feedbackului utilizatorului**
   - Travel Agent îi cere utilizatorului feedback despre recomandările inițiale.
   - Exemplu:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **Procesul RAG corectiv**
   - **Tehnica de formulare a prompturilor**: Travel Agent formulează interogări de căutare noi pe baza feedbackului utilizatorului.
     - Exemplu:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **Instrument**: Travel Agent folosește algoritmi pentru a ordona și filtra noile rezultate ale căutării, punând accentul pe relevanța lor în funcție de feedbackul utilizatorului.
     - Exemplu:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **Evaluare**: Travel Agent evaluează în mod continuu relevanța și acuratețea recomandărilor sale, analizând feedbackul utilizatorilor și efectuând ajustările necesare.
     - Exemplu:

       ```python
       def adjust_preferences(preferences, feedback):
           if "liked" in feedback:
               preferences["favorites"] = feedback["liked"]
           if "disliked" in feedback:
               preferences["avoid"] = feedback["disliked"]
           return preferences

       preferences = adjust_preferences(preferences, feedback)
       ```

#### Exemplu practic

Iată un exemplu simplificat de cod Python care integrează abordarea RAG corectivă în Travel Agent:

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

### Încărcarea anticipată a contextului

Încărcarea anticipată a contextului presupune încărcarea în model a contextului relevant sau a informațiilor de bază înainte de procesarea unei interogări. Astfel, modelul are acces la aceste informații încă de la început, ceea ce îl poate ajuta să genereze răspunsuri mai bine informate, fără a fi nevoie să recupereze date suplimentare pe parcurs.

Iată un exemplu simplificat despre cum ar putea arăta încărcarea anticipată a contextului într-o aplicație Python pentru un agent de turism:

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

#### Explicație

1. **Inițializare (`__init__` metodă)**: Clasa `TravelAgent` încarcă în prealabil un dicționar cu informații despre destinații populare, precum Paris, Tokyo, New York și Sydney. Acest dicționar include detalii precum țara, moneda, limba și principalele atracții pentru fiecare destinație.

2. **Preluarea informațiilor (`get_destination_info` metodă)**: Atunci când un utilizator întreabă despre o anumită destinație, `get_destination_info` metoda preia informațiile relevante din dicționarul de context încărcat în prealabil.

Prin încărcarea anticipată a contextului, aplicația agentului de turism poate răspunde rapid la întrebările utilizatorilor fără să fie nevoie să preia aceste informații în timp real dintr-o sursă externă. Astfel, aplicația devine mai eficientă și mai receptivă.

### Inițializarea planului cu un obiectiv înainte de iterare

Inițializarea unui plan cu un obiectiv presupune să pornești având în vedere un obiectiv clar sau rezultatul dorit. Definind obiectivul de la bun început, modelul îl poate folosi drept principiu director pe tot parcursul procesului iterativ. Astfel, fiecare iterație contribuie la atingerea rezultatului dorit, iar procesul devine mai eficient și mai concentrat.

Iată un exemplu despre cum ai putea inițializa, cu un obiectiv, un plan de călătorie înainte de iterare, pentru un agent de turism scris în Python:

### Scenariu

Un agent de turism dorește să planifice o vacanță personalizată pentru un client. Obiectivul este crearea unui itinerar care să maximizeze satisfacția clientului, ținând cont de preferințele și bugetul acestuia.

### Pași

1. Stabiliți preferințele și bugetul clientului.
2. Inițializați planul pe baza acestor preferințe.
3. Iterați pentru a rafina planul și a optimiza satisfacția clientului.

#### Cod Python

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

#### Explicația codului

1. **Inițializare (`__init__` metodă)**: Clasa `TravelAgent` este inițializată cu o listă de destinații posibile, fiecare având atribute precum numele, costul și tipul de activitate.

2. **Inițializarea planului (`bootstrap_plan` metodă)**: Această metodă creează un plan de călătorie inițial pe baza preferințelor și a bugetului clientului. Parcurge lista destinațiilor și le adaugă în plan dacă se potrivesc preferințelor clientului și se încadrează în buget.

3. **Potrivirea preferințelor (`match_preferences` metodă)**: Această metodă verifică dacă o destinație se potrivește preferințelor clientului.

4. **Iterarea planului (`iterate_plan` metodă)**: Această metodă rafinează planul inițial încercând să înlocuiască fiecare destinație din plan cu una mai potrivită, ținând cont de preferințele clientului și de constrângerile bugetare.

5. **Calcularea costului (`calculate_cost` metodă)**: Această metodă calculează costul total al planului actual, inclusiv al unei eventuale destinații noi.

#### Exemplu de utilizare

- **Plan inițial**: Agentul de turism creează un plan inițial pe baza preferințelor clientului privind vizitarea obiectivelor turistice și a unui buget de $2000.
- **Plan rafinat**: Agentul de turism iterează planul, optimizându-l în funcție de preferințele și bugetul clientului.

Prin inițializarea planului cu un obiectiv clar (de exemplu, maximizarea satisfacției clientului) și prin iterarea acestuia pentru a-l rafina, agentul de turism poate crea un itinerar personalizat și optimizat pentru client. Această abordare asigură că planul de călătorie ține cont de preferințele și bugetul clientului încă de la început și se îmbunătățește cu fiecare iterație.

### Utilizarea LLM pentru reordonare și punctare

Modelele lingvistice mari (LLM) pot fi folosite pentru reordonare și punctare, evaluând relevanța și calitatea documentelor recuperate sau a răspunsurilor generate. Iată cum funcționează:

**Recuperare:** Etapa inițială de recuperare preia un set de documente sau răspunsuri candidate pe baza interogării.

**Reordonare:** LLM evaluează acești candidați și îi reordonează în funcție de relevanță și calitate. Astfel, cele mai relevante și de înaltă calitate informații sunt prezentate primele.

**Punctare:** LLM atribuie fiecărui candidat un punctaj care reflectă relevanța și calitatea acestuia. Acest lucru ajută la selectarea celui mai bun răspuns sau document pentru utilizator.

Folosind LLM-uri pentru reordonare și punctare, sistemul poate oferi informații mai precise și mai relevante în context, îmbunătățind experiența generală a utilizatorului.

Iată un exemplu despre cum ar putea folosi un agent de turism un model lingvistic mare (LLM) pentru reordonarea și punctarea destinațiilor de călătorie în funcție de preferințele utilizatorului, în Python:

#### Scenariu - Călătorii în funcție de preferințe

Un agent de turism dorește să recomande unui client cele mai bune destinații de călătorie, în funcție de preferințele acestuia. LLM va ajuta la reordonarea și punctarea destinațiilor, astfel încât să fie prezentate cele mai relevante opțiuni.

#### Pași:

1. Colectați preferințele utilizatorului.
2. Preluați o listă cu destinații de călătorie posibile.
3. Folosiți LLM pentru a reordona și puncta destinațiile în funcție de preferințele utilizatorului.

Iată cum puteți actualiza exemplul anterior pentru a folosi Azure OpenAI Services:

#### Cerințe

1. Trebuie să aveți un abonament Azure.
2. Creați o resursă Azure OpenAI și obțineți cheia API.

#### Exemplu de cod Python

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

#### Explicația codului - Preference Booker

1. **Inițializare**: Clasa `TravelAgent` este inițializată cu o listă de destinații de călătorie posibile, fiecare având atribute precum numele și descrierea.

2. **Obținerea recomandărilor (`get_recommendations` metodă)**: Această metodă generează o solicitare pentru serviciul Azure OpenAI pe baza preferințelor utilizatorului și face o cerere HTTP POST către API-ul Azure OpenAI pentru a obține destinații reordonate și punctate.

3. **Generarea solicitării (`generate_prompt` metodă)**: Această metodă construiește o solicitare pentru Azure OpenAI, care include preferințele utilizatorului și lista destinațiilor. Solicitarea îndrumă modelul să reordoneze și să puncteze destinațiile pe baza preferințelor furnizate.

4. **Apel API**: Biblioteca `requests` este utilizată pentru a face o cerere HTTP POST către punctul final al API-ului Azure OpenAI. Răspunsul conține destinațiile reordonate și punctate.

5. **Exemplu de utilizare**: Agentul de turism colectează preferințele utilizatorului (de exemplu, interesul pentru vizitarea obiectivelor turistice și diversitatea culturală) și folosește serviciul Azure OpenAI pentru a obține recomandări de destinații de călătorie reordonate și punctate.

Asigurați-vă că înlocuiți `your_azure_openai_api_key` cu cheia API Azure OpenAI reală și `https://your-endpoint.com/...` cu adresa URL reală a punctului final al implementării Azure OpenAI.

Folosind LLM pentru reordonare și punctare, agentul de turism poate oferi clienților recomandări de călătorie mai personalizate și mai relevante, îmbunătățindu-le experiența generală.

### RAG: tehnică de promptare sau instrument

Generarea augmentată prin recuperare (RAG) poate fi atât o tehnică de promptare, cât și un instrument în dezvoltarea agenților AI. Înțelegerea diferenței dintre cele două vă poate ajuta să utilizați RAG mai eficient în proiectele voastre.

#### RAG ca tehnică de promptare

**Ce este?**

- Ca tehnică de promptare, RAG presupune formularea unor interogări sau solicitări specifice pentru a ghida recuperarea informațiilor relevante dintr-un corpus mare sau dintr-o bază de date. Aceste informații sunt apoi folosite pentru a genera răspunsuri sau acțiuni.

**Cum funcționează:**

1. **Formulați solicitări**: Creați solicitări sau interogări bine structurate, în funcție de sarcina de îndeplinit sau de intrarea utilizatorului.
2. **Recuperați informații**: Folosiți solicitările pentru a căuta date relevante într-o bază de cunoștințe sau într-un set de date existent.
3. **Generați răspunsul**: Combinați informațiile recuperate cu modele de IA generativă pentru a produce un răspuns cuprinzător și coerent.

**Exemplu pentru un agent de turism**:

- Intrarea utilizatorului: „Vreau să vizitez muzee în Paris.”
- Solicitare: „Găsește cele mai bune muzee din Paris.”
- Informații recuperate: detalii despre Muzeul Luvru, Musée d'Orsay etc.
- Răspuns generat: „Iată câteva dintre cele mai bune muzee din Paris: Muzeul Luvru, Musée d'Orsay și Centre Pompidou.”

#### RAG ca instrument

**Ce este?**

- Ca instrument, RAG este un sistem integrat care automatizează procesul de recuperare și generare, facilitând implementarea unor funcționalități AI complexe de către dezvoltatori, fără să fie nevoie să formuleze manual solicitări pentru fiecare interogare.

**Cum funcționează:**

1. **Integrare**: Încorporați RAG în arhitectura agentului AI, permițându-i să gestioneze automat sarcinile de recuperare și generare.
2. **Automatizare**: Instrumentul gestionează întregul proces, de la primirea intrării utilizatorului până la generarea răspunsului final, fără să fie necesare solicitări explicite pentru fiecare etapă.
3. **Eficiență**: Îmbunătățește performanța agentului prin simplificarea procesului de recuperare și generare, permițând răspunsuri mai rapide și mai precise.

**Exemplu pentru un agent de turism**:

- Intrarea utilizatorului: „Vreau să vizitez muzee în Paris.”
- Instrumentul RAG: recuperează automat informații despre muzee și generează un răspuns.
- Răspuns generat: „Iată câteva dintre cele mai bune muzee din Paris: Muzeul Luvru, Musée d'Orsay și Centre Pompidou.”

### Comparație

| Aspect                 | Tehnică de promptare                                        | Instrument                                                  |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **Manual versus automat**| Formulare manuală a solicitărilor pentru fiecare interogare.               | Proces automatizat de recuperare și generare.       |
| **Control**            | Oferă mai mult control asupra procesului de recuperare.             | Simplifică și automatizează recuperarea și generarea.|
| **Flexibilitate**        | Permite solicitări personalizate, adaptate nevoilor specifice.      | Mai eficient pentru implementări la scară largă.       |
| **Complexitate**         | Necesită formularea și ajustarea solicitărilor.                  | Mai ușor de integrat în arhitectura unui agent AI. |

### Exemple practice

**Exemplu de tehnică de promptare:**

```python
def search_museums_in_paris():
    prompt = "Find top museums in Paris"
    search_results = search_web(prompt)
    return search_results

museums = search_museums_in_paris()
print("Top Museums in Paris:", museums)
```

**Exemplu de instrument:**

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

### Evaluarea relevanței

Evaluarea relevanței este un aspect esențial al performanței agenților AI. Aceasta asigură că informațiile recuperate și generate de agent sunt adecvate, precise și utile pentru utilizator. Să vedem cum poate fi evaluată relevanța agenților AI, inclusiv prin exemple și tehnici practice.

#### Concepte-cheie pentru evaluarea relevanței

1. **Conștientizarea contextului**:
   - Agentul trebuie să înțeleagă contextul interogării utilizatorului pentru a recupera și genera informații relevante.
   - Exemplu: dacă un utilizator întreabă care sunt „cele mai bune restaurante din Paris”, agentul ar trebui să țină cont de preferințele utilizatorului, precum tipul de bucătărie și bugetul.

2. **Precizie**:
   - Informațiile furnizate de agent ar trebui să fie corecte din punct de vedere factual și actualizate.
   - Exemplu: recomandarea unor restaurante deschise în prezent și cu recenzii bune, în locul unor opțiuni învechite sau închise.

3. **Intenția utilizatorului**:
   - Agentul ar trebui să deducă intenția utilizatorului din spatele interogării, pentru a furniza cele mai relevante informații.
   - Exemplu: dacă un utilizator caută „hoteluri accesibile”, agentul ar trebui să acorde prioritate opțiunilor ieftine.

4. **Buclă de feedback**:
   - Colectarea și analizarea continuă a feedbackului utilizatorilor ajută agentul să-și rafineze procesul de evaluare a relevanței.
   - Exemplu: integrarea evaluărilor și a feedbackului utilizatorilor despre recomandările anterioare pentru a îmbunătăți răspunsurile viitoare.

#### Tehnici practice de evaluare a relevanței

1. **Punctarea relevanței**:
   - Atribuiți fiecărui element recuperat un punctaj de relevanță, în funcție de cât de bine corespunde interogării și preferințelor utilizatorului.
   - Exemplu:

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

2. **Filtrare și ordonare**:
   - Eliminați elementele irelevante și ordonați-le pe cele rămase în funcție de punctajele de relevanță.
   - Exemplu:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **Procesarea limbajului natural (NLP)**:
   - Folosiți tehnici NLP pentru a înțelege interogarea utilizatorului și a recupera informații relevante.
   - Exemplu:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **Integrarea feedbackului utilizatorilor**:
   - Colectați feedbackul utilizatorilor despre recomandările oferite și folosiți-l pentru a ajusta evaluările viitoare ale relevanței.
   - Exemplu:

     ```python
     def adjust_based_on_feedback(feedback, items):
         for item in items:
             if item['name'] in feedback['liked']:
                 item['relevance'] += 1
             if item['name'] in feedback['disliked']:
                 item['relevance'] -= 1
         return items
     ```

#### Exemplu: evaluarea relevanței într-un agent de turism

Iată un exemplu practic despre cum poate agentul de turism să evalueze relevanța recomandărilor de călătorie:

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

### Căutarea în funcție de intenție

Căutarea în funcție de intenție presupune înțelegerea și interpretarea scopului sau obiectivului subiacent al interogării unui utilizator, pentru a recupera și genera cele mai relevante și utile informații. Această abordare depășește simpla potrivire a cuvintelor-cheie și se concentrează asupra înțelegerii nevoilor și contextului real al utilizatorului.

#### Concepte-cheie privind căutarea în funcție de intenție

1. **Înțelegerea intenției utilizatorului**:
   - Intenția utilizatorului poate fi clasificată în trei tipuri principale: informațională, de navigare și tranzacțională.
     - **Intenție informațională**: Utilizatorul caută informații despre un subiect (de exemplu, „Care sunt cele mai bune muzee din Paris?”).
     - **Intenție de navigare**: Utilizatorul dorește să acceseze un anumit site web sau o anumită pagină (de exemplu, „site-ul oficial al Muzeului Luvru”).
     - **Intenție tranzacțională**: Utilizatorul dorește să efectueze o tranzacție, cum ar fi rezervarea unui zbor sau efectuarea unei achiziții (de exemplu, „Rezervă un zbor spre Paris”).

2. **Conștientizarea contextului**:
   - Analizarea contextului interogării utilizatorului ajută la identificarea corectă a intenției acestuia. Aceasta presupune luarea în considerare a interacțiunilor anterioare, a preferințelor utilizatorului și a detaliilor specifice interogării curente.

3. **Procesarea limbajului natural (NLP)**:
   - Tehnicile NLP sunt folosite pentru a înțelege și interpreta interogările în limbaj natural furnizate de utilizatori. Acestea includ sarcini precum recunoașterea entităților, analiza sentimentelor și analizarea interogărilor.

4. **Personalizare**:
   - Personalizarea rezultatelor căutării pe baza istoricului, preferințelor și feedbackului utilizatorului îmbunătățește relevanța informațiilor recuperate.

#### Exemplu practic: căutarea în funcție de intenție într-un agent de turism

Să luăm agentul de turism drept exemplu pentru a vedea cum poate fi implementată căutarea în funcție de intenție.

1. **Colectarea preferințelor utilizatorului**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Înțelegerea intenției utilizatorului**

   ```python
   def identify_intent(query):
       if "book" in query or "purchase" in query:
           return "transactional"
       elif "website" in query or "official" in query:
           return "navigational"
       else:
           return "informational"
   ```

3. **Conștientizarea contextului**

   ```python
   def analyze_context(query, user_history):
       # Combine current query with user history to understand context
       context = {
           "current_query": query,
           "user_history": user_history
       }
       return context
   ```

4. **Căutarea și personalizarea rezultatelor**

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

5. **Exemplu de utilizare**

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

## 4. Generarea de cod ca instrument

Agenții care generează cod folosesc modele de IA pentru a scrie și a executa cod, rezolvând probleme complexe și automatizând sarcini.

### Agenți care generează cod

Agenții care generează cod folosesc modele de IA generativă pentru a scrie și a executa cod. Acești agenți pot rezolva probleme complexe, automatiza sarcini și oferi informații valoroase prin generarea și rularea codului în diverse limbaje de programare.

#### Aplicații practice

1. **Generarea automată de cod**: Generează fragmente de cod pentru sarcini specifice, precum analiza datelor, extragerea datelor de pe web sau învățarea automată.
2. **SQL ca RAG**: Folosește interogări SQL pentru a prelua și manipula date din baze de date.
3. **Rezolvarea problemelor**: Creează și execută cod pentru a rezolva probleme specifice, precum optimizarea algoritmilor sau analiza datelor.

#### Exemplu: agent de generare a codului pentru analiza datelor

Imaginează-ți că proiectezi un agent care generează cod. Iată cum ar putea funcționa:

1. **Sarcină**: Analizează un set de date pentru a identifica tendințe și tipare.
2. **Pași**:
   - Încarcă setul de date într-un instrument de analiză a datelor.
   - Generează interogări SQL pentru a filtra și agrega datele.
   - Execută interogările și preia rezultatele.
   - Folosește rezultatele pentru a genera vizualizări și informații utile.
3. **Resurse necesare**: Acces la setul de date, la instrumente de analiză a datelor și la funcționalități SQL.
4. **Experiență**: Folosește rezultatele analizelor anterioare pentru a îmbunătăți acuratețea și relevanța analizelor viitoare.

### Exemplu: agent de generare a codului pentru agenția de turism

În acest exemplu, vom proiecta un agent care generează cod, Travel Agent, pentru a-i ajuta pe utilizatori să-și planifice călătoriile prin generarea și executarea de cod. Acest agent poate gestiona sarcini precum preluarea opțiunilor de călătorie, filtrarea rezultatelor și alcătuirea unui itinerar folosind IA generativă.

#### Prezentarea generală a agentului de generare a codului

1. **Colectarea preferințelor utilizatorului**: Colectează informații de la utilizator, precum destinația, datele călătoriei, bugetul și interesele.
2. **Generarea codului pentru preluarea datelor**: Generează fragmente de cod pentru a prelua date despre zboruri, hoteluri și atracții.
3. **Executarea codului generat**: Rulează codul generat pentru a prelua informații în timp real.
4. **Generarea itinerarului**: Adună datele preluate într-un plan de călătorie personalizat.
5. **Ajustarea pe baza feedbackului**: Primește feedback de la utilizator și, dacă este necesar, regenerează codul pentru a rafina rezultatele.

#### Implementare pas cu pas

1. **Colectarea preferințelor utilizatorului**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Generarea codului pentru preluarea datelor**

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

3. **Executarea codului generat**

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

4. **Generarea itinerarului**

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

5. **Ajustarea pe baza feedbackului**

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

### Valorificarea conștientizării mediului și a raționamentului

Procesul de generare a interogărilor poate fi îmbunătățit prin valorificarea conștientizării mediului și a raționamentului, pe baza schemei tabelului.

Iată un exemplu despre cum se poate face acest lucru:

1. **Înțelegerea schemei**: Sistemul va înțelege schema tabelului și va folosi aceste informații pentru a fundamenta generarea interogărilor.
2. **Ajustarea pe baza feedbackului**: Sistemul va ajusta preferințele utilizatorului pe baza feedbackului și va raționa cu privire la câmpurile din schemă care trebuie actualizate.
3. **Generarea și executarea interogărilor**: Sistemul va genera și executa interogări pentru a prelua date actualizate despre zboruri și hoteluri, pe baza noilor preferințe.

Iată un exemplu de cod Python actualizat, care încorporează aceste concepte:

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

#### Explicație - Rezervarea pe baza feedbackului

1. **Conștientizarea schemei**: Dicționarul `schema` definește modul în care trebuie ajustate preferințele pe baza feedbackului. Include câmpuri precum `favorites` și `avoid`, cu ajustările corespunzătoare.
2. **Ajustarea preferințelor (`adjust_based_on_feedback` metoda)**: Această metodă ajustează preferințele pe baza feedbackului utilizatorului și a schemei.
3. **Ajustări bazate pe mediu (`adjust_based_on_environment` metoda)**: Această metodă personalizează ajustările pe baza schemei și a feedbackului.
4. **Generarea și executarea interogărilor**: Sistemul generează cod pentru a prelua date actualizate despre zboruri și hoteluri, pe baza preferințelor ajustate, și simulează executarea acestor interogări.
5. **Generarea itinerarului**: Sistemul creează un itinerar actualizat pe baza noilor date despre zboruri, hoteluri și atracții.

Făcând sistemul conștient de mediu și bazând raționamentul pe schemă, acesta poate genera interogări mai exacte și mai relevante, ceea ce duce la recomandări de călătorie mai bune și la o experiență mai personalizată pentru utilizator.

### Utilizarea SQL ca tehnică de generare augmentată prin recuperare (RAG) Tehnică

SQL (Limbajul de interogare structurat) este un instrument puternic pentru interacțiunea cu bazele de date. Atunci când este folosit ca parte a unei abordări de generare augmentată prin recuperare (RAG) , SQL poate prelua date relevante din baze de date pentru a fundamenta și genera răspunsuri sau acțiuni ale agenților IA. Să vedem cum poate fi folosit SQL ca tehnică RAG în contextul Travel Agent.

#### Concepte-cheie

1. **Interacțiunea cu baza de date**:
   - SQL este folosit pentru a interoga baze de date, a prelua informații relevante și a manipula date.
   - Exemplu: preluarea detaliilor despre zboruri, a informațiilor despre hoteluri și a atracțiilor dintr-o bază de date de călătorii.

2. **Integrarea cu RAG**:
   - Interogările SQL sunt generate pe baza datelor introduse și a preferințelor utilizatorului.
   - Datele preluate sunt apoi folosite pentru a genera recomandări sau acțiuni personalizate.

3. **Generarea dinamică a interogărilor**:
   - Agentul IA generează interogări SQL dinamice pe baza contextului și a nevoilor utilizatorului.
   - Exemplu: personalizarea interogărilor SQL pentru a filtra rezultatele în funcție de buget, date și interese.

#### Aplicații

- **Generarea automată de cod**: Generează fragmente de cod pentru sarcini specifice.
- **SQL ca RAG**: Folosește interogări SQL pentru a manipula date.
- **Rezolvarea problemelor**: Creează și execută cod pentru a rezolva probleme.

**Exemplu**:
Un agent de analiză a datelor:

1. **Sarcină**: Analizează un set de date pentru a găsi tendințe.
2. **Pași**:
   - Încarcă setul de date.
   - Generează interogări SQL pentru a filtra datele.
   - Execută interogările și preia rezultatele.
   - Generează vizualizări și informații utile.
3. **Resurse**: Acces la setul de date și funcționalități SQL.
4. **Experiență**: Folosește rezultatele anterioare pentru a îmbunătăți analizele viitoare.

#### Exemplu practic: utilizarea SQL în Travel Agent

1. **Colectarea preferințelor utilizatorului**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Generarea interogărilor SQL**

   ```python
   def generate_sql_query(table, preferences):
       query = f"SELECT * FROM {table} WHERE "
       conditions = []
       for key, value in preferences.items():
           conditions.append(f"{key}='{value}'")
       query += " AND ".join(conditions)
       return query
   ```

3. **Executarea interogărilor SQL**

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

4. **Generarea recomandărilor**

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

#### Exemple de interogări SQL

1. **Interogare pentru zboruri**

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. **Interogare pentru hoteluri**

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. **Interogare pentru atracții**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

Valorificând SQL ca parte a tehnicii de generare augmentată prin recuperare (RAG) , agenții IA precum Travel Agent pot prelua și utiliza dinamic date relevante pentru a oferi recomandări exacte și personalizate.

### Exemplu de metacogniție

Pentru a demonstra o implementare a metacogniției, să creăm un agent simplu care *reflectează asupra procesului său decizional* în timp ce rezolvă o problemă. În acest exemplu, vom construi un sistem în care un agent încearcă să aleagă hotelul optim, apoi își evaluează propriul raționament și își ajustează strategia atunci când face greșeli sau alegeri suboptimale.

Vom simula acest lucru cu un exemplu de bază, în care agentul selectează hoteluri pe baza unei combinații între preț și calitate, dar își va „analiza” deciziile și se va ajusta în consecință.

#### Cum ilustrează acest lucru metacogniția:

1. **Decizia inițială**: Agentul va alege cel mai ieftin hotel, fără să înțeleagă impactul asupra calității.
2. **Reflecție și evaluare**: După alegerea inițială, agentul va verifica, pe baza feedbackului utilizatorului, dacă hotelul este o alegere „proastă”. Dacă descoperă că nivelul de calitate al hotelului a fost prea scăzut, își analizează raționamentul.
3. **Ajustarea strategiei**: Agentul își ajustează strategia pe baza reflecției și trece de la „cel mai ieftin” la „highest_quality”, îmbunătățindu-și astfel procesul decizional în iterațiile viitoare.

Iată un exemplu:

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

#### Capacitățile metacognitive ale agenților

Elementul-cheie aici este capacitatea agentului de a:
- Evalua alegerile și procesul decizional anterior.
- Își ajusta strategia pe baza acestei reflecții, adică de a pune metacogniția în practică.

Aceasta este o formă simplă de metacogniție, în care sistemul poate să-și ajusteze procesul de raționament pe baza feedbackului intern.

### Concluzie

Metacogniția este un instrument puternic, care poate îmbunătăți semnificativ capacitățile agenților IA. Prin încorporarea proceselor metacognitive, poți proiecta agenți mai inteligenți, adaptabili și eficienți. Folosește resursele suplimentare pentru a explora mai departe fascinanta lume a metacogniției în agenții IA.

### Ai mai multe întrebări despre tiparul de proiectare bazat pe metacogniție?

Alătură-te [serverului Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) pentru a întâlni alți cursanți, a participa la sesiuni cu experți și a primi răspunsuri la întrebările tale despre agenții IA.

## Lecția anterioară

[Tipar de proiectare multi-agent](../08-multi-agent/README.md)

## Lecția următoare

[Agenții IA în producție](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->