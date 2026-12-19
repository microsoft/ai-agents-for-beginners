[![Projektowanie systemów wieloagentowych](../../../translated_images/pl/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(Kliknij powyższy obraz, aby obejrzeć film z tej lekcji)_
# Metapoznanie w agentach AI

## Wprowadzenie

Ten [notatnik Python](./code_samples/09-python-agent-framework.ipynb) działa w projekcie Foundry przy użyciu logowania przez CLI. Postępuj zgodnie z instrukcjami [konfiguracji kursu](../00-course-setup/README.md#verify-your-setup); klucz API pokazany w osobnym przykładzie poniżej nie jest wymagany do korzystania z notatnika.

Witamy na lekcji poświęconej metapoznaniu w agentach AI! Ten rozdział jest przeznaczony dla początkujących, którzy chcą dowiedzieć się, jak agenci AI mogą analizować własne procesy myślowe. Po ukończeniu lekcji poznasz kluczowe pojęcia i praktyczne przykłady, które pomogą Ci zastosować metapoznanie przy projektowaniu agentów AI.

## Cele nauki

Po ukończeniu tej lekcji będziesz umieć:

1. Zrozumieć konsekwencje pętli rozumowania w definicjach agentów.
2. Stosować techniki planowania i oceny, aby pomóc agentom w samodzielnym korygowaniu działań.
3. Tworzyć własnych agentów zdolnych do modyfikowania kodu w celu wykonywania zadań.

## Wprowadzenie do metapoznania

Metapoznanie odnosi się do wyższych procesów poznawczych polegających na myśleniu o własnym myśleniu. W przypadku agentów AI oznacza to zdolność do oceny i dostosowywania działań na podstawie samoświadomości i wcześniejszych doświadczeń. Metapoznanie, czyli „myślenie o myśleniu”, to ważne pojęcie w rozwoju agentowych systemów AI. Polega na tym, że systemy AI są świadome własnych procesów wewnętrznych oraz potrafią monitorować i regulować swoje zachowanie, a także odpowiednio je dostosowywać. Podobnie jak my, gdy odczytujemy sytuację lub analizujemy problem. Ta samoświadomość może pomóc systemom AI podejmować lepsze decyzje, identyfikować błędy i z czasem poprawiać skuteczność — ponownie nawiązując do testu Turinga i debaty na temat tego, czy AI przejmie kontrolę.

W kontekście agentowych systemów AI metapoznanie może pomóc sprostać kilku wyzwaniom, takim jak:
- Przejrzystość: zapewnienie, że systemy AI potrafią wyjaśniać swoje rozumowanie i decyzje.
- Rozumowanie: zwiększenie zdolności systemów AI do syntezy informacji i podejmowania trafnych decyzji.
- Adaptacja: umożliwienie systemom AI dostosowywania się do nowych środowisk i zmieniających się warunków.
- Percepcja: poprawa dokładności systemów AI w rozpoznawaniu i interpretowaniu danych z otoczenia.

### Czym jest metapoznanie?

Metapoznanie, czyli „myślenie o myśleniu”, to wyższy proces poznawczy obejmujący samoświadomość i samoregulację własnych procesów poznawczych. W dziedzinie AI metapoznanie umożliwia agentom ocenę i dostosowywanie strategii oraz działań, co przekłada się na lepsze rozwiązywanie problemów i podejmowanie decyzji. Rozumiejąc metapoznanie, możesz projektować agentów AI, którzy są nie tylko inteligentniejsi, ale też bardziej elastyczni i wydajni. Prawdziwe metapoznanie oznaczałoby, że AI jawnie rozumuje na temat własnego rozumowania.

Przykład: „Wybierałem tańsze loty, ponieważ… Mogę przeoczyć loty bezpośrednie, więc sprawdzę ponownie”.
Śledzenie tego, jak lub dlaczego wybrano daną trasę.
- Zauważenie, że błędy wynikały z nadmiernego polegania na preferencjach użytkownika z poprzedniego razu, i zmodyfikowanie strategii podejmowania decyzji, a nie tylko końcowej rekomendacji.
- Diagnozowanie wzorców, takich jak: „Gdy użytkownik mówi, że jest «zbyt tłoczno», nie powinienem tylko usuwać niektórych atrakcji, ale też zauważyć, że moja metoda wybierania «największych atrakcji» jest wadliwa, jeśli zawsze szereguję je według popularności”.

### Znaczenie metapoznania w agentach AI

Metapoznanie odgrywa kluczową rolę w projektowaniu agentów AI z kilku powodów:

![Znaczenie metapoznania](../../../translated_images/pl/importance-of-metacognition.b381afe9aae352f7.webp)

- Autorefleksja: agenci mogą oceniać własne działanie i identyfikować obszary wymagające poprawy.
- Zdolność adaptacji: agenci mogą modyfikować swoje strategie na podstawie wcześniejszych doświadczeń i zmieniającego się otoczenia.
- Korygowanie błędów: agenci mogą samodzielnie wykrywać i korygować błędy, uzyskując dokładniejsze wyniki.
- Zarządzanie zasobami: agenci mogą optymalizować wykorzystanie zasobów, takich jak czas i moc obliczeniowa, planując i oceniając swoje działania.

## Komponenty agenta AI

Zanim przejdziemy do procesów metapoznawczych, warto poznać podstawowe komponenty agenta AI. Agent AI zazwyczaj składa się z:

- Persony: osobowości i cech agenta, które określają sposób jego interakcji z użytkownikami.
- Narzędzi: możliwości i funkcji, z których agent może korzystać.
- Umiejętności: wiedzy i doświadczenia, które posiada agent.

Te komponenty współdziałają, tworząc „jednostkę ekspercką” zdolną do wykonywania konkretnych zadań.

**Przykład**:
Rozważmy agenta podróży — usługę, która nie tylko planuje wakacje, ale też dostosowuje trasę na podstawie danych w czasie rzeczywistym i wcześniejszych doświadczeń klientów.

### Przykład: metapoznanie w usłudze agenta podróży

Wyobraź sobie, że projektujesz usługę agenta podróży opartą na AI. Ten agent, „Travel Agent”, pomaga użytkownikom planować wakacje. Aby uwzględnić metapoznanie, Travel Agent musi oceniać i dostosowywać swoje działania na podstawie samoświadomości i wcześniejszych doświadczeń. Oto, jak może się ono przydać:

#### Bieżące zadanie

Bieżącym zadaniem jest pomoc użytkownikowi w zaplanowaniu podróży do Paryża.

#### Kroki do wykonania zadania

1. **Zebranie preferencji użytkownika**: Zapytaj użytkownika o daty podróży, budżet i zainteresowania (np. muzea, kuchnia, zakupy), a także o wszelkie szczególne wymagania.
2. **Wyszukanie informacji**: Wyszukaj loty, miejsca noclegowe, atrakcje i restauracje odpowiadające preferencjom użytkownika.
3. **Przygotowanie rekomendacji**: Przedstaw spersonalizowany plan podróży zawierający szczegóły lotów, rezerwacje hotelowe i sugerowane atrakcje.
4. **Dostosowanie na podstawie opinii**: Poproś użytkownika o opinię na temat rekomendacji i wprowadź niezbędne zmiany.

#### Wymagane zasoby

- Dostęp do baz danych rezerwacji lotów i hoteli.
- Informacje o atrakcjach i restauracjach w Paryżu.
- Dane o opiniach użytkowników z wcześniejszych interakcji.

#### Doświadczenie i autorefleksja

Travel Agent wykorzystuje metapoznanie, aby oceniać swoje działanie i uczyć się na podstawie wcześniejszych doświadczeń. Na przykład:

1. **Analiza opinii użytkowników**: Travel Agent analizuje opinie użytkowników, aby ustalić, które rekomendacje spotkały się z dobrym przyjęciem, a które nie. Odpowiednio dostosowuje przyszłe sugestie.
2. **Zdolność adaptacji**: Jeśli użytkownik wcześniej wspomniał, że nie lubi zatłoczonych miejsc, Travel Agent będzie w przyszłości unikać polecania popularnych atrakcji turystycznych w godzinach szczytu.
3. **Korygowanie błędów**: Jeśli Travel Agent popełnił błąd przy wcześniejszej rezerwacji, na przykład polecił hotel, w którym nie było wolnych miejsc, nauczy się dokładniej sprawdzać dostępność przed przedstawieniem rekomendacji.

#### Praktyczny przykład dla programistów

Oto uproszczony przykład tego, jak może wyglądać kod Travel Agent uwzględniający metapoznanie:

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

#### Dlaczego metapoznanie ma znaczenie

- **Autorefleksja**: Agenci mogą analizować swoje działanie i identyfikować obszary wymagające poprawy.
- **Zdolność adaptacji**: Agenci mogą modyfikować strategie na podstawie opinii i zmieniających się warunków.
- **Korygowanie błędów**: Agenci mogą samodzielnie wykrywać i korygować błędy.
- **Zarządzanie zasobami**: Agenci mogą optymalizować wykorzystanie zasobów, takich jak czas i moc obliczeniowa.

Dzięki uwzględnieniu metapoznania Travel Agent może przedstawiać bardziej spersonalizowane i dokładne rekomendacje podróży, poprawiając ogólne wrażenia użytkowników.

---

## 2. Planowanie u agentów

Planowanie jest kluczowym elementem działania agentów AI. Polega na określeniu kroków potrzebnych do osiągnięcia celu, z uwzględnieniem bieżącego stanu, zasobów i możliwych przeszkód.

### Elementy planowania

- **Bieżące zadanie**: Jasno określ zadanie.
- **Kroki do wykonania zadania**: Podziel zadanie na możliwe do wykonania etapy.
- **Wymagane zasoby**: Określ potrzebne zasoby.
- **Doświadczenie**: Wykorzystaj wcześniejsze doświadczenia przy planowaniu.

**Przykład**:
Oto kroki, które musi wykonać Travel Agent, aby skutecznie pomóc użytkownikowi zaplanować podróż:

### Kroki dla Travel Agent

1. **Zebranie preferencji użytkownika**
   - Zapytaj użytkownika o szczegóły dotyczące dat podróży, budżetu, zainteresowań i wszelkich szczególnych wymagań.
   - Przykłady: „Kiedy planujesz podróż?” „Jaki jest Twój przedział budżetowy?” „Jakie aktywności lubisz podczas wakacji?”

2. **Wyszukanie informacji**
   - Wyszukaj odpowiednie opcje podróży na podstawie preferencji użytkownika.
   - **Loty**: Znajdź dostępne loty mieszczące się w budżecie użytkownika i odpowiadające preferowanym datom podróży.
   - **Miejsca noclegowe**: Znajdź hotele lub obiekty na wynajem odpowiadające preferencjom użytkownika dotyczącym lokalizacji, ceny i udogodnień.
   - **Atrakcje i restauracje**: Wskaż popularne atrakcje, aktywności i lokale gastronomiczne odpowiadające zainteresowaniom użytkownika.

3. **Przygotowanie rekomendacji**
   - Zestaw wyszukane informacje w spersonalizowany plan podróży.
   - Podaj szczegóły, takie jak opcje lotów, rezerwacje hotelowe i sugerowane atrakcje, dopasowując rekomendacje do preferencji użytkownika.

4. **Przedstawienie planu podróży użytkownikowi**
   - Udostępnij użytkownikowi proponowany plan podróży do sprawdzenia.
   - Przykład: „Oto proponowany plan Twojej podróży do Paryża. Zawiera szczegóły lotów, rezerwacje hotelowe oraz listę polecanych atrakcji i restauracji. Daj znać, co o nim sądzisz!"

5. **Zebranie opinii**
   - Poproś użytkownika o opinię na temat proponowanego planu podróży.
   - Przykłady: „Czy odpowiadają Ci te opcje lotów?” „Czy hotel spełnia Twoje potrzeby?” „Czy chcesz dodać lub usunąć jakieś atrakcje?”

6. **Dostosowanie na podstawie opinii**
   - Zmodyfikuj plan podróży na podstawie opinii użytkownika.
   - Wprowadź niezbędne zmiany w rekomendacjach dotyczących lotów, noclegów i atrakcji, aby lepiej dopasować je do preferencji użytkownika.

7. **Końcowe potwierdzenie**
   - Przedstaw użytkownikowi zaktualizowany plan podróży do ostatecznego potwierdzenia.
   - Przykład: „Wprowadziłem zmiany zgodnie z Twoją opinią. Oto zaktualizowany plan podróży. Czy wszystko wygląda dobrze?”

8. **Rezerwacja i potwierdzenie**
   - Gdy użytkownik zaakceptuje plan podróży, zarezerwuj loty, noclegi i wszelkie zaplanowane wcześniej atrakcje.
   - Wyślij użytkownikowi szczegóły potwierdzenia.

9. **Bieżące wsparcie**
   - Pozostań do dyspozycji użytkownika w razie zmian lub dodatkowych próśb przed podróżą i w jej trakcie.
   - Przykład: „Jeśli podczas podróży będziesz potrzebować dalszej pomocy, skontaktuj się ze mną w dowolnej chwili!"

### Przykładowa interakcja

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

## 3. System RAG z korektą

Najpierw przyjrzyjmy się różnicy między narzędziem RAG a wstępnym ładowaniem kontekstu

![RAG a ładowanie kontekstu](../../../translated_images/pl/rag-vs-context.9eae588520c00921.webp)

### Generowanie wspomagane wyszukiwaniem (RAG)

RAG łączy system wyszukiwania z modelem generatywnym. Po otrzymaniu zapytania system wyszukiwania pobiera odpowiednie dokumenty lub dane ze źródła zewnętrznego, a pobrane informacje uzupełniają dane wejściowe modelu generatywnego. Dzięki temu model może generować dokładniejsze odpowiedzi, lepiej dopasowane do kontekstu.

W systemie RAG agent pobiera odpowiednie informacje z bazy wiedzy i wykorzystuje je do generowania trafnych odpowiedzi lub działań.

### Podejście Corrective RAG

Podejście Corrective RAG koncentruje się na wykorzystaniu technik RAG do korygowania błędów i poprawiania dokładności agentów AI. Obejmuje ono:

1. **Technika promptowania**: Stosowanie określonych promptów, które pomagają agentowi wyszukiwać odpowiednie informacje.
2. **Narzędzie**: Implementowanie algorytmów i mechanizmów umożliwiających agentowi ocenę trafności pobranych informacji i generowanie dokładnych odpowiedzi.
3. **Ocena**: Ciągłe ocenianie działania agenta i wprowadzanie zmian, aby poprawić jego dokładność i wydajność.

#### Przykład: Corrective RAG w agencie wyszukiwania

Rozważmy agenta wyszukiwania, który pobiera informacje z sieci, aby odpowiadać na zapytania użytkowników. Podejście Corrective RAG może obejmować:

1. **Technika promptowania**: Formułowanie zapytań wyszukiwania na podstawie danych wprowadzonych przez użytkownika.
2. **Narzędzie**: Wykorzystanie algorytmów przetwarzania języka naturalnego i uczenia maszynowego do porządkowania oraz filtrowania wyników wyszukiwania.
3. **Ocena**: Analizowanie opinii użytkowników w celu identyfikowania i korygowania nieścisłości w pobranych informacjach.

### Corrective RAG w Travel Agent

Corrective RAG (Generowanie wspomagane wyszukiwaniem) zwiększa zdolność AI do wyszukiwania i generowania informacji, a jednocześnie koryguje nieścisłości. Zobaczmy, jak Travel Agent może wykorzystać podejście Corrective RAG, aby dostarczać dokładniejsze i trafniejsze rekomendacje podróży.

Obejmuje to:

- **Technika promptowania:** Stosowanie określonych promptów, które pomagają agentowi wyszukiwać odpowiednie informacje.
- **Narzędzie:** Implementowanie algorytmów i mechanizmów umożliwiających agentowi ocenę trafności pobranych informacji i generowanie dokładnych odpowiedzi.
- **Ocena:** Ciągłe ocenianie działania agenta i wprowadzanie zmian, aby poprawić jego dokładność i wydajność.

#### Etapy wdrażania Corrective RAG w Travel Agent

1. **Początkowa interakcja z użytkownikiem**
   - Travel Agent zbiera początkowe preferencje użytkownika, takie jak cel podróży, daty, budżet i zainteresowania.
   - Przykład:

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. **Pobieranie informacji**
   - Travel Agent pobiera informacje o lotach, miejscach noclegowych, atrakcjach i restauracjach na podstawie preferencji użytkownika.
   - Przykład:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **Generowanie wstępnych rekomendacji**
   - Travel Agent wykorzystuje pobrane informacje, aby przygotować spersonalizowany plan podróży.
   - Przykład:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **Zbieranie opinii użytkownika**
   - Travel Agent prosi użytkownika o opinię na temat wstępnych rekomendacji.
   - Przykład:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **Proces Corrective RAG**
   - **Technika promptowania**: Travel Agent formułuje nowe zapytania wyszukiwania na podstawie opinii użytkownika.
     - Przykład:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **Narzędzie**: Travel Agent wykorzystuje algorytmy do porządkowania i filtrowania nowych wyników wyszukiwania, kładąc nacisk na ich trafność w świetle opinii użytkownika.
     - Przykład:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **Ocena**: Travel Agent nieustannie ocenia trafność i dokładność swoich rekomendacji, analizując opinie użytkowników i wprowadzając niezbędne zmiany.
     - Przykład:

       ```python
       def adjust_preferences(preferences, feedback):
           if "liked" in feedback:
               preferences["favorites"] = feedback["liked"]
           if "disliked" in feedback:
               preferences["avoid"] = feedback["disliked"]
           return preferences

       preferences = adjust_preferences(preferences, feedback)
       ```

#### Praktyczny przykład

Oto uproszczony przykład kodu Python wykorzystującego podejście Corrective RAG w Travel Agent:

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

### Wstępne ładowanie kontekstu

Wstępne ładowanie kontekstu polega na załadowaniu odpowiedniego kontekstu lub informacji ogólnych do modelu przed przetworzeniem zapytania. Dzięki temu model ma dostęp do tych informacji od samego początku, co może pomóc mu generować bardziej świadome odpowiedzi bez konieczności pobierania dodatkowych danych w trakcie przetwarzania.

Oto uproszczony przykład tego, jak może wyglądać wstępne ładowanie kontekstu w aplikacji agenta podróży w Pythonie:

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

#### Objaśnienie

1. **Inicjalizacja (`__init__` metoda)**: Klasa `TravelAgent` wstępnie ładuje słownik zawierający informacje o popularnych miejscach, takich jak Paryż, Tokio, Nowy Jork i Sydney. Słownik zawiera szczegóły, takie jak kraj, waluta, język i główne atrakcje każdego miejsca.

2. **Pobieranie informacji (`get_destination_info` metoda)**: Gdy użytkownik pyta o konkretne miejsce, `get_destination_info` metoda pobiera odpowiednie informacje ze wstępnie załadowanego słownika kontekstu.

Dzięki wstępnemu załadowaniu kontekstu aplikacja agenta podróży może szybko odpowiadać na zapytania użytkowników, bez konieczności pobierania tych informacji z zewnętrznego źródła w czasie rzeczywistym. Dzięki temu aplikacja działa wydajniej i szybciej reaguje.

### Rozpoczynanie planowania od celu przed iteracją

Rozpoczęcie planowania od celu polega na przyjęciu jasnego zadania lub oczekiwanego wyniku. Określając cel z góry, model może kierować się nim przez cały iteracyjny proces. Pomaga to upewnić się, że każda iteracja przybliża do osiągnięcia pożądanego wyniku, dzięki czemu proces jest wydajniejszy i bardziej ukierunkowany.

Oto przykład tego, jak można rozpocząć planowanie podróży od celu przed iteracją w aplikacji agenta podróży napisanej w Pythonie:

### Scenariusz

Agent podróży chce zaplanować spersonalizowane wakacje dla klienta. Celem jest stworzenie planu podróży, który maksymalizuje zadowolenie klienta, uwzględniając jego preferencje i budżet.

### Kroki

1. Określ preferencje i budżet klienta.
2. Rozpocznij tworzenie planu na podstawie tych preferencji.
3. Iteracyjnie udoskonalaj plan, optymalizując go pod kątem zadowolenia klienta.

#### Kod w Pythonie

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

#### Objaśnienie kodu

1. **Inicjalizacja (`__init__` metoda)**: Klasa `TravelAgent` jest inicjalizowana listą potencjalnych miejsc docelowych, z których każde ma atrybuty, takie jak nazwa, koszt i rodzaj aktywności.

2. **Rozpoczynanie planowania (`bootstrap_plan` metoda)**: Ta metoda tworzy wstępny plan podróży na podstawie preferencji i budżetu klienta. Iteruje po liście miejsc docelowych i dodaje je do planu, jeśli odpowiadają preferencjom klienta i mieszczą się w budżecie.

3. **Dopasowywanie preferencji (`match_preferences` metoda)**: Ta metoda sprawdza, czy miejsce docelowe odpowiada preferencjom klienta.

4. **Iteracyjne udoskonalanie planu (`iterate_plan` metoda)**: Ta metoda udoskonala wstępny plan, próbując zastąpić każde z zaplanowanych miejsc lepiej dopasowanym, z uwzględnieniem preferencji klienta i ograniczeń budżetowych.

5. **Obliczanie kosztu (`calculate_cost` metoda)**: Ta metoda oblicza całkowity koszt bieżącego planu, w tym potencjalnego nowego miejsca docelowego.

#### Przykładowe użycie

- **Wstępny plan**: Agent podróży tworzy wstępny plan na podstawie preferencji klienta dotyczących zwiedzania oraz budżetu wynoszącego $2000.
- **Udoskonalony plan**: Agent podróży iteracyjnie udoskonala plan, optymalizując go pod kątem preferencji klienta i jego budżetu.

Rozpoczynając planowanie od jasno określonego celu (np. maksymalizacji zadowolenia klienta) i iteracyjnie udoskonalając plan, agent podróży może stworzyć spersonalizowany i zoptymalizowany plan podróży dla klienta. Dzięki temu plan od samego początku odpowiada preferencjom i budżetowi klienta oraz udoskonala się z każdą iteracją.

### Wykorzystanie LLM do ponownego porządkowania i oceniania

Duże modele językowe (LLM) można wykorzystać do ponownego porządkowania i oceniania, analizując trafność i jakość pobranych dokumentów lub wygenerowanych odpowiedzi. Oto jak to działa:

**Pobieranie:** Początkowy etap pobierania pozyskuje zestaw dokumentów lub odpowiedzi-kandydatów na podstawie zapytania.

**Ponowne porządkowanie:** LLM ocenia tych kandydatów i ponownie porządkuje ich według trafności i jakości. Dzięki temu najbardziej trafne i wartościowe informacje są prezentowane w pierwszej kolejności.

**Ocenianie:** LLM przypisuje każdemu kandydatowi ocenę odzwierciedlającą jego trafność i jakość. Pomaga to wybrać najlepszą odpowiedź lub dokument dla użytkownika.

Wykorzystując LLM do ponownego porządkowania i oceniania, system może dostarczać dokładniejsze i lepiej dopasowane do kontekstu informacje, poprawiając ogólne wrażenia użytkownika.

Oto przykład tego, jak agent podróży może wykorzystać duży model językowy (LLM) do ponownego porządkowania i oceniania miejsc docelowych na podstawie preferencji użytkownika w Pythonie:

#### Scenariusz — podróż zgodna z preferencjami

Agent podróży chce polecić klientowi najlepsze miejsca docelowe na podstawie jego preferencji. LLM pomoże ponownie uporządkować i ocenić miejsca, tak aby przedstawione opcje były jak najlepiej dopasowane.

#### Kroki:

1. Zbierz preferencje użytkownika.
2. Pobierz listę potencjalnych miejsc docelowych.
3. Użyj LLM, aby ponownie uporządkować i ocenić miejsca docelowe na podstawie preferencji użytkownika.

Oto jak można zaktualizować poprzedni przykład, aby korzystał z usług Azure OpenAI:

#### Wymagania

1. Musisz mieć subskrypcję platformy Azure.
2. Utwórz zasób Azure OpenAI i uzyskaj klucz API.

#### Przykładowy kod w Pythonie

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

#### Objaśnienie kodu — Preference Booker

1. **Inicjalizacja**: Klasa `TravelAgent` jest inicjalizowana listą potencjalnych miejsc docelowych, z których każde ma atrybuty, takie jak nazwa i opis.

2. **Uzyskiwanie rekomendacji (`get_recommendations` metoda)**: Ta metoda tworzy prompt dla usługi Azure OpenAI na podstawie preferencji użytkownika i wysyła żądanie HTTP POST do interfejsu Azure OpenAI API, aby uzyskać ponownie uporządkowane i ocenione miejsca docelowe.

3. **Generowanie promptu (`generate_prompt` metoda)**: Ta metoda tworzy prompt dla usługi Azure OpenAI, uwzględniający preferencje użytkownika i listę miejsc docelowych. Prompt instruuje model, aby ponownie uporządkował i ocenił miejsca na podstawie podanych preferencji.

4. **Wywołanie API**: Biblioteka `requests` służy do wysyłania żądania HTTP POST do punktu końcowego interfejsu Azure OpenAI API. Odpowiedź zawiera ponownie uporządkowane i ocenione miejsca docelowe.

5. **Przykładowe użycie**: Agent podróży zbiera preferencje użytkownika (np. zainteresowanie zwiedzaniem i różnorodnością kulturową) i korzysta z usługi Azure OpenAI, aby uzyskać ponownie uporządkowane i ocenione rekomendacje miejsc docelowych.

Pamiętaj, aby zastąpić `your_azure_openai_api_key` rzeczywistym kluczem API Azure OpenAI, a `https://your-endpoint.com/...` rzeczywistym adresem URL punktu końcowego wdrożenia Azure OpenAI.

Wykorzystując LLM do ponownego porządkowania i oceniania, agent podróży może dostarczać klientom bardziej spersonalizowane i trafne rekomendacje podróży, poprawiając ich ogólne wrażenia.

### RAG: technika promptowania czy narzędzie

Generowanie wspomagane pobieraniem (RAG) może być zarówno techniką promptowania, jak i narzędziem wykorzystywanym podczas tworzenia agentów AI. Zrozumienie różnicy między tymi zastosowaniami może pomóc w skuteczniejszym wykorzystaniu RAG w projektach.

#### RAG jako technika promptowania

**Co to jest?**

- Jako technika promptowania RAG polega na formułowaniu konkretnych zapytań lub promptów, które kierują pobieraniem odpowiednich informacji z dużego korpusu lub bazy danych. Informacje te są następnie wykorzystywane do generowania odpowiedzi lub działań.

**Jak to działa:**

1. **Formułowanie promptów**: Twórz dobrze ustrukturyzowane prompty lub zapytania na podstawie bieżącego zadania albo danych wejściowych użytkownika.
2. **Pobieranie informacji**: Używaj promptów do wyszukiwania odpowiednich danych w istniejącej bazie wiedzy lub zbiorze danych.
3. **Generowanie odpowiedzi**: Połącz pobrane informacje z generatywnymi modelami AI, aby utworzyć wyczerpującą i spójną odpowiedź.

**Przykład w agencie podróży**:

- Dane wejściowe użytkownika: „Chcę odwiedzić muzea w Paryżu”.
- Prompt: „Znajdź najlepsze muzea w Paryżu”.
- Pobrane informacje: szczegóły dotyczące Luwru, Musée d'Orsay itp.
- Wygenerowana odpowiedź: „Oto kilka najlepszych muzeów w Paryżu: Luwr, Musée d'Orsay i Centre Pompidou”.

#### RAG jako narzędzie

**Co to jest?**

- Jako narzędzie RAG jest zintegrowanym systemem automatyzującym pobieranie i generowanie, dzięki czemu programiści mogą łatwiej wdrażać złożone funkcje AI bez ręcznego tworzenia promptów dla każdego zapytania.

**Jak to działa:**

1. **Integracja**: Osadź RAG w architekturze agenta AI, aby mógł automatycznie obsługiwać pobieranie i generowanie.
2. **Automatyzacja**: Narzędzie zarządza całym procesem — od otrzymania danych wejściowych użytkownika po wygenerowanie odpowiedzi końcowej — bez konieczności podawania osobnych promptów dla każdego etapu.
3. **Wydajność**: Zwiększa wydajność agenta, usprawniając proces pobierania i generowania, co pozwala szybciej udzielać dokładniejszych odpowiedzi.

**Przykład w agencie podróży**:

- Dane wejściowe użytkownika: „Chcę odwiedzić muzea w Paryżu”.
- Narzędzie RAG: automatycznie pobiera informacje o muzeach i generuje odpowiedź.
- Wygenerowana odpowiedź: „Oto kilka najlepszych muzeów w Paryżu: Luwr, Musée d'Orsay i Centre Pompidou”.

### Porównanie

| Aspekt                 | Technika promptowania                                        | Narzędzie                                                  |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **Ręcznie czy automatycznie**| Ręczne formułowanie promptów dla każdego zapytania.               | Zautomatyzowany proces pobierania i generowania.       |
| **Kontrola**            | Zapewnia większą kontrolę nad procesem pobierania.             | Usprawnia i automatyzuje pobieranie oraz generowanie.|
| **Elastyczność**        | Umożliwia dostosowywanie promptów do konkretnych potrzeb.      | Większa wydajność przy wdrożeniach na dużą skalę.       |
| **Złożoność**         | Wymaga tworzenia i dostrajania promptów.                  | Łatwiejsza integracja z architekturą agenta AI. |

### Przykłady praktyczne

**Przykład techniki promptowania:**

```python
def search_museums_in_paris():
    prompt = "Find top museums in Paris"
    search_results = search_web(prompt)
    return search_results

museums = search_museums_in_paris()
print("Top Museums in Paris:", museums)
```

**Przykład narzędzia:**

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

### Ocena trafności

Ocena trafności jest kluczowym aspektem wydajności agenta AI. Zapewnia, że informacje pobierane i generowane przez agenta są odpowiednie, dokładne i przydatne dla użytkownika. Przyjrzyjmy się ocenie trafności w agentach AI, w tym praktycznym przykładom i technikom.

#### Kluczowe pojęcia związane z oceną trafności

1. **Świadomość kontekstu**:
   - Agent musi rozumieć kontekst zapytania użytkownika, aby pobierać i generować trafne informacje.
   - Przykład: jeśli użytkownik pyta o „najlepsze restauracje w Paryżu”, agent powinien uwzględnić jego preferencje, takie jak rodzaj kuchni i budżet.

2. **Dokładność**:
   - Informacje udostępniane przez agenta powinny być zgodne z faktami i aktualne.
   - Przykład: polecanie restauracji, które są obecnie otwarte i mają dobre opinie, zamiast nieaktualnych lub zamkniętych lokali.

3. **Intencja użytkownika**:
   - Agent powinien wnioskować o intencji użytkownika kryjącej się za zapytaniem, aby dostarczyć jak najtrafniejsze informacje.
   - Przykład: jeśli użytkownik pyta o „niedrogie hotele”, agent powinien w pierwszej kolejności wskazać przystępne cenowo opcje.

4. **Pętla informacji zwrotnej**:
   - Ciągłe zbieranie i analizowanie opinii użytkowników pomaga agentowi udoskonalać proces oceny trafności.
   - Przykład: uwzględnianie ocen i opinii użytkowników na temat wcześniejszych rekomendacji w celu ulepszania przyszłych odpowiedzi.

#### Praktyczne techniki oceny trafności

1. **Ocena trafności**:
   - Przypisz każdemu pobranemu elementowi ocenę trafności na podstawie tego, jak dobrze odpowiada zapytaniu i preferencjom użytkownika.
   - Przykład:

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

2. **Filtrowanie i porządkowanie**:
   - Odrzuć nietrafne elementy, a pozostałe uporządkuj według ocen trafności.
   - Przykład:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **Przetwarzanie języka naturalnego (NLP)**:
   - Wykorzystaj techniki NLP, aby zrozumieć zapytanie użytkownika i pobrać trafne informacje.
   - Przykład:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **Uwzględnianie opinii użytkowników**:
   - Zbieraj opinie użytkowników na temat przedstawionych rekomendacji i wykorzystuj je do dostosowywania przyszłych ocen trafności.
   - Przykład:

     ```python
     def adjust_based_on_feedback(feedback, items):
         for item in items:
             if item['name'] in feedback['liked']:
                 item['relevance'] += 1
             if item['name'] in feedback['disliked']:
                 item['relevance'] -= 1
         return items
     ```

#### Przykład: ocena trafności w agencie podróży

Oto praktyczny przykład tego, jak Travel Agent może oceniać trafność rekomendacji podróży:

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

### Wyszukiwanie uwzględniające intencję

Wyszukiwanie uwzględniające intencję polega na zrozumieniu i interpretacji ukrytego celu lub zamierzenia użytkownika, aby pobrać i wygenerować jak najbardziej trafne i przydatne informacje. Takie podejście wykracza poza zwykłe dopasowywanie słów kluczowych i skupia się na rozpoznaniu rzeczywistych potrzeb użytkownika oraz kontekstu.

#### Kluczowe pojęcia związane z wyszukiwaniem uwzględniającym intencję

1. **Rozumienie intencji użytkownika**:
   - Intencje użytkowników można podzielić na trzy główne typy: informacyjne, nawigacyjne i transakcyjne.
     - **Intencja informacyjna**: Użytkownik szuka informacji na określony temat (np. „Jakie są najlepsze muzea w Paryżu?”).
     - **Intencja nawigacyjna**: Użytkownik chce przejść do konkretnej witryny lub strony (np. „Oficjalna strona internetowa Muzeum Luwru”).
     - **Intencja transakcyjna**: Użytkownik zamierza dokonać transakcji, na przykład zarezerwować lot lub coś kupić (np. „Zarezerwuj lot do Paryża”).

2. **Świadomość kontekstu**:
   - Analiza kontekstu zapytania użytkownika pomaga trafnie rozpoznać jego intencję. Obejmuje to uwzględnienie wcześniejszych interakcji, preferencji użytkownika i konkretnych szczegółów bieżącego zapytania.

3. **Przetwarzanie języka naturalnego (NLP)**:
   - Techniki NLP służą do rozumienia i interpretowania zapytań formułowanych przez użytkowników w języku naturalnym. Obejmują zadania takie jak rozpoznawanie encji, analiza sentymentu i parsowanie zapytań.

4. **Personalizacja**:
   - Personalizacja wyników wyszukiwania na podstawie historii, preferencji i opinii użytkownika zwiększa trafność pobieranych informacji.

#### Przykład praktyczny: wyszukiwanie uwzględniające intencję w agencie podróży

Przyjrzyjmy się Travel Agent, aby zobaczyć, jak można wdrożyć wyszukiwanie uwzględniające intencję.

1. **Zbieranie preferencji użytkownika**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Rozumienie intencji użytkownika**

   ```python
   def identify_intent(query):
       if "book" in query or "purchase" in query:
           return "transactional"
       elif "website" in query or "official" in query:
           return "navigational"
       else:
           return "informational"
   ```

3. **Świadomość kontekstu**

   ```python
   def analyze_context(query, user_history):
       # Combine current query with user history to understand context
       context = {
           "current_query": query,
           "user_history": user_history
       }
       return context
   ```

4. **Wyszukiwanie i personalizacja wyników**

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

5. **Przykładowe użycie**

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

## 4. Generowanie kodu jako narzędzie

Agenci generujący kod wykorzystują modele AI do pisania i wykonywania kodu, rozwiązywania złożonych problemów oraz automatyzacji zadań.

### Agenci generujący kod

Agenci generujący kod wykorzystują generatywne modele AI do pisania i wykonywania kodu. Mogą rozwiązywać złożone problemy, automatyzować zadania i dostarczać cennych informacji, generując oraz uruchamiając kod w różnych językach programowania.

#### Praktyczne zastosowania

1. **Automatyczne generowanie kodu**: Generowanie fragmentów kodu do konkretnych zadań, takich jak analiza danych, web scraping czy uczenie maszynowe.
2. **SQL jako RAG**: Używanie zapytań SQL do pobierania i przetwarzania danych z baz danych.
3. **Rozwiązywanie problemów**: Tworzenie i wykonywanie kodu w celu rozwiązania konkretnych problemów, takich jak optymalizacja algorytmów czy analiza danych.

#### Przykład: agent generujący kod do analizy danych

Wyobraź sobie, że projektujesz agenta generującego kod. Oto jak może działać:

1. **Zadanie**: Analiza zbioru danych w celu zidentyfikowania trendów i wzorców.
2. **Etapy**:
   - Wczytanie zbioru danych do narzędzia do analizy danych.
   - Wygenerowanie zapytań SQL do filtrowania i agregowania danych.
   - Wykonanie zapytań i pobranie wyników.
   - Wykorzystanie wyników do tworzenia wizualizacji i uzyskiwania informacji.
3. **Wymagane zasoby**: Dostęp do zbioru danych, narzędzi do analizy danych i funkcji SQL.
4. **Doświadczenie**: Wykorzystanie wyników wcześniejszych analiz do poprawy dokładności i trafności przyszłych analiz.

### Przykład: agent generujący kod dla biura podróży

W tym przykładzie zaprojektujemy agenta generującego kod — Travel Agent — który pomoże użytkownikom planować podróże, generując i wykonując kod. Agent może realizować zadania takie jak wyszukiwanie opcji podróży, filtrowanie wyników i tworzenie planu podróży przy użyciu generatywnej AI.

#### Przegląd agenta generującego kod

1. **Zbieranie preferencji użytkownika**: Zbiera dane od użytkownika, takie jak cel podróży, daty, budżet i zainteresowania.
2. **Generowanie kodu do pobierania danych**: Generuje fragmenty kodu do pobierania danych o lotach, hotelach i atrakcjach.
3. **Wykonywanie wygenerowanego kodu**: Uruchamia wygenerowany kod, aby pobrać aktualne informacje.
4. **Tworzenie planu podróży**: Łączy pobrane dane w spersonalizowany plan podróży.
5. **Dostosowywanie na podstawie opinii**: Otrzymuje opinie użytkownika i w razie potrzeby ponownie generuje kod, aby udoskonalić wyniki.

#### Implementacja krok po kroku

1. **Zbieranie preferencji użytkownika**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Generowanie kodu do pobierania danych**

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

3. **Wykonywanie wygenerowanego kodu**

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

4. **Tworzenie planu podróży**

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

5. **Dostosowywanie na podstawie opinii**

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

### Wykorzystanie świadomości środowiskowej i rozumowania

Wykorzystanie schematu tabeli może rzeczywiście usprawnić proces generowania zapytań dzięki świadomości środowiskowej i rozumowaniu.

Oto przykład, jak można to zrobić:

1. **Rozumienie schematu**: System zrozumie schemat tabeli i wykorzysta te informacje jako podstawę do generowania zapytań.
2. **Dostosowywanie na podstawie opinii**: System dostosuje preferencje użytkownika na podstawie opinii i określi, które pola w schemacie należy zaktualizować.
3. **Generowanie i wykonywanie zapytań**: System wygeneruje i wykona zapytania, aby pobrać zaktualizowane dane o lotach i hotelach na podstawie nowych preferencji.

Oto zaktualizowany przykład kodu Python uwzględniający te koncepcje:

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

#### Wyjaśnienie — rezerwacja na podstawie opinii

1. **Świadomość schematu**: Słownik `schema` określa, jak należy dostosowywać preferencje na podstawie opinii. Zawiera pola takie jak `favorites` oraz `avoid`, z odpowiadającymi im zmianami.
2. **Dostosowywanie preferencji (`adjust_based_on_feedback` metoda)**: Ta metoda dostosowuje preferencje na podstawie opinii użytkownika i schematu.
3. **Dostosowania oparte na środowisku (`adjust_based_on_environment` metoda)**: Ta metoda dostosowuje zmiany do schematu i opinii.
4. **Generowanie i wykonywanie zapytań**: System generuje kod do pobierania zaktualizowanych danych o lotach i hotelach na podstawie dostosowanych preferencji, a następnie symuluje wykonanie tych zapytań.
5. **Tworzenie planu podróży**: System tworzy zaktualizowany plan podróży na podstawie nowych danych o lotach, hotelach i atrakcjach.

Dzięki uwzględnianiu środowiska przez system i rozumowaniu opartemu na schemacie może on generować dokładniejsze i trafniejsze zapytania, co prowadzi do lepszych rekomendacji podróży i bardziej spersonalizowanych doświadczeń użytkownika.

### Wykorzystanie SQL jako techniki generowania wspomaganego wyszukiwaniem (RAG) techniki

SQL (Structured Query Language) to zaawansowane narzędzie do pracy z bazami danych. Używany jako element generowania wspomaganego wyszukiwaniem (RAG) SQL może pobierać z baz danych istotne dane, które służą do tworzenia odpowiedzi lub działań agentów AI. Przyjrzyjmy się, jak można wykorzystać SQL jako technikę RAG w kontekście Travel Agent.

#### Kluczowe pojęcia

1. **Praca z bazą danych**:
   - SQL służy do odpytywania baz danych, pobierania istotnych informacji i przetwarzania danych.
   - Przykład: pobieranie informacji o lotach, hotelach i atrakcjach z bazy danych o podróżach.

2. **Integracja z RAG**:
   - Zapytania SQL są generowane na podstawie danych wejściowych i preferencji użytkownika.
   - Pobrane dane są następnie wykorzystywane do generowania spersonalizowanych rekomendacji lub działań.

3. **Dynamiczne generowanie zapytań**:
   - Agent AI generuje dynamiczne zapytania SQL na podstawie kontekstu i potrzeb użytkownika.
   - Przykład: dostosowywanie zapytań SQL w celu filtrowania wyników według budżetu, dat i zainteresowań.

#### Zastosowania

- **Automatyczne generowanie kodu**: Generowanie fragmentów kodu do konkretnych zadań.
- **SQL jako RAG**: Używanie zapytań SQL do przetwarzania danych.
- **Rozwiązywanie problemów**: Tworzenie i wykonywanie kodu w celu rozwiązywania problemów.

**Przykład**:
Agent do analizy danych:

1. **Zadanie**: Analiza zbioru danych w celu znalezienia trendów.
2. **Etapy**:
   - Wczytanie zbioru danych.
   - Wygenerowanie zapytań SQL do filtrowania danych.
   - Wykonanie zapytań i pobranie wyników.
   - Wygenerowanie wizualizacji i uzyskanie informacji.
3. **Zasoby**: Dostęp do zbioru danych, funkcje SQL.
4. **Doświadczenie**: Wykorzystanie wcześniejszych wyników do usprawnienia przyszłych analiz.

#### Przykład praktyczny: wykorzystanie SQL w Travel Agent

1. **Zbieranie preferencji użytkownika**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Generowanie zapytań SQL**

   ```python
   def generate_sql_query(table, preferences):
       query = f"SELECT * FROM {table} WHERE "
       conditions = []
       for key, value in preferences.items():
           conditions.append(f"{key}='{value}'")
       query += " AND ".join(conditions)
       return query
   ```

3. **Wykonywanie zapytań SQL**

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

4. **Generowanie rekomendacji**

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

#### Przykładowe zapytania SQL

1. **Zapytanie o loty**

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. **Zapytanie o hotele**

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. **Zapytanie o atrakcje**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

Wykorzystując SQL jako element techniki generowania wspomaganego wyszukiwaniem (RAG) agenci AI, tacy jak Travel Agent, mogą dynamicznie pobierać i wykorzystywać istotne dane, aby dostarczać dokładne i spersonalizowane rekomendacje.

### Przykład metapoznania

Aby zademonstrować implementację metapoznania, utwórzmy prostego agenta, który *zastanawia się nad swoim procesem podejmowania decyzji* podczas rozwiązywania problemu. W tym przykładzie zbudujemy system, w którym agent próbuje wybrać optymalny hotel, a następnie ocenia własne rozumowanie i dostosowuje strategię, gdy popełnia błędy lub dokonuje nieoptymalnych wyborów.

Zasymulujemy to na prostym przykładzie, w którym agent wybiera hotele na podstawie połączenia ceny i jakości, a następnie „zastanawia się” nad swoimi decyzjami i odpowiednio je koryguje.

#### Jak to ilustruje metapoznanie:

1. **Początkowa decyzja**: Agent wybierze najtańszy hotel, nie uwzględniając wpływu jakości.
2. **Refleksja i ocena**: Po dokonaniu początkowego wyboru agent sprawdzi na podstawie opinii użytkownika, czy hotel jest „złym” wyborem. Jeśli okaże się, że jakość hotelu była zbyt niska, agent ponownie przeanalizuje swoje rozumowanie.
3. **Dostosowanie strategii**: Agent dostosowuje strategię na podstawie refleksji i przechodzi od wyboru „najtańszego” do „highest_quality”, usprawniając w ten sposób podejmowanie decyzji w kolejnych iteracjach.

Oto przykład:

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

#### Zdolności agentów do metapoznania

Kluczowe znaczenie ma zdolność agenta do:
- Oceniania wcześniejszych wyborów i procesu podejmowania decyzji.
- Dostosowywania strategii na podstawie tej refleksji, czyli stosowania metapoznania w praktyce.

Jest to prosta forma metapoznania, w której system potrafi dostosowywać proces rozumowania na podstawie wewnętrznej informacji zwrotnej.

### Podsumowanie

Metapoznanie to zaawansowane narzędzie, które może znacznie zwiększyć możliwości agentów AI. Uwzględniając procesy metapoznawcze, można projektować agentów inteligentniejszych, bardziej elastycznych i wydajniejszych. Skorzystaj z dodatkowych materiałów, aby lepiej poznać fascynujący świat metapoznania w agentach AI.

### Masz więcej pytań na temat wzorca projektowego metapoznania?

Dołącz do [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) aby poznać innych uczących się, wziąć udział w konsultacjach i uzyskać odpowiedzi na pytania dotyczące agentów AI.

## Poprzednia lekcja

[Wzorzec projektowy systemu wieloagentowego](../08-multi-agent/README.md)

## Następna lekcja

[Agenci AI w środowisku produkcyjnym](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->