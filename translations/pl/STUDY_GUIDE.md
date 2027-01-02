# AI Agents for Beginners — przewodnik do nauki

Korzystaj z tego przewodnika jako praktycznego uzupełnienia podczas realizacji kursu. Nie
ma on zastępować lekcji. Pomoże Ci zdecydować, od czego zacząć, na co zwracać
uwagę w każdej lekcji i jak połączyć poznane idee w niewielkie działające demo
agenta.

Jeśli jesteś tu po raz pierwszy, zacznij od podstaw:

1. Przeczytaj [Konfigurację kursu](./00-course-setup/README.md).
2. Przerób kolejno lekcje 01–06.
3. Podczas nauki miej na uwadze jeden niewielki pomysł na demo.
4. Po każdej lekcji zadaj sobie pytanie: „Co mój agent potrafi teraz zrobić, czego wcześniej nie potrafił
   ?”

## Proste demo, o którym warto pamiętać

Dobrym sposobem na naukę o agentach jest śledzenie jednego pomysłu na demo przez cały kurs.

Przykładowe demo: **agent pomocniczy do kursu**.

Użytkownik pyta:

> „Chcę dowiedzieć się, jak agenci korzystają z narzędzi. Znajdź odpowiednie lekcje, streść, co
> warto przeczytać najpierw, i zaproponuj mi krótkie ćwiczenie praktyczne”

Zwykły chatbot może odpowiedzieć na podstawie tego, co już wie. Agent potrafi więcej:

1. **Czyta pliki kursu lub przeszukuje je** w poszukiwaniu odpowiednich lekcji.
2. **Korzysta z narzędzi** do pobierania linków do lekcji, przykładów lub materiałów pomocniczych.
3. **Planuje** krótką ścieżkę nauki zamiast udzielać jednej długiej odpowiedzi.
4. **Korzysta z kontekstu** bieżącej rozmowy, aby skupić się na
   celu osoby uczącej się.
5. **Zapamiętuje przydatne preferencje** jeśli aplikacja obsługuje pamięć.
6. **Pokazuje ślady działania, cytaty lub dzienniki** aby użytkownik mógł zrozumieć, co się wydarzyło.
7. **Stosuje zabezpieczenia** przed podjęciem ryzykownych działań lub użyciem poufnych danych.

Podczas nauki kolejnych lekcji wracaj do tego demo i zastanawiaj się: jaką nową możliwość
dodałaby ta lekcja?

## Do czego zmierzasz

Po ukończeniu kursu powinieneś umieć objaśniać i tworzyć systemy agentowe
łączące następujące elementy:

| Element | Znaczenie prostymi słowami | W demo |
|------|------------------------|-------------|
| Model | Silnik rozumowania, który interpretuje prośbę użytkownika | Rozumie, że osoba ucząca się chce poznać lekcje dotyczące korzystania z narzędzi |
| Narzędzia | Funkcje, interfejsy API, pliki, przeglądarki lub usługi, z których agent może korzystać | Przeszukuje repozytorium lub pobiera treść lekcji |
| Wiedza | Dokumenty lub dane stanowiące podstawę odpowiedzi | Pliki README kursu i materiały z lekcji |
| Kontekst | Informacje przekazywane w kolejnym wywołaniu modelu | Cel użytkownika i wyniki działania narzędzi |
| Pamięć | Informacje zapisane do późniejszego wykorzystania | Osoba ucząca się preferuje praktyczne przykłady w Pythonie |
| Planowanie | Podział większego celu na mniejsze kroki | Znajdź lekcje, streść je i zaproponuj ćwiczenie |
| Orkiestracja | Kierowanie pracą między narzędziami, krokami lub agentami | Planista wywołuje narzędzie wyszukiwania, a następnie moduł podsumowujący |
| Zaufanie | Bezpieczeństwo, ochrona, ewaluacja i obserwowalność | Zapisuje wywołania narzędzi i pyta przed podjęciem działań o dużym wpływie |

## Modele, dostawcy i logowanie

