# Agenci AI dla początkujących - przewodnik do nauki

Korzystaj z tego przewodnika jako praktycznego uzupełnienia podczas realizacji kursu. Nie
zastępuje on lekcji. Pomoże Ci zdecydować, od czego zacząć, na co
zwracać uwagę w każdej lekcji i jak połączyć te pomysły w małą, działającą demonstrację
agenta.

Jeśli jesteś tu po raz pierwszy, zacznij od prostych kroków:

1. Przeczytaj [Konfigurację kursu](./00-course-setup/README.md).
2. Zrealizuj po kolei lekcje 01–06.
3. Podczas nauki miej na uwadze jeden niewielki pomysł na demonstrację.
4. Po każdej lekcji zadaj sobie pytanie: „Co potrafi teraz mój agent, czego wcześniej
   nie potrafił?”

## Prosta demonstracja, o której warto pamiętać

Dobrym sposobem na naukę o agentach jest śledzenie jednego pomysłu na demonstrację w trakcie kursu.

Przykładowa demonstracja: **agent pomagający w nauce**.

Użytkownik pyta:

> „Chcę się dowiedzieć, jak agenci korzystają z narzędzi. Znajdź odpowiednie lekcje, podsumuj, co
> powinienem przeczytać najpierw, i zaproponuj krótkie zadanie praktyczne”.

Zwykły chatbot może odpowiedzieć na podstawie tego, co już wie. Agent potrafi więcej:

1. **Czytać lub przeszukiwać pliki kursu**, aby znaleźć odpowiednie lekcje.
2. **Korzystać z narzędzi**, aby pobierać linki do lekcji, przykłady lub materiały uzupełniające.
3. **Planować** krótką ścieżkę nauki zamiast podawać jedną długą odpowiedź.
4. **Korzystać z kontekstu** bieżącej rozmowy, aby skupić się na
   celu osoby uczącej się.
5. **Zapamiętywać przydatne preferencje**, jeśli aplikacja obsługuje pamięć.
6. **Pokazywać ślady działania, cytowania lub dzienniki**, aby użytkownik mógł zrozumieć, co się wydarzyło.
7. **Stosować zabezpieczenia**, zanim podejmie ryzykowne działania lub użyje poufnych danych.

Podczas nauki każdej lekcji wróć do tej demonstracji i zadaj sobie pytanie: jaką nową funkcję
dodałaby ta lekcja?

## Do czego dążysz

Po ukończeniu kursu powinieneś umieć objaśniać i tworzyć systemy agentowe
łączące następujące elementy:

| Element | Znaczenie prostymi słowami | W demonstracji |
|------|------------------------|-------------|
| Model | Silnik wnioskowania, który interpretuje prośbę użytkownika | Rozumie, że osoba ucząca się chce poznać lekcje dotyczące korzystania z narzędzi |
| Narzędzia | Funkcje, interfejsy API, pliki, przeglądarki lub usługi, z których agent może korzystać | Przeszukuje repozytorium lub pobiera treść lekcji |
| Wiedza | Dokumenty lub dane wykorzystywane do ugruntowania odpowiedzi | Pliki README kursu i materiały lekcyjne |
| Kontekst | Informacje przekazywane w następnym wywołaniu modelu | Cel użytkownika i wyniki działania narzędzi |
| Pamięć | Informacje zapisane do późniejszego wykorzystania | Osoba ucząca się preferuje praktyczne przykłady w Pythonie |
| Planowanie | Podział większego celu na mniejsze kroki | Znajdź lekcje, podsumuj je i zaproponuj ćwiczenie |
| Orkiestracja | Kierowanie pracą między narzędziami, krokami lub agentami | Planista wywołuje narzędzie wyszukiwania, a następnie podsumowujące |
| Zaufanie | Bezpieczeństwo, ochrona, ocena i obserwowalność | Rejestruje wywołania narzędzi i pyta przed podjęciem działań o dużym wpływie |

## Modele, dostawcy i logowanie

