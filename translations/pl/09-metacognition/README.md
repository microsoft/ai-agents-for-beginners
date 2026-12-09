[![Projektowanie wieloagentowe](../../../translated_images/pl/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(Kliknij powyższy obraz, aby obejrzeć film z tej lekcji)_
# Metapoznanie w agentach AI

## Wprowadzenie

[Notatnik Pythona](./code_samples/09-python-agent-framework.ipynb) działa w projekcie Foundry po zalogowaniu za pomocą interfejsu CLI. Postępuj zgodnie z [konfiguracją kursu](../00-course-setup/README.md#verify-your-setup); klucz API pokazany w osobnym przykładzie poniżej nie jest wymagany do korzystania z notatnika.

Witamy na lekcji o metapoznaniu w agentach AI! Ten rozdział został przygotowany dla początkujących, których ciekawi, jak agenci AI mogą analizować własne procesy myślowe. Po ukończeniu tej lekcji poznasz kluczowe pojęcia i będziesz dysponować praktycznymi przykładami zastosowania metapoznania w projektowaniu agentów AI.

## Cele nauki

Po ukończeniu tej lekcji będziesz umieć:

1. Zrozumieć konsekwencje pętli rozumowania w definicjach agentów.
2. Wykorzystywać techniki planowania i oceny, by wspierać agentów zdolnych do samokorekty.
3. Tworzyć własnych agentów, którzy potrafią modyfikować kod, aby wykonywać zadania.

## Wprowadzenie do metapoznania

Metapoznanie odnosi się do procesów poznawczych wyższego rzędu, które polegają na myśleniu o własnym myśleniu. W przypadku agentów AI oznacza to zdolność do oceny i dostosowywania działań na podstawie samoświadomości i wcześniejszych doświadczeń. Metapoznanie, czyli „myślenie o myśleniu”, jest ważnym pojęciem w rozwoju systemów sztucznej inteligencji opartej na agentach. Oznacza, że systemy AI są świadome własnych procesów wewnętrznych oraz potrafią monitorować, regulować i odpowiednio dostosowywać swoje zachowanie. Podobnie jak my, gdy odczytujemy sytuację lub przyglądamy się problemowi. Ta samoświadomość może pomóc systemom AI podejmować lepsze decyzje, wykrywać błędy i z czasem poprawiać swoje działanie — ponownie nawiązując do testu Turinga i debaty na temat tego, czy AI przejmie kontrolę.

W kontekście systemów sztucznej inteligencji opartych na agentach metapoznanie może pomóc sprostać kilku wyzwaniom, takim jak:
- Przejrzystość: Zapewnienie, że systemy AI potrafią wyjaśniać swoje rozumowanie i decyzje.
- Rozumowanie: Zwiększanie zdolności systemów AI do syntezy informacji i podejmowania trafnych decyzji.
- Adaptacja: Umożliwienie systemom AI dostosowywania się do nowych środowisk i zmieniających się warunków.
- Percepcja: Poprawa dokładności systemów AI w rozpoznawaniu i interpretowaniu danych z otoczenia.

### Czym jest metapoznanie?

Metapoznanie, czyli „myślenie o myśleniu”, to proces poznawczy wyższego rzędu, obejmujący samoświadomość i samoregulację własnych procesów poznawczych. W dziedzinie AI metapoznanie umożliwia agentom ocenę i dostosowywanie strategii oraz działań, co przekłada się na lepsze rozwiązywanie problemów i podejmowanie decyzji. Dzięki zrozumieniu metapoznania możesz projektować agentów AI, którzy są nie tylko inteligentniejsi, lecz także bardziej elastyczni i wydajni. W przypadku prawdziwego metapoznania AI jawnie rozumowałaby o własnym rozumowaniu.

Przykład: „Priorytetowo potraktowałem tańsze loty, ponieważ… Mogę przez to przegapić loty bezpośrednie, więc sprawdzę to jeszcze raz.”.
Śledzenie tego, jak i dlaczego wybrana została konkretna trasa.
- Zauważenie, że popełniono błędy przez nadmierne poleganie na preferencjach użytkownika z poprzedniego razu, i zmodyfikowanie strategii podejmowania decyzji, a nie tylko końcowej rekomendacji.
- Diagnozowanie wzorców, takich jak: „Gdy użytkownik mówi, że coś jest «zbyt zatłoczone», nie powinienem tylko usuwać niektórych atrakcji, ale też zastanowić się, czy moja metoda wyboru «najlepszych atrakcji» jest wadliwa, jeśli zawsze szereguję je według popularności”.

### Znaczenie metapoznania w agentach AI

Metapoznanie odgrywa kluczową rolę w projektowaniu agentów AI z kilku powodów:

![Znaczenie metapoznania](../../../translated_images/pl/importance-of-metacognition.b381afe9aae352f7.webp)

- Samoocena: Agenci mogą oceniać własne działanie i identyfikować obszary wymagające poprawy.
- Zdolność adaptacji: Agenci mogą modyfikować swoje strategie na podstawie wcześniejszych doświadczeń i zmieniającego się otoczenia.
- Korekta błędów: Agenci mogą samodzielnie wykrywać i korygować błędy, uzyskując dokładniejsze wyniki.
- Zarządzanie zasobami: Agenci mogą optymalizować wykorzystanie zasobów, takich jak czas i moc obliczeniowa, planując i oceniając swoje działania.

## Komponenty agenta AI

Zanim przejdziemy do procesów metapoznawczych, warto poznać podstawowe komponenty agenta AI. Agent AI zazwyczaj składa się z:

- Persony: Osobowość i cechy agenta, które określają sposób jego interakcji z użytkownikami.
- Narzędzia: Możliwości i funkcje, z których agent może korzystać.
- Umiejętności: Wiedza i doświadczenie, które posiada agent.

Te komponenty współpracują ze sobą, tworząc „jednostkę ekspercką”, która może wykonywać określone zadania.

**Przykład**:
Wyobraź sobie biuro podróży, agenta usługowego, który nie tylko planuje wakacje, ale także dostosowuje trasę na podstawie danych w czasie rzeczywistym i wcześniejszych doświadczeń klientów z podróży.

### Przykład: metapoznanie w usłudze biura podróży

Wyobraź sobie, że projektujesz usługę biura podróży opartą na AI. Ten agent, „Travel Agent”, pomaga użytkownikom planować wakacje. Aby uwzględnić metapoznanie, Travel Agent musi oceniać i dostosowywać swoje działania na podstawie samoświadomości i wcześniejszych doświadczeń. Oto, jaką rolę może odegrać metapoznanie:

#### Bieżące zadanie

Bieżące zadanie polega na pomocy użytkownikowi w zaplanowaniu podróży do Paryża.

#### Kroki potrzebne do wykonania zadania

1. **Zbieranie preferencji użytkownika**: Zapytaj użytkownika o daty podróży, budżet, zainteresowania (np. muzea, kuchnia, zakupy) i szczególne wymagania.
2. **Pozyskiwanie informacji**: Wyszukaj opcje lotów i zakwaterowania, atrakcje oraz restauracje odpowiadające preferencjom użytkownika.
3. **Przygotowanie rekomendacji**: Przedstaw spersonalizowany plan podróży zawierający szczegóły lotów, rezerwacje hotelowe i proponowane aktywności.
4. **Dostosowanie na podstawie opinii**: Poproś użytkownika o opinię na temat rekomendacji i wprowadź niezbędne zmiany.

#### Wymagane zasoby

- Dostęp do baz danych lotów i rezerwacji hoteli.
- Informacje o atrakcjach turystycznych i restauracjach w Paryżu.
- Dane dotyczące opinii użytkowników z wcześniejszych interakcji.

#### Doświadczenie i samoocena

Travel Agent wykorzystuje metapoznanie do oceny swojego działania i uczenia się na podstawie wcześniejszych doświadczeń. Na przykład:

1. **Analiza opinii użytkowników**: Travel Agent analizuje opinie użytkowników, aby ustalić, które rekomendacje zostały dobrze przyjęte, a które nie. Odpowiednio dostosowuje przyszłe sugestie.
2. **Zdolność adaptacji**: Jeśli użytkownik wspomniał wcześniej, że nie lubi zatłoczonych miejsc, Travel Agent będzie w przyszłości unikać polecania popularnych atrakcji turystycznych w godzinach szczytu.
3. **Korekta błędów**: Jeśli Travel Agent popełnił błąd przy wcześniejszej rezerwacji, na przykład polecił hotel, w którym nie było już wolnych miejsc, nauczy się dokładniej sprawdzać dostępność przed przedstawieniem rekomendacji.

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

- **Samoocena**: Agenci mogą analizować swoje działanie i identyfikować obszary wymagające poprawy.
- **Zdolność adaptacji**: Agenci mogą modyfikować strategie na podstawie opinii i zmieniających się warunków.
- **Korekta błędów**: Agenci mogą samodzielnie wykrywać i korygować pomyłki.
- **Zarządzanie zasobami**: Agenci mogą optymalizować wykorzystanie zasobów, takich jak czas i moc obliczeniowa.

Dzięki uwzględnieniu metapoznania Travel Agent może przedstawiać bardziej spersonalizowane i trafne rekomendacje podróży, poprawiając ogólne wrażenia użytkownika.

---

## 2. Planowanie przez agentów

Planowanie jest kluczowym elementem działania agentów AI. Polega na określeniu kroków potrzebnych do osiągnięcia celu z uwzględnieniem bieżącego stanu, zasobów i możliwych przeszkód.

### Elementy planowania

- **Bieżące zadanie**: Jasno określ zadanie.
- **Kroki potrzebne do wykonania zadania**: Podziel zadanie na łatwe do wykonania etapy.
- **Wymagane zasoby**: Określ niezbędne zasoby.
- **Doświadczenie**: Wykorzystaj wcześniejsze doświadczenia do planowania.

**Przykład**:
Oto kroki, które Travel Agent musi wykonać, aby skutecznie pomóc użytkownikowi zaplanować podróż:

### Kroki dla Travel Agent

1. **Zbieranie preferencji użytkownika**
   - Poproś użytkownika o szczegółowe informacje na temat dat podróży, budżetu, zainteresowań i ewentualnych szczególnych wymagań.
   - Przykłady: „Kiedy planujesz podróż?” „Jaki jest Twój przedział budżetowy?” „Jakie aktywności lubisz podczas wakacji?”

2. **Pozyskiwanie informacji**
   - Wyszukaj odpowiednie opcje podróży na podstawie preferencji użytkownika.
   - **Loty**: Znajdź dostępne loty mieszczące się w budżecie użytkownika i odpowiadające preferowanym datom podróży.
   - **Zakwaterowanie**: Znajdź hotele lub obiekty na wynajem odpowiadające preferencjom użytkownika dotyczącym lokalizacji, ceny i udogodnień.
   - **Atrakcje i restauracje**: Wskaż popularne atrakcje, aktywności i lokale gastronomiczne zgodne z zainteresowaniami użytkownika.

3. **Przygotowanie rekomendacji**
   - Zbierz pozyskane informacje i opracuj spersonalizowany plan podróży.
   - Przedstaw szczegóły, takie jak opcje lotów, rezerwacje hotelowe i proponowane aktywności, dopasowując rekomendacje do preferencji użytkownika.

4. **Przedstawienie planu podróży użytkownikowi**
   - Udostępnij użytkownikowi proponowany plan podróży do wglądu.
   - Przykład: „Oto proponowany plan Twojej podróży do Paryża. Zawiera szczegóły lotów, rezerwacje hotelowe oraz listę polecanych aktywności i restauracji. Daj mi znać, co o nim sądzisz!”

5. **Zebranie opinii**
   - Poproś użytkownika o opinię na temat proponowanego planu podróży.
   - Przykłady: „Czy odpowiadają Ci proponowane loty?” „Czy hotel spełnia Twoje potrzeby?” „Czy chcesz dodać lub usunąć jakieś aktywności?”

6. **Dostosowanie na podstawie opinii**
   - Zmodyfikuj plan podróży na podstawie opinii użytkownika.
   - Wprowadź niezbędne zmiany w rekomendacjach dotyczących lotów, zakwaterowania i aktywności, aby lepiej odpowiadały preferencjom użytkownika.

7. **Końcowe potwierdzenie**
   - Przedstaw użytkownikowi zaktualizowany plan podróży do ostatecznego potwierdzenia.
   - Przykład: „Wprowadziłem zmiany na podstawie Twojej opinii. Oto zaktualizowany plan podróży. Czy wszystko Ci odpowiada?”

8. **Rezerwacja i potwierdzenie**
   - Gdy użytkownik zaakceptuje plan podróży, zarezerwuj loty, zakwaterowanie i wszelkie zaplanowane wcześniej aktywności.
   - Wyślij użytkownikowi szczegóły potwierdzenia.

9. **Zapewnienie dalszego wsparcia**
   - Pozostań do dyspozycji użytkownika w razie zmian lub dodatkowych próśb przed podróżą i w jej trakcie.
   - Przykład: „Jeśli podczas podróży będziesz potrzebować dalszej pomocy, skontaktuj się ze mną w dowolnej chwili!”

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

## 3. System korygujący RAG

Najpierw zacznijmy od zrozumienia różnicy między narzędziem RAG a wstępnym ładowaniem kontekstu

![RAG a ładowanie kontekstu](../../../translated_images/pl/rag-vs-context.9eae588520c00921.webp)

### Generowanie wspomagane wyszukiwaniem (RAG)

RAG łączy system wyszukiwania z modelem generatywnym. Po otrzymaniu zapytania system wyszukiwania pobiera odpowiednie dokumenty lub dane ze źródła zewnętrznego, a uzyskane informacje służą do uzupełnienia danych wejściowych modelu generatywnego. Dzięki temu model może tworzyć dokładniejsze i lepiej dopasowane do kontekstu odpowiedzi.

W systemie RAG agent pobiera odpowiednie informacje z bazy wiedzy i wykorzystuje je do generowania właściwych odpowiedzi lub działań.

### Podejście korygujące RAG

Podejście korygujące RAG koncentruje się na wykorzystaniu technik RAG do korygowania błędów i poprawy dokładności agentów AI. Obejmuje ono:

1. **Technika promptowania**: Stosowanie konkretnych promptów, aby nakierować agenta na wyszukiwanie odpowiednich informacji.
2. **Narzędzie**: Wdrażanie algorytmów i mechanizmów, które umożliwiają agentowi ocenę trafności pobranych informacji i generowanie dokładnych odpowiedzi.
3. **Ocena**: Ciągłe ocenianie działania agenta i wprowadzanie zmian w celu poprawy jego dokładności i wydajności.

#### Przykład: korygujący RAG w agencie wyszukującym

Rozważmy agenta wyszukującego, który pobiera informacje z sieci, aby odpowiadać na zapytania użytkowników. Podejście korygujące RAG może obejmować:

1. **Technika promptowania**: Formułowanie zapytań wyszukiwania na podstawie danych wprowadzonych przez użytkownika.
2. **Narzędzie**: Wykorzystanie przetwarzania języka naturalnego i algorytmów uczenia maszynowego do porządkowania i filtrowania wyników wyszukiwania.
3. **Ocena**: Analizowanie opinii użytkowników w celu wykrywania i korygowania nieścisłości w pobranych informacjach.

### Korygujący RAG w Travel Agent

Korygujący RAG (generowanie wspomagane wyszukiwaniem) zwiększa zdolność AI do pobierania i generowania informacji przy jednoczesnym korygowaniu nieścisłości. Zobaczmy, jak Travel Agent może wykorzystać podejście korygujące RAG, aby przedstawiać trafniejsze rekomendacje podróży.

Obejmuje ono:

- **Technika promptowania:** Stosowanie konkretnych promptów, aby nakierować agenta na wyszukiwanie odpowiednich informacji.
- **Narzędzie:** Wdrażanie algorytmów i mechanizmów, które umożliwiają agentowi ocenę trafności pobranych informacji i generowanie dokładnych odpowiedzi.
- **Ocena:** Ciągłe ocenianie działania agenta i wprowadzanie zmian w celu poprawy jego dokładności i wydajności.

#### Kroki wdrażania korygującego RAG w Travel Agent

1. **Początkowa interakcja z użytkownikiem**
   - Travel Agent zbiera od użytkownika początkowe preferencje, takie jak cel podróży, daty podróży, budżet i zainteresowania.
   - Przykład:

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. **Pozyskiwanie informacji**
   - Travel Agent wyszukuje informacje o lotach, zakwaterowaniu, atrakcjach i restauracjach na podstawie preferencji użytkownika.
   - Przykład:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **Przygotowanie wstępnych rekomendacji**
   - Travel Agent wykorzystuje pozyskane informacje do przygotowania spersonalizowanego planu podróży.
   - Przykład:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **Zebranie opinii użytkownika**
   - Travel Agent prosi użytkownika o opinię na temat wstępnych rekomendacji.
   - Przykład:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **Proces korygujący RAG**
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

   - **Ocena**: Travel Agent stale ocenia trafność i dokładność swoich rekomendacji, analizując opinie użytkownika i wprowadzając niezbędne zmiany.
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

Oto uproszczony przykład kodu w Pythonie, który pokazuje zastosowanie podejścia korygującego RAG w Travel Agent:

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

Wstępne ładowanie kontekstu polega na załadowaniu do modelu odpowiedniego kontekstu lub informacji wprowadzających przed przetworzeniem zapytania. Oznacza to, że model ma dostęp do tych informacji od samego początku, co może pomóc mu w generowaniu lepiej poinformowanych odpowiedzi bez konieczności pobierania dodatkowych danych w trakcie procesu.

Oto uproszczony przykład tego, jak mogłoby wyglądać wstępne ładowanie kontekstu w aplikacji agenta turystycznego napisanej w Pythonie:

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

#### Wyjaśnienie

1. **Inicjalizacja (metoda `__init__`)**: Klasa `TravelAgent` wstępnie ładuje słownik zawierający informacje o popularnych destynacjach, takich jak Paryż, Tokio, Nowy Jork i Sydney. Słownik zawiera szczegóły dotyczące każdego miejsca, takie jak kraj, waluta, język i najważniejsze atrakcje.

2. **Pobieranie informacji (metoda `get_destination_info`)**: Gdy użytkownik zadaje pytanie o konkretną destynację, metoda `get_destination_info` pobiera odpowiednie informacje ze wstępnie załadowanego słownika kontekstu.

Dzięki wstępnemu załadowaniu kontekstu aplikacja agenta turystycznego może szybko odpowiadać na pytania użytkowników bez konieczności pobierania tych informacji z zewnętrznego źródła w czasie rzeczywistym. Dzięki temu aplikacja działa wydajniej i szybciej reaguje.

### Rozpoczęcie planowania od celu przed iteracją

Rozpoczęcie planowania od celu polega na wyznaczeniu jasnego zadania lub oczekiwanego rezultatu. Dzięki określeniu celu na początku model może traktować go jako zasadę przewodnią w całym iteracyjnym procesie. Pomaga to zagwarantować, że każda iteracja przybliża do osiągnięcia pożądanego rezultatu, dzięki czemu proces jest wydajniejszy i bardziej ukierunkowany.

Oto przykład tego, jak można rozpocząć planowanie podróży od wyznaczenia celu, przed rozpoczęciem iteracji, dla agenta turystycznego napisanego w Pythonie:

### Scenariusz

Agent turystyczny chce zaplanować spersonalizowane wakacje dla klienta. Celem jest stworzenie planu podróży, który maksymalizuje zadowolenie klienta, uwzględniając jego preferencje i budżet.

### Kroki

1. Określ preferencje i budżet klienta.
2. Rozpocznij tworzenie początkowego planu na podstawie tych preferencji.
3. Wprowadzaj kolejne iteracje, aby udoskonalić plan i zoptymalizować go pod kątem zadowolenia klienta.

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

#### Wyjaśnienie kodu

1. **Inicjalizacja (metoda `__init__`)**: Klasa `TravelAgent` jest inicjalizowana listą potencjalnych destynacji, z których każda ma takie atrybuty, jak nazwa, koszt i rodzaj aktywności.

2. **Rozpoczęcie planowania (metoda `bootstrap_plan`)**: Ta metoda tworzy początkowy plan podróży na podstawie preferencji i budżetu klienta. Przechodzi przez listę destynacji i dodaje je do planu, jeśli odpowiadają preferencjom klienta i mieszczą się w budżecie.

3. **Dopasowywanie preferencji (metoda `match_preferences`)**: Ta metoda sprawdza, czy destynacja odpowiada preferencjom klienta.

4. **Iteracyjne udoskonalanie planu (metoda `iterate_plan`)**: Ta metoda udoskonala początkowy plan, próbując zastąpić każdą ujętą w nim destynację lepiej dopasowaną opcją, z uwzględnieniem preferencji klienta i ograniczeń budżetowych.

5. **Obliczanie kosztu (metoda `calculate_cost`)**: Ta metoda oblicza całkowity koszt bieżącego planu, uwzględniając potencjalną nową destynację.

#### Przykład użycia

- **Plan początkowy**: Agent turystyczny tworzy początkowy plan na podstawie preferencji klienta dotyczących zwiedzania i budżetu w wysokości 2000 USD.
- **Udoskonalony plan**: Agent turystyczny iteracyjnie udoskonala plan, optymalizując go pod kątem preferencji i budżetu klienta.

Rozpoczynając planowanie od jasno określonego celu (np. maksymalizacji zadowolenia klienta) i iteracyjnie udoskonalając plan, agent turystyczny może stworzyć spersonalizowany i zoptymalizowany plan podróży dla klienta. Takie podejście od samego początku dopasowuje plan podróży do preferencji i budżetu klienta, a każda kolejna iteracja go udoskonala.

### Wykorzystanie LLM do ponownego szeregu i oceniania

Duże modele językowe (LLM) można wykorzystać do ponownego szeregu i oceniania, analizując trafność i jakość pobranych dokumentów lub wygenerowanych odpowiedzi. Oto jak to działa:

**Pobieranie:** Początkowy etap pobierania zwraca zestaw dokumentów lub odpowiedzi-kandydatów na podstawie zapytania.

**Ponowne szeregowanie:** LLM ocenia kandydatów i szereguje ich ponownie na podstawie trafności i jakości. Ten etap gwarantuje, że najtrafniejsze i najwyższej jakości informacje zostaną przedstawione jako pierwsze.

**Ocenianie:** LLM przypisuje każdemu kandydatowi ocenę odzwierciedlającą jego trafność i jakość. Pomaga to wybrać najlepszą odpowiedź lub dokument dla użytkownika.

Wykorzystując LLM do ponownego szeregu i oceniania, system może dostarczać dokładniejsze i lepiej dopasowane do kontekstu informacje, poprawiając ogólne wrażenia użytkownika.

Oto przykład tego, jak agent turystyczny może użyć dużego modelu językowego (LLM) do ponownego szeregu i oceniania destynacji turystycznych na podstawie preferencji użytkownika w Pythonie:

#### Scenariusz — podróż zgodna z preferencjami

Agent turystyczny chce polecić klientowi najlepsze destynacje na podstawie jego preferencji. LLM pomoże ponownie uszeregować i ocenić destynacje, aby przedstawić najtrafniejsze opcje.

#### Kroki:

1. Zbierz preferencje użytkownika.
2. Pobierz listę potencjalnych destynacji turystycznych.
3. Użyj LLM, aby ponownie uszeregować i ocenić destynacje na podstawie preferencji użytkownika.

Oto jak zaktualizować poprzedni przykład, aby korzystał z Azure OpenAI Services:

#### Wymagania

1. Musisz mieć subskrypcję Azure.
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

#### Wyjaśnienie kodu — Preference Booker

1. **Inicjalizacja**: Klasa `TravelAgent` jest inicjalizowana listą potencjalnych destynacji turystycznych, z których każda ma takie atrybuty, jak nazwa i opis.

2. **Uzyskiwanie rekomendacji (metoda `get_recommendations`)**: Ta metoda generuje prompt dla usługi Azure OpenAI na podstawie preferencji użytkownika i wysyła żądanie HTTP POST do interfejsu API Azure OpenAI, aby uzyskać ponownie uszeregowane i ocenione destynacje.

3. **Generowanie promptu (metoda `generate_prompt`)**: Ta metoda tworzy prompt dla usługi Azure OpenAI, uwzględniający preferencje użytkownika i listę destynacji. Prompt instruuje model, aby ponownie uszeregował i ocenił destynacje na podstawie podanych preferencji.

4. **Wywołanie API**: Biblioteka `requests` służy do wysłania żądania HTTP POST do punktu końcowego interfejsu API Azure OpenAI. Odpowiedź zawiera ponownie uszeregowane i ocenione destynacje.

5. **Przykład użycia**: Agent turystyczny zbiera preferencje użytkownika (np. zainteresowanie zwiedzaniem i różnorodnymi kulturami) i korzysta z usługi Azure OpenAI, aby uzyskać ponownie uszeregowane i ocenione rekomendacje dotyczące destynacji turystycznych.

Pamiętaj, aby zastąpić `your_azure_openai_api_key` własnym kluczem API Azure OpenAI, a `https://your-endpoint.com/...` rzeczywistym adresem URL punktu końcowego wdrożenia Azure OpenAI.

Wykorzystując LLM do ponownego szeregu i oceniania, agent turystyczny może dostarczać klientom bardziej spersonalizowane i trafne rekomendacje podróży, poprawiając ich ogólne wrażenia.

### RAG: technika promptowania a narzędzie

Generowanie wspomagane wyszukiwaniem (RAG) może być zarówno techniką promptowania, jak i narzędziem wykorzystywanym przy tworzeniu agentów AI. Zrozumienie różnicy między tymi zastosowaniami może pomóc skuteczniej korzystać z RAG w swoich projektach.

#### RAG jako technika promptowania

**Co to jest?**

- Jako technika promptowania RAG polega na formułowaniu konkretnych zapytań lub promptów, które kierują wyszukiwaniem odpowiednich informacji w dużym korpusie danych lub bazie danych. Następnie informacje te służą do generowania odpowiedzi lub działań.

**Jak to działa:**

1. **Formułowanie promptów**: Twórz dobrze ustrukturyzowane prompty lub zapytania na podstawie wykonywanego zadania lub danych wejściowych użytkownika.
2. **Pobieranie informacji**: Używaj promptów do wyszukiwania odpowiednich danych w istniejącej bazie wiedzy lub zbiorze danych.
3. **Generowanie odpowiedzi**: Połącz pobrane informacje z generatywnymi modelami AI, aby przygotować wyczerpującą i spójną odpowiedź.

**Przykład zastosowania w agencie turystycznym**:

- Dane wejściowe użytkownika: „Chcę odwiedzić muzea w Paryżu”.
- Prompt: „Znajdź najważniejsze muzea w Paryżu”.
- Pobrane informacje: Informacje o Luwrze, Musée d'Orsay itp.
- Wygenerowana odpowiedź: „Oto kilka najważniejszych muzeów w Paryżu: Luwr, Musée d'Orsay i Centre Pompidou”.

#### RAG jako narzędzie

**Co to jest?**

- Jako narzędzie RAG to zintegrowany system automatyzujący proces pobierania informacji i generowania odpowiedzi. Ułatwia to programistom wdrażanie złożonych funkcji AI bez ręcznego tworzenia promptów dla każdego zapytania.

**Jak to działa:**

1. **Integracja**: Osadź RAG w architekturze agenta AI, aby mógł automatycznie obsługiwać zadania związane z pobieraniem informacji i generowaniem odpowiedzi.
2. **Automatyzacja**: Narzędzie zarządza całym procesem — od otrzymania danych wejściowych użytkownika po wygenerowanie końcowej odpowiedzi — bez potrzeby tworzenia osobnych promptów dla każdego etapu.
3. **Wydajność**: Usprawnia działanie agenta, optymalizując proces pobierania informacji i generowania odpowiedzi, co pozwala szybciej i dokładniej odpowiadać.

**Przykład zastosowania w agencie turystycznym**:

- Dane wejściowe użytkownika: „Chcę odwiedzić muzea w Paryżu”.
- Narzędzie RAG: Automatycznie pobiera informacje o muzeach i generuje odpowiedź.
- Wygenerowana odpowiedź: „Oto kilka najważniejszych muzeów w Paryżu: Luwr, Musée d'Orsay i Centre Pompidou”.

### Porównanie

| Aspekt                 | Technika promptowania                                      | Narzędzie                                              |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **Ręcznie a automatycznie**| Ręczne formułowanie promptów dla każdego zapytania.               | Zautomatyzowany proces pobierania informacji i generowania odpowiedzi.       |
| **Kontrola**            | Zapewnia większą kontrolę nad procesem pobierania informacji.             | Usprawnia i automatyzuje pobieranie informacji i generowanie odpowiedzi.|
| **Elastyczność**        | Umożliwia tworzenie promptów dostosowanych do konkretnych potrzeb.      | Większa wydajność w implementacjach na dużą skalę.       |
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

Ocena trafności jest kluczowym aspektem działania agenta AI. Gwarantuje, że informacje pobrane i wygenerowane przez agenta są odpowiednie, dokładne i użyteczne dla użytkownika. Przyjrzyjmy się sposobom oceny trafności w agentach AI, w tym praktycznym przykładom i technikom.

#### Kluczowe pojęcia związane z oceną trafności

1. **Świadomość kontekstu**:
   - Agent musi rozumieć kontekst zapytania użytkownika, aby pobierać i generować trafne informacje.
   - Przykład: Jeśli użytkownik pyta o „najlepsze restauracje w Paryżu”, agent powinien uwzględnić preferencje użytkownika, takie jak rodzaj kuchni i budżet.

2. **Dokładność**:
   - Informacje podawane przez agenta powinny być zgodne z faktami i aktualne.
   - Przykład: Polecanie restauracji, które są obecnie otwarte i mają dobre recenzje, zamiast nieaktualnych lub zamkniętych lokali.

3. **Intencje użytkownika**:
   - Agent powinien wnioskować o intencjach użytkownika kryjących się za zapytaniem, aby dostarczyć najtrafniejsze informacje.
   - Przykład: Jeśli użytkownik pyta o „tanie hotele”, agent powinien priorytetowo traktować przystępne cenowo opcje.

4. **Pętla informacji zwrotnej**:
   - Ciągłe gromadzenie i analizowanie opinii użytkowników pomaga agentowi udoskonalać proces oceny trafności.
   - Przykład: Uwzględnianie ocen i opinii użytkowników na temat wcześniejszych rekomendacji, aby ulepszać przyszłe odpowiedzi.

#### Praktyczne techniki oceny trafności

1. **Punktacja trafności**:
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

2. **Filtrowanie i szeregowanie**:
   - Odfiltruj nietrafne elementy i uszereguj pozostałe na podstawie ich ocen trafności.
   - Przykład:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **Przetwarzanie języka naturalnego (NLP)**:
   - Stosuj techniki NLP, aby zrozumieć zapytanie użytkownika i pobrać odpowiednie informacje.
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

#### Przykład: ocena trafności w agencie turystycznym

Oto praktyczny przykład tego, jak agent turystyczny może oceniać trafność rekomendacji dotyczących podróży:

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

### Wyszukiwanie uwzględniające intencje

Wyszukiwanie uwzględniające intencje polega na zrozumieniu i interpretacji ukrytego celu lub zamiaru użytkownika, aby pobierać i generować najbardziej trafne i użyteczne informacje. Takie podejście wykracza poza proste dopasowywanie słów kluczowych i skupia się na zrozumieniu rzeczywistych potrzeb użytkownika oraz kontekstu.

#### Kluczowe pojęcia związane z wyszukiwaniem uwzględniającym intencje

1. **Rozpoznawanie intencji użytkownika**:
   - Intencje użytkowników można podzielić na trzy główne typy: informacyjne, nawigacyjne i transakcyjne.
     - **Intencja informacyjna**: Użytkownik szuka informacji na dany temat (np. „Jakie są najlepsze muzea w Paryżu?”).
     - **Intencja nawigacyjna**: Użytkownik chce przejść do konkretnej witryny lub strony (np. „Oficjalna strona internetowa muzeum Luwr”).
     - **Intencja transakcyjna**: Użytkownik chce dokonać transakcji, takiej jak rezerwacja lotu lub zakup (np. „Zarezerwuj lot do Paryża”).

2. **Świadomość kontekstu**:
   - Analiza kontekstu zapytania użytkownika pomaga dokładnie rozpoznać jego intencje. Obejmuje to uwzględnianie wcześniejszych interakcji, preferencji użytkownika oraz konkretnych szczegółów bieżącego zapytania.

3. **Przetwarzanie języka naturalnego (NLP)**:
   - Do rozumienia i interpretowania zapytań użytkowników wyrażonych w języku naturalnym stosuje się techniki NLP. Obejmują one takie zadania, jak rozpoznawanie encji, analiza sentymentu i parsowanie zapytań.

4. **Personalizacja**:
   - Personalizowanie wyników wyszukiwania na podstawie historii, preferencji i opinii użytkownika zwiększa trafność pobieranych informacji.

#### Praktyczny przykład: wyszukiwanie uwzględniające intencje w agencie turystycznym

Przyjrzyjmy się przykładowi agenta turystycznego, aby zobaczyć, jak można wdrożyć wyszukiwanie uwzględniające intencje.

1. **Gromadzenie preferencji użytkownika**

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

5. **Przykład użycia**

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

Agenci generujący kod korzystają z modeli AI do pisania i wykonywania kodu, rozwiązywania złożonych problemów i automatyzowania zadań.

### Agenci generujący kod

Agenci generujący kod korzystają z generatywnych modeli AI do pisania i wykonywania kodu. Agenci ci mogą rozwiązywać złożone problemy, automatyzować zadania i dostarczać wartościowych spostrzeżeń, generując i uruchamiając kod w różnych językach programowania.

#### Zastosowania praktyczne

1. **Automatyczne generowanie kodu**: Generowanie fragmentów kodu do konkretnych zadań, takich jak analiza danych, web scraping czy uczenie maszynowe.
2. **SQL jako RAG**: Używanie zapytań SQL do pobierania i przetwarzania danych z baz danych.
3. **Rozwiązywanie problemów**: Tworzenie i wykonywanie kodu w celu rozwiązywania konkretnych problemów, takich jak optymalizacja algorytmów lub analiza danych.

#### Przykład: Agent generujący kod do analizy danych

Wyobraź sobie, że projektujesz agenta generującego kod. Oto jak mógłby działać:

1. **Zadanie**: Przeanalizuj zbiór danych, aby zidentyfikować trendy i wzorce.
2. **Kroki**:
   - Załaduj zbiór danych do narzędzia do analizy danych.
   - Wygeneruj zapytania SQL, aby filtrować i agregować dane.
   - Wykonaj zapytania i pobierz wyniki.
   - Wykorzystaj wyniki do wygenerowania wizualizacji i spostrzeżeń.
3. **Wymagane zasoby**: Dostęp do zbioru danych, narzędzia do analizy danych i możliwości korzystania z SQL.
4. **Doświadczenie**: Wykorzystuj wyniki wcześniejszych analiz, aby poprawić dokładność i trafność przyszłych analiz.

### Przykład: Agent generujący kod dla agenta podróży

W tym przykładzie zaprojektujemy agenta generującego kod Travel Agent, który będzie pomagać użytkownikom w planowaniu podróży przez generowanie i wykonywanie kodu. Agent ten może wykonywać zadania takie jak pobieranie opcji podróży, filtrowanie wyników i tworzenie planu podróży przy użyciu generatywnej AI.

#### Omówienie agenta generującego kod

1. **Gromadzenie preferencji użytkownika**: Zbiera dane wejściowe użytkownika, takie jak miejsce docelowe, daty podróży, budżet i zainteresowania.
2. **Generowanie kodu do pobierania danych**: Generuje fragmenty kodu do pobierania danych o lotach, hotelach i atrakcjach.
3. **Wykonywanie wygenerowanego kodu**: Uruchamia wygenerowany kod, aby pobierać informacje w czasie rzeczywistym.
4. **Generowanie planu podróży**: Tworzy spersonalizowany plan podróży na podstawie pobranych danych.
5. **Dostosowywanie na podstawie opinii**: Otrzymuje opinie użytkownika i w razie potrzeby ponownie generuje kod, aby udoskonalić wyniki.

#### Implementacja krok po kroku

1. **Gromadzenie preferencji użytkownika**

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

4. **Generowanie planu podróży**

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

### Wykorzystanie świadomości środowiska i rozumowania

Bazowanie na schemacie tabeli może rzeczywiście usprawnić proces generowania zapytań dzięki wykorzystaniu świadomości środowiska i rozumowania.

Oto przykład, jak można to zrobić:

1. **Rozumienie schematu**: System zrozumie schemat tabeli i wykorzysta te informacje do osadzenia generowanych zapytań w odpowiednim kontekście.
2. **Dostosowywanie na podstawie opinii**: System dostosuje preferencje użytkownika na podstawie opinii i określi, które pola schematu należy zaktualizować.
3. **Generowanie i wykonywanie zapytań**: System wygeneruje i wykona zapytania, aby pobrać zaktualizowane dane o lotach i hotelach na podstawie nowych preferencji.

Oto zaktualizowany przykład kodu w Pythonie, który uwzględnia te koncepcje:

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

#### Wyjaśnienie — rezerwowanie na podstawie opinii

1. **Świadomość schematu**: Słownik `schema` definiuje sposób dostosowywania preferencji na podstawie opinii. Zawiera pola takie jak `favorites` i `avoid` wraz z odpowiadającymi im dostosowaniami.
2. **Dostosowywanie preferencji (metoda `adjust_based_on_feedback`)**: Ta metoda dostosowuje preferencje na podstawie opinii użytkownika i schematu.
3. **Dostosowania na podstawie środowiska (metoda `adjust_based_on_environment`)**: Ta metoda dostosowuje zmiany na podstawie schematu i opinii.
4. **Generowanie i wykonywanie zapytań**: System generuje kod do pobrania zaktualizowanych danych o lotach i hotelach na podstawie dostosowanych preferencji oraz symuluje wykonanie tych zapytań.
5. **Generowanie planu podróży**: System tworzy zaktualizowany plan podróży na podstawie nowych danych o lotach, hotelach i atrakcjach.

Dzięki zapewnieniu systemowi świadomości środowiska i umożliwieniu wnioskowania na podstawie schematu może on generować dokładniejsze i trafniejsze zapytania, co prowadzi do lepszych rekomendacji podróży i bardziej spersonalizowanego doświadczenia użytkownika.

### Używanie SQL jako techniki generowania wspomaganego wyszukiwaniem (RAG)

SQL (Structured Query Language) to zaawansowane narzędzie do interakcji z bazami danych. Używany jako część podejścia Retrieval-Augmented Generation (RAG), SQL może pobierać z baz danych istotne dane, które posłużą do tworzenia odpowiedzi lub działań agentów AI. Przyjrzyjmy się, jak można wykorzystać SQL jako technikę RAG w kontekście Travel Agent.

#### Kluczowe pojęcia

1. **Interakcja z bazą danych**:
   - SQL służy do odpytywania baz danych, pobierania istotnych informacji i przetwarzania danych.
   - Przykład: Pobieranie szczegółów lotów, informacji o hotelach i atrakcji z podróżniczej bazy danych.

2. **Integracja z RAG**:
   - Zapytania SQL są generowane na podstawie danych wejściowych i preferencji użytkownika.
   - Pobrane dane są następnie wykorzystywane do tworzenia spersonalizowanych rekomendacji lub działań.

3. **Dynamiczne generowanie zapytań**:
   - Agent AI generuje dynamiczne zapytania SQL na podstawie kontekstu i potrzeb użytkownika.
   - Przykład: Dostosowywanie zapytań SQL w celu filtrowania wyników według budżetu, dat i zainteresowań.

#### Zastosowania

- **Automatyczne generowanie kodu**: Generowanie fragmentów kodu do konkretnych zadań.
- **SQL jako RAG**: Używanie zapytań SQL do przetwarzania danych.
- **Rozwiązywanie problemów**: Tworzenie i wykonywanie kodu w celu rozwiązywania problemów.

**Przykład**:
Agent do analizy danych:

1. **Zadanie**: Przeanalizuj zbiór danych, aby znaleźć trendy.
2. **Kroki**:
   - Załaduj zbiór danych.
   - Wygeneruj zapytania SQL, aby filtrować dane.
   - Wykonaj zapytania i pobierz wyniki.
   - Wygeneruj wizualizacje i spostrzeżenia.
3. **Zasoby**: Dostęp do zbioru danych, możliwości korzystania z SQL.
4. **Doświadczenie**: Wykorzystuj wcześniejsze wyniki, aby udoskonalać przyszłe analizy.

#### Przykład praktyczny: Używanie SQL w Travel Agent

1. **Gromadzenie preferencji użytkownika**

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

1. **Zapytanie dotyczące lotu**

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. **Zapytanie dotyczące hotelu**

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. **Zapytanie dotyczące atrakcji**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

Wykorzystując SQL jako część techniki Retrieval-Augmented Generation (RAG), agenci AI, tacy jak Travel Agent, mogą dynamicznie pobierać i wykorzystywać istotne dane, aby dostarczać dokładne i spersonalizowane rekomendacje.

### Przykład metapoznania

Aby zademonstrować implementację metapoznania, utwórzmy prostego agenta, który *analizuje własny proces podejmowania decyzji* podczas rozwiązywania problemu. W tym przykładzie zbudujemy system, w którym agent próbuje zoptymalizować wybór hotelu, a następnie ocenia własne rozumowanie i dostosowuje strategię, gdy popełnia błędy lub dokonuje nieoptymalnych wyborów.

Zasymulujemy to za pomocą prostego przykładu, w którym agent wybiera hotele na podstawie połączenia ceny i jakości, ale „zastanawia się” nad swoimi decyzjami i odpowiednio je koryguje.

#### Jak ilustruje to metapoznanie:

1. **Początkowa decyzja**: Agent wybierze najtańszy hotel, nie uwzględniając wpływu jakości.
2. **Refleksja i ocena**: Po dokonaniu początkowego wyboru agent sprawdzi na podstawie opinii użytkownika, czy hotel był „złym” wyborem. Jeśli okaże się, że jakość hotelu była zbyt niska, przeanalizuje swoje rozumowanie.
3. **Dostosowanie strategii**: Na podstawie refleksji agent zmieni strategię z „najtańszy” na „najwyższa jakość”, usprawniając tym samym proces podejmowania decyzji w kolejnych iteracjach.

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

#### Zdolności metapoznawcze agentów

Kluczowa jest tu zdolność agenta do:
- Oceny wcześniejszych wyborów i procesu podejmowania decyzji.
- Dostosowywania strategii na podstawie tej refleksji, czyli praktycznego wykorzystania metapoznania.

Jest to prosta forma metapoznania, w której system potrafi dostosowywać proces rozumowania na podstawie wewnętrznej informacji zwrotnej.

### Podsumowanie

Metapoznanie to zaawansowane narzędzie, które może znacząco zwiększyć możliwości agentów AI. Włączając procesy metapoznawcze, możesz projektować agentów, którzy są inteligentniejsi, bardziej elastyczni i wydajniejsi. Skorzystaj z dodatkowych materiałów, aby bliżej poznać fascynujący świat metapoznania w agentach AI.

### Masz więcej pytań na temat wzorca projektowego metapoznania?

Dołącz do [serwera Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D), aby spotkać innych uczestników, wziąć udział w konsultacjach i uzyskać odpowiedzi na pytania dotyczące agentów AI.

## Poprzednia lekcja

[Wzorzec projektowy wieloagentowy](../08-multi-agent/README.md)

## Następna lekcja

[Agenci AI w środowisku produkcyjnym](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->