W większości przykładów w Pythonie korzystających z chmury używa się **Microsoft Agent Framework (MAF)** oraz
`FoundryChatClient` i wdrożenia modelu w projekcie **Microsoft Foundry** .
Kod agenta i narzędzia działają w aplikacji lub jądrze notebooka; wywołanie
`as_agent()` nie tworzy zapisanego agenta Foundry. Kilka lekcji korzysta bezpośrednio z Azure
OpenAI przez Responses API, natomiast lekcja 17 działa lokalnie z
Foundry Local. Postępuj zgodnie z wymaganiami wstępnymi każdej lekcji i instrukcjami [Konfiguracji kursu](./00-course-setup/README.md).

W przypadku Foundry zaloguj się za pomocą `az login` w tym samym środowisku co Twoje jądro
Jupyter. Obsługiwane jest osobiste konto Microsoft z subskrypcją Azure;
nie potrzebujesz konta służbowego ani szkolnego ani nowego tenanta. Projekt Foundry
musi znajdować się w wybranym tenancie i subskrypcji, a zalogowany użytkownik musi mieć
rolę **Foundry User** — (wcześniej **Azure AI User**) — lub równoważne uprawnienia na płaszczyźnie danych
w projekcie. Konfiguracja kursu objaśnia wybór tenanta, opcjonalne
`AZURE_TENANT_ID`, przypisywanie ról i weryfikację konfiguracji.

