# Korzystanie z protokołów agentowych (MCP, A2A i NLWeb)

[![Protokoły agentowe](../../../translated_images/pl/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Kliknij powyższy obraz, aby obejrzeć nagranie z tej lekcji)_

Wraz ze wzrostem wykorzystania agentów AI rośnie zapotrzebowanie na protokoły zapewniające standaryzację i bezpieczeństwo oraz wspierające otwarte innowacje. W tej lekcji omówimy 3 protokoły, które mają sprostać tym potrzebom: Model Context Protocol (MCP), Agent to Agent (A2A) i Natural Language Web (NLWeb).

## Wprowadzenie

W tej lekcji omówimy:

• Jak **MCP** umożliwia agentom AI dostęp do zewnętrznych narzędzi i danych w celu realizacji zadań użytkowników.

• Jak **A2A** umożliwia komunikację i współpracę między różnymi agentami AI.

• Jak **NLWeb** wprowadza interfejsy języka naturalnego na dowolnej stronie internetowej, umożliwiając agentom AI znajdowanie i wykorzystywanie jej treści.

## Cele nauki

• **Określić** podstawowe zastosowania i zalety MCP, A2A oraz NLWeb w kontekście agentów AI.

• **Wyjaśnić** jak każdy protokół ułatwia komunikację i interakcję między modelami LLM, narzędziami i innymi agentami.

• **Rozpoznać** odrębne role każdego protokołu w budowaniu złożonych systemów agentowych.

## Model Context Protocol

Protokół **Model Context Protocol (MCP)** to otwarty standard, który zapewnia ujednolicony sposób dostarczania kontekstu i narzędzi modelom LLM przez aplikacje. Umożliwia to stworzenie „uniwersalnego adaptera” do różnych źródeł danych i narzędzi, z którymi agenci AI mogą łączyć się w spójny sposób.

Przyjrzyjmy się komponentom MCP, jego zaletom w porównaniu z bezpośrednim korzystaniem z API oraz przykładowi wykorzystania serwera MCP przez agentów AI.

### Główne komponenty MCP

MCP działa w oparciu o **architekturę klient-serwer** i składa się z następujących głównych komponentów:

• **Hosty** to aplikacje korzystające z LLM (na przykład edytor kodu, taki jak VSCode) które inicjują połączenia z serwerem MCP.

• **Klienci** to komponenty aplikacji hosta, które utrzymują połączenia jeden do jednego z serwerami.

• **Serwery** to lekkie programy udostępniające określone możliwości.

Protokół obejmuje trzy podstawowe elementy — możliwości serwera MCP:

• **Narzędzia**: To konkretne działania lub funkcje, które agent AI może wywołać, aby wykonać określone zadanie. Na przykład usługa pogodowa może udostępniać narzędzie „get weather”, a serwer handlu elektronicznego — narzędzie „purchase product”. Serwery MCP ogłaszają nazwy i opisy swoich narzędzi oraz schemat wejściowy/i wyjściowy w wykazie swoich możliwości.

• **Zasoby**: To elementy danych lub dokumenty tylko do odczytu, które może udostępniać serwer MCP i które klienci mogą pobierać na żądanie. Przykłady obejmują zawartość plików, rekordy baz danych i pliki dzienników. Zasoby mogą być tekstowe (na przykład kod lub JSON) albo binarne (na przykład obrazy lub pliki PDF).

• **Podpowiedzi**: To wstępnie zdefiniowane szablony zawierające sugerowane podpowiedzi, które umożliwiają realizację bardziej złożonych przepływów pracy.

### Zalety MCP

MCP oferuje agentom AI istotne korzyści:

• **Dynamiczne wykrywanie narzędzi**: Agenci mogą dynamicznie otrzymywać od serwera listę dostępnych narzędzi wraz z opisami ich działania. To odróżnia MCP od tradycyjnych interfejsów API, których integracja często wymaga statycznego kodu, co oznacza konieczność aktualizowania kodu po każdej zmianie API. MCP umożliwia integrację tylko raz, zapewniając większą elastyczność.

• **Interoperacyjność między modelami LLM**: MCP działa z różnymi modelami LLM, zapewniając elastyczność w wyborze modeli podstawowych i testowaniu ich wydajności.

• **Standaryzowane zabezpieczenia**: MCP obejmuje standardową metodę uwierzytelniania, co ułatwia skalowanie w przypadku dodawania dostępu do kolejnych serwerów MCP. Jest to prostsze niż zarządzanie różnymi kluczami i metodami uwierzytelniania dla wielu tradycyjnych interfejsów API.

### Przykład MCP

![Diagram MCP](../../../translated_images/pl/mcp-diagram.e4ca1cbd551444a1.webp)

Wyobraź sobie, że użytkownik chce zarezerwować lot za pomocą asystenta AI opartego na MCP.

1. **Połączenie**: Asystent AI (klient MCP) łączy się z serwerem MCP udostępnionym przez linię lotniczą.

2. **Wykrywanie narzędzi**: Klient pyta serwer MCP linii lotniczej: „Jakie narzędzia są dostępne?”. Serwer odpowiada, wymieniając narzędzia takie jak „search flights” i „book flights”.

3. **Wywołanie narzędzia**: Następnie prosisz asystenta AI: „Wyszukaj lot z Portland do Honolulu”. Asystent AI, korzystając ze swojego modelu LLM, rozpoznaje, że musi wywołać narzędzie „search flights”, i przekazuje odpowiednie parametry (miejsce wylotu i miejsce docelowe) do serwera MCP.

4. **Wykonanie i odpowiedź**: Serwer MCP, działając jako warstwa pośrednicząca, wykonuje właściwe wywołanie wewnętrznego interfejsu API linii lotniczej do rezerwacji. Następnie otrzymuje informacje o locie (np. dane JSON) i odsyła je do asystenta AI.

5. **Dalsza interakcja**: Asystent AI przedstawia dostępne loty. Gdy wybierzesz jeden z nich, asystent może wywołać narzędzie „book flight” na tym samym serwerze MCP, aby sfinalizować rezerwację.

## Protokół Agent-to-Agent (A2A)

MCP koncentruje się na łączeniu modeli LLM z narzędziami, natomiast protokół **Agent-to-Agent (A2A) idzie o krok dalej,** umożliwiając komunikację i współpracę między różnymi agentami AI. A2A łączy agentów AI działających w różnych organizacjach, środowiskach i stosach technologicznych, aby wspólnie realizować zadania.

Przyjrzymy się komponentom i zaletom A2A oraz przykładowi jego zastosowania w naszej aplikacji turystycznej.

Notes [travel-agent](./code_samples/11-a2a-agent-framework.ipynb) przekazuje wiadomości między agentami w ramach jednego procesu Pythona. Korzysta ze [standardowej konfiguracji kursu](../00-course-setup/README.md), a nie z klienta ani serwera A2A.

Aby zamiast tego połączyć się ze zdalnym agentem A2A, zainstaluj [opcjonalne wymagania A2A](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) w tym samym środowisku. W katalogu głównym repozytorium uruchom `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`. Spowoduje to instalację wersji zapoznawczej adaptera firmy Microsoft `agent-framework-a2a` oraz zgodnej z nim `a2a-sdk` biblioteki protokołu. Zobacz [Łączenie się z agentem A2A](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) — przykład klienta.

### Główne komponenty A2A

A2A umożliwia komunikację między agentami i współpracę nad realizacją zadań cząstkowych użytkownika. Każdy komponent protokołu ma w tym swój udział:

#### Karta agenta

Podobnie jak serwer MCP udostępnia listę narzędzi, karta agenta zawiera:
- nazwę agenta.
- Ogólny **opis zadań** wykonywanych przez agenta.
- Listę **konkretnych umiejętności** wraz z opisami, które pomagają innym agentom (lub nawet użytkownikom) zrozumieć, kiedy i dlaczego warto wywołać danego agenta.
- Bieżący **adres URL punktu końcowego** agenta
- Wersję **i** możliwości **agenta, takie jak przesyłanie odpowiedzi strumieniowo i powiadomienia push.** agenta.

#### Moduł wykonawczy agenta

Moduł wykonawczy agenta odpowiada za **przekazanie zdalnemu agentowi kontekstu rozmowy z użytkownikiem**, — zdalny agent potrzebuje go, aby zrozumieć zadanie do wykonania. Na serwerze A2A agent korzysta z własnego dużego modelu językowego (LLM) do analizowania przychodzących żądań i realizowania zadań za pomocą własnych narzędzi.

#### Artefakt

Po wykonaniu żądanego zadania przez zdalnego agenta powstaje rezultat jego pracy, czyli artefakt. **Zawiera on wynik pracy agenta**, oraz **opis wykonanych działań**, i **kontekst tekstowy** przesyłany za pośrednictwem protokołu. Po wysłaniu artefaktu połączenie ze zdalnym agentem zostaje zamknięte i jest ponownie nawiązywane w razie potrzeby.

#### Kolejka zdarzeń

Ten komponent służy do **obsługi aktualizacji i przekazywania wiadomości.**. Jest szczególnie ważny w środowiskach produkcyjnych systemów agentowych, ponieważ zapobiega zamknięciu połączenia między agentami przed ukończeniem zadania — zwłaszcza gdy jego realizacja może trwać dłużej.

### Zalety A2A

• **Lepsza współpraca**: Umożliwia agentom różnych dostawców i platform interakcję, wymianę kontekstu i współpracę, ułatwiając płynną automatyzację w systemach, które tradycyjnie nie były ze sobą połączone.

• **Elastyczność wyboru modelu**: Każdy agent A2A może samodzielnie wybrać model LLM obsługujący jego żądania, co umożliwia optymalizację lub dostrajanie modeli dla poszczególnych agentów — w przeciwieństwie do niektórych scenariuszy MCP opartych na połączeniu z jednym modelem LLM.

• **Wbudowane uwierzytelnianie**: Uwierzytelnianie jest bezpośrednio zintegrowane z protokołem A2A, zapewniając solidne ramy bezpieczeństwa interakcji między agentami.

### Przykład A2A

![Diagram A2A](../../../translated_images/pl/A2A-Diagram.8666928d648acc26.webp)

Rozbudujmy nasz scenariusz rezerwacji podróży, tym razem z wykorzystaniem A2A.

1. **Żądanie użytkownika skierowane do wielu agentów**: Użytkownik korzysta z klienta A2A „Travel Agent”/— na przykład prosząc: „Zarezerwuj na przyszły tydzień całą podróż do Honolulu, w tym lot, hotel i samochód z wypożyczalni”.

2. **Koordynacja przez agenta Travel Agent**: Agent Travel Agent otrzymuje to złożone żądanie. Korzysta ze swojego modelu LLM, aby przeanalizować zadanie i ustalić, że musi skontaktować się z innymi wyspecjalizowanymi agentami.

3. **Komunikacja między agentami**: Następnie agent Travel Agent korzysta z protokołu A2A, aby połączyć się z agentami niższego szczebla, takimi jak „Airline Agent”, „Hotel Agent” i „Car Rental Agent”, utworzonymi przez różne firmy.

4. **Delegowane wykonywanie zadań**: Agent Travel Agent wysyła konkretne zadania do wyspecjalizowanych agentów (np. „Znajdź loty do Honolulu”, „Zarezerwuj hotel”, „Wynajmij samochód”). Każdy z tych wyspecjalizowanych agentów, korzystający z własnego modelu LLM i własnych narzędzi (którymi mogą być również serwery MCP), realizuje przypisaną mu część rezerwacji.

5. **Zbiorcza odpowiedź**: Gdy wszyscy agenci niższego szczebla zakończą swoje zadania, agent Travel Agent zbiera wyniki (szczegóły lotu, potwierdzenie rezerwacji hotelu i wynajmu samochodu) i wysyła użytkownikowi wyczerpującą odpowiedź w formie rozmowy.

## Internet w języku naturalnym (NLWeb)

Strony internetowe od dawna są głównym sposobem uzyskiwania przez użytkowników dostępu do informacji i danych w internecie.

Przyjrzyjmy się różnym komponentom i zaletom NLWeb oraz przykładowi działania NLWeb w naszej aplikacji turystycznej.

### Komponenty NLWeb

- **Aplikacja NLWeb (Kod podstawowych usług)**: System przetwarzający pytania w języku naturalnym. Łączy różne elementy platformy, aby tworzyć odpowiedzi. Można go traktować jako **silnik obsługujący funkcje języka naturalnego** na stronie internetowej.

- **Protokół NLWeb**: To **podstawowy zestaw reguł interakcji w języku naturalnym** ze stroną internetową. Zwraca odpowiedzi w formacie JSON (często z użyciem Schema.org). Jego celem jest stworzenie prostej podstawy dla „internetu AI”, tak jak HTML umożliwił udostępnianie dokumentów w sieci.

- **Serwer MCP (Punkt końcowy Model Context Protocol)**: Każda konfiguracja NLWeb działa również jako **serwer MCP.**. Oznacza to, że może **udostępniać narzędzia (takie jak metoda „ask”,) oraz dane** innym systemom AI. W praktyce oznacza to, że agenci AI mogą korzystać z treści i funkcji witryny, dzięki czemu staje się ona częścią szerszego ekosystemu agentów.

- **Modele osadzania**: Modele te służą do **przekształcania treści witryny w reprezentacje liczbowe zwane wektorami** ((osadzeniami)). Wektory te ujmują znaczenie w formie umożliwiającej komputerom porównywanie i wyszukiwanie. Są przechowywane w specjalnej bazie danych, a użytkownicy mogą wybrać model osadzania, z którego chcą korzystać.

- **Wektorowa baza danych (Mechanizm wyszukiwania)**: Ta baza danych **przechowuje osadzenia treści witryny.**. Gdy ktoś zadaje pytanie, NLWeb sprawdza wektorową bazę danych, aby szybko znaleźć najbardziej trafne informacje. Zwraca listę możliwych odpowiedzi uszeregowanych według podobieństwa. NLWeb współpracuje z różnymi systemami przechowywania wektorów, takimi jak Qdrant, Snowflake, Milvus, Azure AI Search i Elasticsearch.

### NLWeb w praktyce

![NLWeb](../../../translated_images/pl/nlweb-diagram.c1e2390b310e5fe4.webp)

Rozważmy ponownie naszą witrynę do rezerwacji podróży, tym razem opartą na NLWeb.

1. **Pozyskiwanie danych**: Istniejące katalogi produktów witryny turystycznej (np. oferty lotów, opisy hoteli i pakiety wycieczkowe) są formatowane przy użyciu Schema.org lub wczytywane z kanałów RSS. Narzędzia NLWeb pobierają te ustrukturyzowane dane, tworzą osadzenia i zapisują je w lokalnej lub zdalnej wektorowej bazie danych.

2. **Zapytanie w języku naturalnym (Użytkownik)**: odwiedza witrynę i zamiast przeglądać menu, wpisuje w interfejsie czatu: „Znajdź mi przyjazny rodzinom hotel w Honolulu z basenem na przyszły tydzień”.

3. **Przetwarzanie przez NLWeb**: Aplikacja NLWeb otrzymuje to zapytanie. Przekazuje je do modelu LLM w celu interpretacji, a jednocześnie przeszukuje swoją wektorową bazę danych w poszukiwaniu pasujących ofert hoteli.

4. **Trafne wyniki**: Model LLM pomaga zinterpretować wyniki wyszukiwania z bazy danych, wskazać najlepsze dopasowania do kryteriów „przyjazny rodzinom”, „basen” i „Honolulu”, a następnie sformułować odpowiedź w języku naturalnym. Co ważne, odpowiedź odnosi się do rzeczywistych hoteli z katalogu witryny, dzięki czemu nie zawiera zmyślonych informacji.

5. **Interakcja z agentem AI**: Ponieważ NLWeb działa jako serwer MCP, zewnętrzny agent turystyczny AI może również połączyć się z instancją NLWeb tej witryny. Agent AI może wtedy użyć `ask` metody MCP, aby wysłać zapytanie bezpośrednio do witryny: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. Instancja NLWeb przetworzy zapytanie, korzystając ze swojej bazy danych zawierającej informacje o restauracjach (jeśli została załadowana), i zwróci ustrukturyzowaną odpowiedź JSON.

### Masz więcej pytań o MCP,/A2A/lub NLWeb?

Dołącz do [serwera Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) , aby poznać innych uczestników, wziąć udział w godzinach konsultacji i uzyskać odpowiedzi na pytania dotyczące agentów AI.

## Materiały

- [MCP dla początkujących](https://aka.ms/mcp-for-beginners)  
- [Narzędzia MCP Agent Framework](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Migracja do MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [Repozytorium NLWeb](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## Poprzednia lekcja

[Agenci AI w środowisku produkcyjnym](../10-ai-agents-production/README.md)

## Następna lekcja

[Inżynieria kontekstu dla agentów AI](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->