W większości przykładów w Pythonie korzystających z chmury używany jest **Microsoft Agent Framework (MAF)** wraz z
`FoundryChatClient` i wdrożeniem modelu w projekcie **Microsoft Foundry**.
Kod agenta i narzędzia działają w aplikacji lub jądrze notesu; wywołanie
`as_agent()` nie tworzy zapisanego agenta Foundry. W kilku lekcjach bezpośrednio wywoływane jest Azure
OpenAI za pośrednictwem interfejsu Responses API, natomiast lekcja 17 działa lokalnie z
Foundry Local. Postępuj zgodnie z wymaganiami wstępnymi każdej lekcji i [Konfiguracją kursu](./00-course-setup/README.md).

Aby zalogować się do Foundry, użyj `az login` w tym samym środowisku, w którym działa jądro
Jupyter. Obsługiwane jest osobiste konto Microsoft z subskrypcją Azure;
nie potrzebujesz konta służbowego ani szkolnego ani nowego dzierżawcy. Projekt Foundry
musi znajdować się w wybranym dzierżawcy i subskrypcji, a zalogowany użytkownik musi mieć
rolę **Foundry User** (wcześniej **Azure AI User**) lub równoważne uprawnienia płaszczyzny danych
w projekcie. Konfiguracja kursu opisuje wybór dzierżawcy, opcjonalne
`AZURE_TENANT_ID`, przypisywanie ról i weryfikację konfiguracji.