Podstawowe zależności SDK w kursie mają przypięte wersje w pliku [`requirements.txt`](../../requirements.txt).
Niektóre lekcje mają osobne wymagania wstępne. Na przykład przepływ pracy z lekcji 11
pokazuje współpracę w jednym procesie i nie wymaga SDK A2A; zainstaluj
osobno przypięte [opcjonalne wymagania A2A](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
tylko wtedy, gdy łączysz się ze zdalnym agentem A2A.

Wybierz dostawcę odpowiednio do lekcji i swojego środowiska:

- **Microsoft Foundry** — podstawowa ścieżka chmurowa dla notebooków agent-framework.
- **Azure OpenAI** — używany bezpośrednio w wybranych przykładach; jego ustawienia punktu końcowego
  i wdrożenia są niezależne od ustawień projektu Foundry.
- **Foundry Local** — uruchamia modele na urządzeniu za pośrednictwem interfejsu API zgodnego z OpenAI,
  bez projektu chmurowego. Zobacz [Konfigurację kursu](./00-course-setup/README.md).
- **MiniMax** — opcjonalny dostawca zgodny z OpenAI, używany w wybranych przykładach.

Przykłady w kursie nie korzystają już z GitHub Models, którego usługa została wycofana w lipcu 2026 r. i
który nie obsługuje Responses API. Historyczne informacje o wydaniach mogą nadal wspominać
o migracji.

Aby porównać **agentów promptowych Foundry**, **agentów hostowanych**, oraz opcjonalne środowisko uruchomieniowe
**Microsoft Copilot harness** , zacznij od [omówienia typów agentów z lekcji 02
—](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
Harness to wybór środowiska uruchomieniowego dla agenta promptowego, a nie osobny typ agenta;
nadal jest w wersji zapoznawczej i nie jest zalecany do zastosowań produkcyjnych.

## Wybierz swoją ścieżkę nauki

Możesz przerobić cały kurs po kolei lub przejść do ścieżki odpowiadającej temu, co chcesz
zbudować.

| Jeśli chcesz... | Zacznij od | Następnie przerób |
|-----------------------|------------|------------|
| Zrozumieć, czym są agenci | 01, 02, 03 | 04, 05, 06 |
| Zbudować agenta korzystającego z narzędzi | 04 | 05, 07, 14 |
| Zbudować agenta opartego na RAG | 05 | 04, 06, 12 |
| Projektować przepływy pracy obejmujące wiele kroków | 07 | 08, 09, 14 |
| Zrozumieć systemy wieloagentowe | 08 | 07, 09, 11 |
| Przygotować agentów do środowiska produkcyjnego | 06, 10 | 12, 13, 16, 18 |
| Wdrożyć agentów w Foundry i skalować ich działanie | 10, 16 | 06, 13, 18 |
| Zbudować lokalnych / agentów działających przede wszystkim offline | 17 | 04, 05, 11 |
| Poznać protokoły i automatyzację przeglądarki | 11, 15 | 10, 18 |

Wskazówka: jeśli dopiero zaczynasz przygodę z agentami, nie pomijaj lekcji 01–06. Pozwolą Ci poznać
terminologię potrzebną w dalszej części kursu.

## Przewodnik po kolejnych lekcjach

| Lekcja | Czego się nauczysz | Wypróbuj po lekcji |
|--------|----------------|---------------------------|
| [01 — Wprowadzenie do agentów AI](./01-intro-to-ai-agents/README.md) | Czym agent różni się od podstawowego chatbota. | Opisz swój pomysł na demo jako agenta, a nie tylko aplikację czatu. |
| [02 — Frameworki agentowe](./02-explore-agentic-frameworks/README.md) | Jak frameworki wspierają modele, narzędzia, stan i przepływy pracy oraz czym różnią się typy agentów Microsoft. | Zdecyduj, czy Twoje demo wymaga agenta działającego w jednym procesie, zapisanego agenta promptowego, zapoznawczego środowiska uruchomieniowego harness czy agenta hostowanego. |
| [03 — Wzorce projektowe dla agentów](./03-agentic-design-patterns/README.md) | Typowe wzorce projektowania zachowania agentów. | Naszkicuj ścieżkę użytkownika przed napisaniem kodu. |
| [04 — Korzystanie z narzędzi](./04-tool-use/README.md) | Jak agenci wywołują narzędzia, aby pobierać dane lub podejmować działania. | Określ jedno narzędzie, którego potrzebowałby Twój agent w demo. |
| [05 — RAG agentowy](./05-agentic-rag/README.md) | Jak wyszukiwanie kontekstowe osadza odpowiedzi agenta w dokumentach lub danych. | Zdecyduj, jakiego źródła wiedzy Twoje demo powinno szukać. |
| [06 — Godni zaufania agenci](./06-building-trustworthy-agents/README.md) | Jak dodawać zabezpieczenia, nadzór i bezpieczniejsze zachowanie. | Dodaj regułę określającą, kiedy agent powinien najpierw zapytać użytkownika. |
| [07 — Projektowanie planowania](./07-planning-design/README.md) | Jak agenci dzielą większe cele na mniejsze kroki. | Zapisz trzyetapowy plan realizacji prośby obsługiwanej przez demo. |
| [08 — Projektowanie systemów wieloagentowych](./08-multi-agent/README.md) | Jak zależności sekwencyjne i równoległe rozgałęzianie/oraz scalanie przepływów pracy koordynują wyspecjalizowanych agentów. | Zdecyduj, czy agenci mogą pracować niezależnie, czy jeden musi otrzymać wynik pracy drugiego. |
| [09 — Metapoznanie](./09-metacognition/README.md) | Jak agenci mogą sprawdzać i ulepszać własne wyniki. | Dodaj końcową samokontrolę przed odpowiedzią agenta. |
| [10 — Agenci AI w środowisku produkcyjnym](./10-ai-agents-production/README.md) | Co się zmienia, gdy agent przechodzi z wersji demonstracyjnej do produkcyjnej. | Wypisz elementy do monitorowania: jakość, koszt, opóźnienia i awarie. |
| [11 — Protokoły agentowe](./11-agentic-protocols/README.md) | Jak MCP, A2A i NLWeb łączą agentów z narzędziami, danymi i innymi agentami. Przykłady MCP korzystają z aktualnego SDK Python 2.x; przepływ pracy w notebooku działa w jednym procesie, a zależności zdalnego A2A są opcjonalne. | Wskaż, gdzie standardowy protokół mógłby uprościć integrację, i odróżnij współpracę lokalną od zdalnej komunikacji A2A. |
| [12 — Inżynieria kontekstu](./12-context-engineering/README.md) | Jak wybierać, skracać, izolować i zarządzać kontekstem. | Zdecyduj, co powinno znaleźć się w prompcie, a co należy z niego wykluczyć. |
| [13 — Pamięć agentów](./13-agent-memory/README.md) | Jak agenci mogą zapisywać przydatne informacje między interakcjami. | Wybierz jedną bezpieczną preferencję, którą demo mogłoby zapamiętać. |
| [14 — Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Elementy składowe agentów i przepływów pracy charakterystyczne dla frameworka, a także hostowanie agentów LangChain/i LangGraph w Microsoft Foundry. | Przyporządkuj kroki swojego demo do pojęć z frameworka. |
| [15 — Agenci obsługujący komputer](./15-browser-use/README.md) | Jak agenci mogą korzystać z przeglądarek lub interfejsów użytkownika, w tym z rzeczywistych przykładów, takich jak Microsoft Project Opal. | Wybierz jedno zadanie w przeglądarce, które nadal powinno wymagać potwierdzenia użytkownika. |
| [16 — Wdrażanie skalowalnych agentów](./16-deploying-scalable-agents/README.md) | Jak przenieść agenta z prototypu do skalowalnego, obserwowalnego wdrożenia produkcyjnego w Microsoft Foundry (— hostowani agenci, routing modeli, buforowanie, bramki ewaluacyjne, testy dymne). | Wypisz kwestie produkcyjne wymagające jeszcze rozwiązania w Twoim demo: hosting, routing, koszt, ewaluacja. |
| [17 — Tworzenie lokalnych agentów AI](./17-creating-local-ai-agents/README.md) | Jak budować agentów działających lokalnie, całkowicie na Twoim komputerze, z Foundry Local i Qwen (— lokalne narzędzia, lokalny RAG, lokalne MCP). | Zdecyduj, które części Twojego demo powinny pozostać prywatne i działać lokalnie. |
| [18 — Zabezpieczanie agentów AI](./18-securing-ai-agents/README.md) | Jak sprawić, by działania agentów były łatwiejsze do audytowania i odporne na manipulacje. | Zdecyduj, które działania w Twoim demo powinny być rejestrowane lub potwierdzane. |

## Weryfikowanie wdrożonych agentów za pomocą testów dymnych

Podczas wdrażania agenta (z lekcji 16), **test dymny** to najtańszy pierwszy
sposób sprawdzenia, czy wdrożenie rzeczywiście odpowiada. To repozytorium zawiera gotowe do uruchomienia
katalogi w [tests/](./tests/README.md) dla agentów możliwych do wdrożenia z lekcji
01, 04, 05 i 16, zintegrowane z
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub
. Uruchom je na karcie **Actions** po wdrożeniu agenta z danej lekcji.
Testy dymne to pierwszy etap weryfikacji — ewaluacja offline i online w (lekcjach 10 i 16)
pozwoli Ci określić, jak *dobry* jest agent.

## Najważniejsze pojęcia wyjaśnione przystępnie

### Narzędzia

Narzędzie to coś, co agent może wywołać, aby wykonać zadanie poza modelem. Dobre narzędzie
ma jasną nazwę, wąski zakres działania, typowane dane wejściowe, przewidywalny wynik i bezpieczny sposób
obsługi błędów.

W przypadku demonstracyjnego agenta pomocniczego do kursu narzędzie mogłoby:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG i wiedza

RAG pomaga agentowi odpowiadać na podstawie materiałów źródłowych, zamiast zgadywać. W tym
kursie źródłami mogą być pliki README lekcji, przykłady kodu lub zewnętrzne
zasoby, do których odsyłają lekcje.

Korzystaj z RAG, gdy odpowiedź powinna opierać się na dokumentach, danych lub aktualnych
plikach projektu.

### Planowanie

Planowanie jest przydatne, gdy prośba obejmuje więcej niż jeden krok. Plany powinny być krótkie i
na tyle czytelne, by programista lub użytkownik mógł je sprawdzić.

Plan dla demo mógłby wyglądać tak:

1. Znajdź lekcje dotyczące korzystania z narzędzi.
2. Streść najistotniejsze lekcje.
3. Zaproponuj jedno ćwiczenie praktyczne.

### Kontekst

Kontekst to informacje, które model widzi w danej chwili. Zbyt mało kontekstu może sprawić, że agent
przeoczy ważne szczegóły. Zbyt dużo kontekstu może spowolnić działanie agenta, zwiększyć koszty
lub ułatwić wprowadzenie go w błąd.

Dobra inżynieria kontekstu polega na wybraniu właściwych informacji do kolejnego
wywołania modelu.

### Pamięć

Pamięć to informacje zapisywane do późniejszego wykorzystania. Nie zapisuj wszystkiego. Zapisuj je
tylko wtedy, gdy są przydatne, bezpieczne i łatwe do zmodyfikowania lub usunięcia.

Przykładowo zapamiętanie „osoba ucząca się preferuje przykłady w Pythonie” może być przydatne.
Zwykle nie należy zapamiętywać wrażliwych danych osobowych.

### Ewaluacja i obserwowalność

Ewaluacja odpowiada na pytanie: czy agent zrobił to, co należy?

Obserwowalność odpowiada na pytanie: czy widzimy, jak do tego doszło?

W przypadku agentów działających na produkcji śledź wywołania modeli i narzędzi, pobrany kontekst,
opóźnienia, koszty, błędy i opinie użytkowników.

### Zaufanie i bezpieczeństwo

Zaufani agenci potrzebują czegoś więcej niż pomocnego promptu. Korzystaj z narzędzi o minimalnych uprawnieniach,
wymagaj zgody człowieka na działania o dużym wpływie, w razie potrzeby usuwaj dane z treści oraz zapisuj dzienniki lub
potwierdzenia działań, które muszą podlegać audytowi.

## 15-minutowa rutyna powtórkowa

Po każdej lekcji skorzystaj z tej rutyny:

1. **Podsumuj lekcję jednym zdaniem.**
2. **Wskaż nową funkcję agenta.** Na przykład: korzystanie z narzędzi, wyszukiwanie,
   planowanie, pamięć, obserwowalność lub bezpieczeństwo.
3. **Dodaj ją do demonstracyjnego pomocnika kursu.** Co zmienia się teraz w demonstracji?
4. **Znajdź zagrożenie.** Co może pójść nie tak, jeśli ta funkcja zostanie niewłaściwie użyta?
5. **Napisz jedno pytanie testowe.** Jak sprawdzisz, czy agent zachowuje się prawidłowo?

## Szybki test własny

Zanim przejdziesz dalej, spróbuj odpowiedzieć na te pytania:

1. Co agent potrafi zrobić samodzielnie, a zwykły chatbot nie?
2. Jakiego narzędzia agent będzie potrzebować w pierwszej kolejności i dlaczego?
3. Jakie źródło wiedzy powinno stanowić podstawę odpowiedzi agenta?
4. Jaki kontekst należy uwzględnić w następnym wywołaniu modelu?
5. Co agent powinien zapamiętywać, a czego nie powinien przechowywać?
6. Kiedy agent powinien poprosić człowieka o zgodę?
7. Jakie dzienniki, ślady lub potwierdzenia pomogłyby później debugować agenta lub przeprowadzić jego audyt?

## Propozycja ćwiczenia końcowego

Na koniec kursu zbuduj małego agenta, który pomoże uczestnikowi poruszać się po tym
repozytorium.

Wersja minimalna:

- Przyjmuj od użytkownika temat.
- Znajduj najbardziej odpowiednie lekcje.
- Podsumowuj, od czego zacząć czytanie.
- Proponuj jedno praktyczne zadanie.
- Pokazuj, z których plików lekcji lub linków skorzystano.

Wersja rozszerzona:

- Zapamiętuj preferowany język programowania uczestnika.
- Przed udzieleniem odpowiedzi opracuj prosty plan.
- Przed udzieleniem ostatecznej odpowiedzi dodaj etap samodzielnej weryfikacji.
- Zapisuj wywołania narzędzi i pobrane źródła.
- Proś o potwierdzenie przed otwarciem przeglądarki lub rozpoczęciem zadań z automatyzacją interfejsu użytkownika.

To niewielki, ale realistyczny sposób na ćwiczenie korzystania z narzędzi, RAG, planowania,
kontekstu, pamięci, obserwowalności i zaufania w jednym projekcie.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->