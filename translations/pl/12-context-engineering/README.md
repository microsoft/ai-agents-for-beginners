# Inżynieria kontekstu dla agentów AI

[![Inżynieria kontekstu](../../../translated_images/pl/lesson-12-thumbnail.ed19c94463e774d4.webp)](https://youtu.be/F5zqRV7gEag)

> _(Kliknij powyższy obraz, aby obejrzeć film z tej lekcji)_

Zrozumienie złożoności aplikacji, dla której tworzysz agenta AI, jest ważne, aby zbudować niezawodnego agenta. Musimy tworzyć agentów AI, którzy skutecznie zarządzają informacjami, by sprostać złożonym potrzebom wykraczającym poza inżynierię promptów.

W tej lekcji przyjrzymy się temu, czym jest inżynieria kontekstu i jaką rolę odgrywa w tworzeniu agentów AI.

## Wprowadzenie

W tej lekcji omówimy:

• **Czym jest inżynieria kontekstu** i czym różni się od inżynierii promptów.

• **Strategie skutecznej inżynierii kontekstu**, w tym sposoby zapisywania, wybierania, kompresowania i izolowania informacji.

• **Typowe błędy związane z kontekstem** które mogą sprowadzić agenta AI na manowce, oraz sposoby ich naprawiania.

## Cele nauki

Po ukończeniu tej lekcji będziesz wiedzieć i rozumieć, jak:

• **Zdefiniować inżynierię kontekstu** i odróżnić ją od inżynierii promptów.

• **Wskazać kluczowe składniki kontekstu** w aplikacjach dużych modeli językowych (LLM) .

• **Stosować strategie zapisywania, wybierania, kompresowania i izolowania kontekstu** w celu poprawy działania agenta.

• **Rozpoznawać typowe błędy związane z kontekstem** takie jak zatrucie, rozproszenie uwagi, dezorientacja i konflikt, oraz stosować techniki ograniczające ich skutki.

## Czym jest inżynieria kontekstu?

W przypadku agentów AI kontekst wpływa na to, jakie działania agent planuje podjąć. Inżynieria kontekstu to praktyka dbania o to, by agent AI miał właściwe informacje potrzebne do wykonania kolejnego kroku zadania. Okno kontekstu ma ograniczony rozmiar, dlatego jako twórcy agentów musimy budować systemy i procesy umożliwiające zarządzanie dodawaniem, usuwaniem i skracaniem informacji w oknie kontekstu.

### Inżynieria promptów a inżynieria kontekstu

Inżynieria promptów koncentruje się na jednym zestawie statycznych instrukcji, które skutecznie kierują agentami AI za pomocą zbioru reguł. Inżynieria kontekstu polega na zarządzaniu dynamicznym zbiorem informacji, w tym promptem początkowym, aby zapewnić agentowi AI to, czego potrzebuje w miarę upływu czasu. Głównym założeniem inżynierii kontekstu jest uczynienie tego procesu powtarzalnym i niezawodnym.

### Rodzaje kontekstu

[![Rodzaje kontekstu](../../../translated_images/pl/context-types.fc10b8927ee43f06.webp)](https://youtu.be/F5zqRV7gEag)

Warto pamiętać, że kontekst to nie tylko jedna rzecz. Informacje, których potrzebuje agent AI, mogą pochodzić z wielu różnych źródeł, a naszym zadaniem jest zapewnić agentowi dostęp do tych źródeł:

Rodzaje kontekstu, którymi agent AI może potrzebować zarządzać, obejmują:

• **Instrukcje:** Są to swego rodzaju „reguły” agenta — prompty, komunikaty systemowe, przykłady few-shot (pokazujące AI, jak coś zrobić), a także opisy narzędzi, z których może korzystać. W tym obszarze inżynieria promptów łączy się z inżynierią kontekstu.

• **Wiedza:** Obejmuje fakty, informacje pobrane z baz danych oraz długoterminowe wspomnienia zgromadzone przez agenta. Obejmuje to integrację systemu generowania wspomaganego wyszukiwaniem (RAG) , jeśli agent potrzebuje dostępu do różnych repozytoriów wiedzy i baz danych.

• **Narzędzia:** Są to definicje funkcji zewnętrznych, interfejsów API i serwerów MCP, które agent może wywoływać, a także informacje zwrotne (o wynikach) ich użycia.

• **Historia rozmowy:** Trwający dialog z użytkownikiem. Z czasem rozmowy stają się dłuższe i bardziej złożone, przez co zajmują miejsce w oknie kontekstu.

• **Preferencje użytkownika:** Informacje o upodobaniach i niechęciach użytkownika poznawane z biegiem czasu. Można je przechowywać i wykorzystywać przy podejmowaniu ważnych decyzji, aby lepiej pomagać użytkownikowi.

## Strategie skutecznej inżynierii kontekstu

### Strategie planowania

[![Najlepsze praktyki inżynierii kontekstu](../../../translated_images/pl/best-practices.f4170873dc554f58.webp)](https://youtu.be/F5zqRV7gEag)

Dobra inżynieria kontekstu zaczyna się od dobrego planowania. Oto podejście, które pomoże Ci zacząć zastanawiać się, jak zastosować koncepcję inżynierii kontekstu:

1. **Jasno określ rezultaty** - Rezultaty zadań powierzanych agentom AI powinny być jasno określone. Odpowiedz na pytanie: „Jak będzie wyglądał świat, gdy agent AI zakończy zadanie?”. Innymi słowy, jaką zmianę, informację lub odpowiedź użytkownik powinien otrzymać po interakcji z agentem AI?
2. **Określ kontekst** - Po określeniu rezultatów działania agenta AI odpowiedz na pytanie: „Jakich informacji potrzebuje agent AI, aby wykonać to zadanie?”. W ten sposób możesz zacząć ustalać, gdzie znajdują się te informacje.
3. **Utwórz potoki kontekstu** - Skoro wiesz już, gdzie znajdują się informacje, odpowiedz na pytanie: „Jak agent uzyska te informacje?”. Można to zrobić na różne sposoby, w tym za pomocą RAG, serwerów MCP i innych narzędzi.

### Strategie praktyczne

Planowanie jest ważne, ale gdy informacje zaczynają napływać do okna kontekstu agenta, potrzebujemy praktycznych strategii zarządzania nimi:

#### Zarządzanie kontekstem

Niektóre informacje są automatycznie dodawane do okna kontekstu, ale inżynieria kontekstu polega na aktywniejszym zarządzaniu nimi. Można to robić za pomocą kilku strategii:

 1. **Notatnik roboczy agenta**
 Pozwala agentowi AI zapisywać notatki dotyczące istotnych informacji o bieżących zadaniach i interakcjach z użytkownikiem w trakcie jednej sesji. Notatki te powinny być przechowywane poza oknem kontekstu — w pliku lub obiekcie środowiska uruchomieniowego — skąd agent może je później pobrać w razie potrzeby.

 2. **Pamięć**
 Notatniki robocze dobrze sprawdzają się przy zarządzaniu informacjami poza oknem kontekstu pojedynczej sesji. Pamięć pozwala agentom przechowywać i pobierać istotne informacje z wielu sesji. Mogą to być podsumowania, preferencje użytkownika i informacje zwrotne pomocne w przyszłych ulepszeniach.

 3. **Kompresowanie kontekstu**
  Gdy okno kontekstu się zapełnia i zbliża do limitu, można zastosować techniki takie jak podsumowywanie i przycinanie. Polegają one na pozostawieniu tylko najistotniejszych informacji lub usunięciu starszych wiadomości.
  
 4. **Systemy wieloagentowe**
  Tworzenie systemu wieloagentowego jest formą inżynierii kontekstu, ponieważ każdy agent ma własne okno kontekstu. Sposób udostępniania tego kontekstu i przekazywania go między agentami to kolejna kwestia, którą należy zaplanować podczas budowania takich systemów.
  
 5. **Środowiska izolowane**
  Jeśli agent musi uruchomić kod lub przetworzyć dużą ilość informacji z dokumentu, przetworzenie wyników może wymagać wielu tokenów. Zamiast przechowywać to wszystko w oknie kontekstu, agent może użyć środowiska izolowanego, które uruchomi kod, a agent odczyta jedynie wyniki i inne istotne informacje.
  
 6. **Obiekty stanu środowiska uruchomieniowego**
   Polega to na tworzeniu kontenerów informacji do obsługi sytuacji, w których agent potrzebuje dostępu do określonych danych. W przypadku złożonego zadania agent może w nich przechowywać wyniki kolejnych podzadań, dzięki czemu kontekst pozostaje powiązany tylko z danym podzadaniem.

#### Inspekcja kontekstu

Po zastosowaniu jednej z tych strategii warto sprawdzić, jakie informacje faktycznie otrzymało kolejne wywołanie modelu. Przydatne pytanie diagnostyczne brzmi:

> Czy agent załadował zbyt dużo kontekstu, niewłaściwy kontekst, czy też pominął potrzebny kontekst?

Nie musisz rejestrować surowych promptów, wyników narzędzi ani zawartości pamięci, aby odpowiedzieć na to pytanie. W środowisku produkcyjnym lepiej korzystać z niewielkich zapisów inspekcji kontekstu, obejmujących liczniki, identyfikatory, skróty i etykiety zasad:

- **Wybór:** Śledź, ile kandydatów na fragmenty, narzędzia lub wspomnienia wzięto pod uwagę, ile wybrano oraz jaka reguła lub ocena spowodowała odrzucenie pozostałych.
- **Kompresja:** Zapisuj zakres źródła lub identyfikator śladu, identyfikator podsumowania, szacowaną liczbę tokenów przed kompresją i po niej oraz informację, czy surowa treść została wykluczona z kolejnego wywołania.
- **Izolacja:** Zanotuj, które podzadanie uruchomiono w osobnym agencie, sesji lub środowisku izolowanym, jakie ograniczone podsumowanie zwrócono oraz czy duże wyniki narzędzi pozostały poza kontekstem agenta nadrzędnego.
- **Pamięć i RAG:** Zapisuj identyfikatory pobranych dokumentów, identyfikatory wspomnień, oceny, wybrane identyfikatory i status redakcji zamiast pełnego pobranego tekstu.
- **Bezpieczeństwo i prywatność:** Zamiast poufnego tekstu promptów, argumentów narzędzi, ich wyników lub treści wspomnień użytkownika, preferuj skróty, identyfikatory, przedziały liczby tokenów i etykiety zasad.

Celem nie jest zachowanie większej ilości kontekstu. Chodzi o pozostawienie wystarczających dowodów, by programista mógł ustalić, która strategia kontekstu została zastosowana i czy w zamierzony sposób wpłynęła na kolejne wywołanie modelu.

### Przykład inżynierii kontekstu

Załóżmy, że chcemy, aby agent AI **"Zarezerwuj mi podróż do Paryża."**

• Prosty agent korzystający wyłącznie z inżynierii promptów mógłby po prostu odpowiedzieć: **"Dobrze, kiedy chcesz pojechać do Paryża?**". Przetworzył tylko Twoje bezpośrednie pytanie w chwili, gdy je zadałeś.

• Agent stosujący omówione strategie inżynierii kontekstu zrobiłby znacznie więcej. Zanim odpowie, jego system mógłby:

  ◦ **Sprawdzić Twój kalendarz** pod kątem wolnych terminów (pobierając aktualne dane).

 ◦ **Przypomnieć sobie wcześniejsze preferencje dotyczące podróży** (z pamięci długoterminowej) takie jak preferowana linia lotnicza, budżet lub to, czy wolisz loty bezpośrednie.

 ◦ **Wskazać dostępne narzędzia** do rezerwacji lotów i hoteli.

- Przykładowa odpowiedź mogłaby brzmieć: „Cześć [Your Name]! Widzę, że masz wolny pierwszy tydzień października. Mam poszukać bezpośrednich lotów do Paryża [Preferred Airline] w ramach Twojego zwyczajowego budżetu wynoszącego [Budget]?». Ta bogatsza odpowiedź, uwzględniająca kontekst, pokazuje potęgę inżynierii kontekstu.

## Typowe błędy związane z kontekstem

### Zatrucie kontekstu

**Na czym polega:** Gdy halucynacja (nieprawdziwa informacja wygenerowana przez LLM) lub błąd trafia do kontekstu i jest wielokrotnie przywoływany, przez co agent dąży do niemożliwych celów lub opracowuje bezsensowne strategie.

**Jak postępować:** Wprowadź **weryfikację kontekstu** oraz **kwarantannę**. Weryfikuj informacje przed dodaniem ich do pamięci długoterminowej. W przypadku wykrycia potencjalnego zatrucia rozpocznij nowe wątki kontekstu, aby zapobiec rozprzestrzenianiu się błędnych informacji.

**Przykład rezerwacji podróży:** Agent halucynuje **bezpośredni lot z małego lokalnego lotniska do odległego miasta międzynarodowego** które w rzeczywistości nie obsługuje lotów międzynarodowych. Ta nieistniejąca informacja o locie zostaje zapisana w kontekście. Później, gdy prosisz agenta o rezerwację, wciąż próbuje on znaleźć bilety na tej niemożliwej trasie, co prowadzi do powtarzających się błędów.

**Rozwiązanie:** Wprowadź krok, który **weryfikuje istnienie lotu i trasę za pomocą interfejsu API dostarczającego aktualne dane** _przed_ dodaniem informacji o locie do kontekstu roboczego agenta. Jeśli weryfikacja się nie powiedzie, błędna informacja zostaje „objęta kwarantanną” i nie jest dalej wykorzystywana.

### Rozproszenie uwagi przez kontekst

**Na czym polega:** Gdy kontekst staje się tak obszerny, że model skupia się nadmiernie na zgromadzonej historii, zamiast korzystać z wiedzy zdobytej podczas treningu, co prowadzi do powtarzalnych lub nieprzydatnych działań. Modele mogą zacząć popełniać błędy, zanim okno kontekstu się zapełni.

**Jak postępować:** Stosuj **podsumowywanie kontekstu**. Okresowo kompresuj zgromadzone informacje do krótszych podsumowań, zachowując ważne szczegóły i usuwając zbędną historię. Pomaga to „przywrócić” właściwy punkt skupienia.

**Przykład rezerwacji podróży:** Od dawna rozmawiacie o różnych wymarzonych kierunkach podróży, w tym o szczegółowej relacji z wyprawy z plecakiem sprzed dwóch lat. Gdy w końcu prosisz o to, by **"znaleźć mi tani lot na** **przyszły miesiąc****,"** agent grzęźnie w starych, nieistotnych szczegółach i wciąż pyta o sprzęt na wyprawę z plecakiem lub wcześniejsze plany podróży, zaniedbując bieżącą prośbę.

**Rozwiązanie:** Po określonej liczbie tur lub gdy kontekst stanie się zbyt obszerny agent powinien **podsumować najnowsze i najistotniejsze części rozmowy** — skupiając się na aktualnych terminach i miejscu podróży — a następnie wykorzystać to zwięzłe podsumowanie w kolejnym wywołaniu LLM, pomijając mniej istotną historię rozmowy.

### Dezorientacja spowodowana kontekstem

**Na czym polega:** Gdy niepotrzebny kontekst, często w postaci zbyt wielu dostępnych narzędzi, powoduje, że model generuje złe odpowiedzi lub wywołuje nieistotne narzędzia. Mniejsze modele są na to szczególnie podatne.

**Jak postępować:** Wprowadź **zarządzanie zestawem narzędzi** z użyciem technik RAG. Przechowuj opisy narzędzi w wektorowej bazie danych i wybieraj _wyłącznie_ narzędzia najbardziej istotne dla danego zadania. Badania pokazują, że warto ograniczać liczbę wybranych narzędzi do mniej niż 30.

**Przykład rezerwacji podróży:** Agent ma dostęp do dziesiątek narzędzi: `book_flight`, `book_hotel`, `rent_car`, `find_tours`, `currency_converter`, `weather_forecast`, `restaurant_reservations`, itp. Pytasz: **"Jaki jest najlepszy sposób poruszania się po Paryżu?"** Ze względu na ogromną liczbę narzędzi agent się dezorientuje i próbuje wywołać `book_flight` _w obrębie_ Paryża lub `rent_car` mimo że wolisz transport publiczny, ponieważ opisy narzędzi mogą się pokrywać albo agent po prostu nie potrafi wybrać najlepszego.

**Rozwiązanie:** Użyj **RAG do wyszukiwania opisów narzędzi**. Gdy pytasz o poruszanie się po Paryżu, system dynamicznie pobiera _wyłącznie_ najistotniejsze narzędzia, takie jak `rent_car` lub `public_transport_info` na podstawie Twojego zapytania, udostępniając LLM skoncentrowany zestaw narzędzi.

### Konflikt w kontekście

**Na czym polega:** Gdy w kontekście znajdują się sprzeczne informacje, co prowadzi do niespójnego rozumowania lub błędnych odpowiedzi końcowych. Często dzieje się tak, gdy informacje napływają etapami, a wcześniejsze, błędne założenia pozostają w kontekście.

**Jak postępować:** Stosuj **przycinanie kontekstu** oraz **przenoszenie danych poza kontekst**. Przycinanie polega na usuwaniu nieaktualnych lub sprzecznych informacji w miarę napływania nowych szczegółów. Przenoszenie danych poza kontekst zapewnia modelowi osobne miejsce robocze — „notatnik” — do przetwarzania informacji bez zaśmiecania głównego kontekstu.

**Przykład rezerwacji podróży:** Początkowo mówisz swojemu agentowi, **"Chcę lecieć klasą ekonomiczną."** Później w trakcie rozmowy zmieniasz zdanie i mówisz, **"Właściwie, w tej podróży polećmy klasą biznesową."** Jeśli obie instrukcje pozostaną w kontekście, agent może otrzymać sprzeczne wyniki wyszukiwania lub nie wiedzieć, którą preferencję uznać za ważniejszą.

**Rozwiązanie:** Zaimplementuj **przycinanie kontekstu**. Gdy nowa instrukcja jest sprzeczna ze starą, starsza instrukcja jest usuwana lub jawnie zastępowana w kontekście. Alternatywnie agent może użyć **notatnika roboczego** do uzgodnienia sprzecznych preferencji przed podjęciem decyzji, dzięki czemu jego działaniami kieruje wyłącznie ostateczna, spójna instrukcja.

## Masz więcej pytań na temat inżynierii kontekstu?

Dołącz do [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) aby poznać innych uczących się, wziąć udział w dyżurach konsultacyjnych i uzyskać odpowiedzi na pytania dotyczące agentów AI.
## Poprzednia lekcja

[Protokoły agentów](../11-agentic-protocols/README.md)

## Następna lekcja

[Pamięć agentów AI](../13-agent-memory/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->