Kurs przypina podstawowe zależności zestawu SDK w pliku [`requirements.txt`](../../requirements.txt).
Niektóre lekcje mają osobne wymagania wstępne. Na przykład przepływ pracy z lekcji 11
demonstruje współpracę w ramach jednego procesu i nie wymaga zestawu SDK A2A; zainstaluj
osobno przypięte [opcjonalne wymagania A2A](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
tylko wtedy, gdy łączysz się ze zdalnym agentem A2A.

Wybierz dostawcę w zależności od lekcji i swojego środowiska:

- **Microsoft Foundry** — podstawowa ścieżka chmurowa dla notesów korzystających z platformy agentowej.
- **Azure OpenAI** — używane bezpośrednio w wybranych przykładach; ustawienia punktu końcowego i wdrożenia
  są odrębne od ustawień projektu Foundry.
- **Foundry Local** — uruchamia modele na urządzeniu za pośrednictwem interfejsu API zgodnego z OpenAI,
  bez projektu w chmurze. Zobacz [Konfigurację kursu](./00-course-setup/README.md).
- **MiniMax** — opcjonalny dostawca zgodny z OpenAI, wykorzystywany w wybranych przykładach.

Przykłady w kursie nie korzystają już z GitHub Models, którego działanie zakończono w lipcu 2026 r. i który
nie obsługuje Responses API. W historycznych informacjach o wydaniach nadal mogą pojawiać się wzmianki
o migracji.

Aby porównać **agentów promptów Foundry**, **agentów hostowanych** i opcjonalne
środowisko uruchomieniowe **Microsoft Copilot harness**, zacznij od [omówienia typów agentów
z lekcji 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
Harness to wybór środowiska uruchomieniowego dla agenta promptów, a nie osobny typ agenta;
nadal jest w wersji zapoznawczej i nie jest zalecany do obciążeń produkcyjnych.

## Wybierz ścieżkę nauki

Możesz zrealizować cały kurs po kolei albo przejść do ścieżki odpowiadającej temu, co chcesz
zbudować.

| Jeśli chcesz... | Zacznij od | Następnie poznaj |
|-----------------------|------------|------------|
| Zrozumieć, czym są agenci | 01, 02, 03 | 04, 05, 06 |
| Zbudować agenta korzystającego z narzędzi | 04 | 05, 07, 14 |
| Zbudować agenta opartego na RAG | 05 | 04, 06, 12 |
| Projektować przepływy pracy z wieloma krokami | 07 | 08, 09, 14 |
| Zrozumieć systemy wieloagentowe | 08 | 07, 09, 11 |
| Przygotować agentów do środowiska produkcyjnego | 06, 10 | 12, 13, 16, 18 |
| Wdrażać agentów w Foundry i skalować ich działanie | 10, 16 | 06, 13, 18 |
| Tworzyć agentów lokalnych / działających w pierwszej kolejności offline | 17 | 04, 05, 11 |
| Poznać protokoły i automatyzację przeglądarki | 11, 15 | 10, 18 |

Wskazówka: jeśli dopiero zaczynasz przygodę z agentami, nie pomijaj lekcji 01–06. Poznasz w nich
terminologię potrzebną w dalszej części kursu.

## Przewodnik po lekcjach

| Lekcja | Czego się nauczysz | Wypróbuj po lekcji |
|--------|----------------|---------------------------|
| [01 - Wprowadzenie do agentów AI](./01-intro-to-ai-agents/README.md) | Czym agent różni się od podstawowego chatbota. | Wyjaśnij, dlaczego Twój pomysł na demonstrację jest agentem, a nie tylko aplikacją czatu. |
| [02 - Platformy agentowe](./02-explore-agentic-frameworks/README.md) | Jak platformy pomagają w pracy z modelami, narzędziami, stanem i przepływami pracy oraz czym różnią się typy agentów Microsoft. | Wybierz, czy Twoja demonstracja wymaga agenta działającego w jednym procesie, zapisanego agenta promptów, środowiska uruchomieniowego harness w wersji zapoznawczej czy hostowanego agenta. |
| [03 - Wzorce projektowe agentów](./03-agentic-design-patterns/README.md) | Typowe wzorce projektowania zachowania agentów. | Rozrysuj ścieżkę użytkownika, zanim napiszesz kod. |
| [04 - Korzystanie z narzędzi](./04-tool-use/README.md) | Jak agenci wywołują narzędzia, aby pobierać dane lub wykonywać działania. | Określ jedno narzędzie potrzebne Twojemu agentowi demonstracyjnemu. |
| [05 - RAG w systemach agentowych](./05-agentic-rag/README.md) | Jak wyszukiwanie ugruntowuje odpowiedzi agentów w dokumentach lub danych. | Zdecyduj, jakiego źródła wiedzy powinna szukać Twoja demonstracja. |
| [06 - Wiarygodni agenci](./06-building-trustworthy-agents/README.md) | Jak dodawać zabezpieczenia, nadzór i bezpieczniejsze zachowanie. | Dodaj jedną regułę określającą, kiedy agent powinien najpierw zapytać użytkownika. |
| [07 - Projektowanie planowania](./07-planning-design/README.md) | Jak agenci dzielą większe cele na mniejsze kroki. | Zapisz trzyetapowy plan realizacji prośby obsługiwanej przez Twoją demonstrację. |
| [08 - Projektowanie systemów wieloagentowych](./08-multi-agent/README.md) | Jak zależności sekwencyjne oraz równoległe przepływy pracy typu rozgałęzienie/scalenie koordynują wyspecjalizowanych agentów. | Zdecyduj, czy agenci mogą pracować niezależnie, czy jeden musi otrzymać wynik pracy drugiego. |
| [09 - Metapoznanie](./09-metacognition/README.md) | Jak agenci mogą sprawdzać i ulepszać własne wyniki. | Dodaj końcową samokontrolę przed udzieleniem odpowiedzi przez agenta. |
| [10 - Agenci AI w środowisku produkcyjnym](./10-ai-agents-production/README.md) | Co się zmienia, gdy agent przechodzi z wersji demonstracyjnej do produkcyjnej. | Wypisz, co będziesz monitorować: jakość, koszt, opóźnienia i błędy. |
| [11 - Protokoły agentowe](./11-agentic-protocols/README.md) | Jak MCP, A2A i NLWeb łączą agentów z narzędziami, danymi i innymi agentami. Przykłady MCP korzystają z aktualnego zestawu SDK Python w wersji 2.x; przepływ pracy w notesie działa w jednym procesie, a zdalne zależności A2A są opcjonalne. | Wskaż, gdzie standardowy protokół mógłby uprościć integrację, i rozróżnij lokalną współpracę od zdalnej komunikacji A2A. |
| [12 - Inżynieria kontekstu](./12-context-engineering/README.md) | Jak wybierać, skracać, izolować i zarządzać kontekstem. | Zdecyduj, co powinno znaleźć się w promptcie, a co należy z niego wykluczyć. |
| [13 - Pamięć agentów](./13-agent-memory/README.md) | Jak agenci mogą zapisywać przydatne informacje między interakcjami. | Wybierz jedną bezpieczną preferencję, którą Twoja demonstracja mogłaby zapamiętać. |
| [14 - Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Elementy platformy służące do tworzenia agentów i przepływów pracy oraz hostowanie agentów LangChain/LangGraph w Microsoft Foundry. | Przyporządkuj kroki swojej demonstracji do pojęć związanych z platformą. |
| [15 - Agenci obsługujący komputer](./15-browser-use/README.md) | Jak agenci mogą wchodzić w interakcje z przeglądarką lub interfejsem użytkownika, w tym z rzeczywistymi przykładami, takimi jak Microsoft Project Opal. | Wybierz jedno zadanie w przeglądarce, które nadal powinno wymagać potwierdzenia użytkownika. |
| [16 - Wdrażanie skalowalnych agentów](./16-deploying-scalable-agents/README.md) | Jak przejść od prototypu agenta do skalowalnego, obserwowalnego wdrożenia produkcyjnego w Microsoft Foundry (agenci hostowani, kierowanie do modeli, buforowanie, bramki ewaluacyjne, testy dymne). | Wypisz kwestie produkcyjne, którymi należy się jeszcze zająć w przypadku Twojej demonstracji: hosting, kierowanie, koszt, ewaluacja. |
| [17 - Tworzenie lokalnych agentów AI](./17-creating-local-ai-agents/README.md) | Jak tworzyć agentów działających przede wszystkim lokalnie, w całości na Twoim komputerze, z użyciem Foundry Local i Qwen (lokalne narzędzia, lokalny RAG, lokalny MCP). | Zdecyduj, które części Twojej demonstracji powinny pozostać prywatne i działać lokalnie. |
| [18 - Zabezpieczanie agentów AI](./18-securing-ai-agents/README.md) | Jak sprawić, by działania agentów można było łatwiej audytować i wykrywać ich modyfikacje. | Zdecyduj, które działania w Twojej demonstracji należy rejestrować lub potwierdzać pokwitowaniem. |

## Weryfikowanie wdrożonych agentów za pomocą testów dymnych

Po wdrożeniu agenta (lekcja 16) **test dymny** jest najtańszym pierwszym
sprawdzeniem, czy wdrożenie faktycznie odpowiada. To repozytorium zawiera gotowe do uruchomienia
katalogi w [tests/](./tests/README.md) dla agentów możliwych do wdrożenia z lekcji
01, 04, 05 i 16, połączone z
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) w GitHub
Actions. Uruchom je na karcie **Actions** po wdrożeniu agenta z danej lekcji.
Testy dymne to pierwsza bramka — ewaluacja offline i online (lekcje 10 i 16)
pokaże Ci, *jak dobry* jest agent.

## Kluczowe pojęcia objaśnione prostym językiem

### Narzędzia

Narzędzie to coś, co agent może wywołać, aby wykonać pracę poza modelem. Dobre narzędzie
ma jasną nazwę, wąsko określone zadanie, typowane dane wejściowe, przewidywalne wyniki i bezpieczny sposób
obsługi błędów.

W demonstracji agenta pomagającego w nauce narzędziem mogłoby być:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG i wiedza

RAG pomaga agentowi odpowiadać na podstawie materiałów źródłowych, zamiast zgadywać. W tym
kursie materiałami źródłowymi mogą być pliki README lekcji, przykłady kodu lub zewnętrzne
zasoby, do których odsyłają lekcje.

Korzystaj z RAG, gdy odpowiedź powinna być ugruntowana w dokumentach, danych lub aktualnych
plikach projektu.

### Planowanie

Planowanie jest przydatne, gdy prośba obejmuje więcej niż jeden krok. Plany powinny być krótkie i
wystarczająco przejrzyste, aby programista lub użytkownik mógł je sprawdzić.

Plan demonstracji mógłby wyglądać tak:

1. Znajdź lekcje dotyczące korzystania z narzędzi.
2. Podsumuj najistotniejsze lekcje.
3. Zaproponuj jedno zadanie praktyczne.

### Kontekst

Kontekst to informacje, które model widzi w danej chwili. Zbyt mały kontekst może sprawić, że agent
pominie istotne szczegóły. Nadmiar kontekstu może spowolnić agenta, zwiększyć jego koszt
lub utrudnić mu skupienie się na zadaniu.

Dobra inżynieria kontekstu polega na dobraniu właściwych informacji do następnego
wywołania modelu.

### Pamięć

Pamięć to informacje zapisane do późniejszego wykorzystania. Nie zapisuj wszystkiego. Zapisuj informacje
tylko wtedy, gdy są przydatne, bezpieczne i łatwe do zaktualizowania lub usunięcia.

Na przykład zapamiętanie, że „osoba ucząca się preferuje przykłady w Pythonie”, może być przydatne.
Zapamiętywanie wrażliwych danych osobowych zazwyczaj nie jest.

### Ewaluacja i obserwowalność

Ewaluacja odpowiada na pytanie: czy agent zrobił to, co należało?

Obserwowalność odpowiada na pytanie: czy możemy zobaczyć, jak do tego doszło?

W przypadku agentów produkcyjnych śledź wywołania modeli, wywołania narzędzi, pobrany kontekst,
opóźnienia, koszty, błędy i opinie użytkowników.

### Zaufanie i bezpieczeństwo

Godne zaufania agenty potrzebują czegoś więcej niż pomocnego promptu. Korzystaj z narzędzi z minimalnymi uprawnieniami,
wymagaj zatwierdzenia przez człowieka w przypadku działań o dużym wpływie, w razie potrzeby usuwaj dane
i zapisuj działania w dziennikach lub potwierdzeniach, aby można je było poddać audytowi.

## 15-minutowa rutyna powtórkowa

Stosuj tę rutynę po każdej lekcji:

1. **Podsumuj lekcję jednym zdaniem.**
2. **Nazwij nową funkcję agenta.** Na przykład: korzystanie z narzędzi, wyszukiwanie,
   planowanie, pamięć, obserwowalność lub bezpieczeństwo.
3. **Dodaj ją do demonstracyjnego pomocnika kursowego.** Co zmienia się teraz w demonstracji?
4. **Znajdź ryzyko.** Co może pójść nie tak, jeśli ta funkcja zostanie niewłaściwie użyta?
5. **Ułóż jedno pytanie testowe.** Jak sprawdzisz, czy agent zachowuje się prawidłowo?

## Szybki autotest

Zanim przejdziesz dalej, spróbuj odpowiedzieć na te pytania:

1. Co agent potrafi zrobić samodzielnie, czego zwykły chatbot nie potrafi?
2. Jakiego narzędzia agent potrzebuje jako pierwszego i dlaczego?
3. Jakie źródło wiedzy powinno stanowić podstawę odpowiedzi agenta?
4. Jaki kontekst należy uwzględnić w kolejnym wywołaniu modelu?
5. Co agent powinien zapamiętywać, a czego nie powinien przechowywać?
6. Kiedy agent powinien poprosić człowieka o zatwierdzenie?
7. Jakie dzienniki, ślady lub potwierdzenia pomogłyby później debugować agenta lub przeprowadzić jego audyt?

## Proponowane ćwiczenie końcowe

Na koniec kursu zbuduj małego agenta, który pomaga osobie uczącej się poruszać po tym
repozytorium.

Wersja minimalna:

- Przyjmuje temat od użytkownika.
- Znajduje najbardziej istotne lekcje.
- Podsumowuje, co przeczytać najpierw.
- Proponuje jedno praktyczne ćwiczenie.
- Pokazuje, które pliki lekcji lub linki zostały wykorzystane.

Wersja rozszerzona:

- Zapamiętuje preferowany przez osobę uczącą się język programowania.
- Korzysta z prostego planu przed udzieleniem odpowiedzi.
- Dodaje etap autotestu przed odpowiedzią końcową.
- Zapisuje wywołania narzędzi i pobrane źródła.
- Prosi o potwierdzenie przed rozpoczęciem zadań z użyciem przeglądarki lub automatyzacji interfejsu użytkownika.

Dzięki temu możesz w ramach jednego projektu w niewielkim, ale realistycznym zakresie ćwiczyć korzystanie z narzędzi, RAG, planowanie,
kontekst, pamięć, obserwowalność i zaufanie.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->