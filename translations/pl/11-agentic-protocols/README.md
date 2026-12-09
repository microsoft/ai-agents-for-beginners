# Korzystanie z protokołów agentowych (MCP, A2A i NLWeb)

[![Protokoły agentowe](../../../translated_images/pl/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Kliknij obraz powyżej, aby obejrzeć wideo z tej lekcji)_

Wraz ze wzrostem wykorzystania agentów AI rośnie też zapotrzebowanie na protokoły, które zapewniają standaryzację i bezpieczeństwo oraz wspierają otwarte innowacje. W tej lekcji omówimy 3 protokoły, które mają sprostać temu zapotrzebowaniu — Model Context Protocol (MCP), Agent to Agent (A2A) i Natural Language Web (NLWeb).

## Wprowadzenie

W tej lekcji omówimy:

• Jak **MCP** umożliwia agentom AI dostęp do zewnętrznych narzędzi i danych w celu realizacji zadań użytkowników.

•  Jak **A2A** umożliwia komunikację i współpracę między różnymi agentami AI.

• Jak **NLWeb** udostępnia interfejsy w języku naturalnym na dowolnej stronie internetowej, umożliwiając agentom AI odkrywanie i przeglądanie jej zawartości.

## Cele nauki

• **Określić** główny cel i zalety MCP, A2A i NLWeb w kontekście agentów AI.

• **Wyjaśnić**, jak każdy protokół ułatwia komunikację i interakcję między modelami LLM, narzędziami i innymi agentami.

• **Rozpoznać** odrębne role, jakie każdy protokół odgrywa w tworzeniu złożonych systemów agentowych.

## Model Context Protocol

**Model Context Protocol (MCP)** to otwarty standard, który zapewnia ustandaryzowany sposób przekazywania kontekstu i narzędzi modelom LLM przez aplikacje. Umożliwia to zastosowanie „uniwersalnego adaptera” do różnych źródeł danych i narzędzi, z którymi agenci AI mogą łączyć się w spójny sposób.

Przyjrzyjmy się komponentom MCP, jego zaletom w porównaniu z bezpośrednim korzystaniem z API oraz przykładowi użycia serwera MCP przez agentów AI.

### Główne komponenty MCP

MCP działa w **architekturze klient-serwer**, a jego główne komponenty to:

• **Hosty** to aplikacje LLM (na przykład edytor kodu, taki jak VSCode), które inicjują połączenia z serwerem MCP.

• **Klienci** to komponenty aplikacji hosta, które utrzymują połączenia jeden do jednego z serwerami.

• **Serwery** to lekkie programy udostępniające określone funkcje.

Protokół obejmuje trzy podstawowe elementy, czyli możliwości serwera MCP:

• **Narzędzia**: To pojedyncze działania lub funkcje, które agent AI może wywołać, aby wykonać określoną czynność. Na przykład usługa pogodowa może udostępniać narzędzie „sprawdź pogodę”, a serwer e-commerce — narzędzie „kup produkt”. Serwery MCP w wykazie swoich możliwości podają nazwę i opis każdego narzędzia oraz jego schemat danych wejściowych i wyjściowych.

• **Zasoby**: To elementy danych lub dokumenty dostępne w trybie tylko do odczytu, które może udostępniać serwer MCP, a klienci mogą pobierać je na żądanie. Przykłady obejmują zawartość plików, rekordy bazy danych lub pliki dzienników. Zasoby mogą być tekstowe (na przykład kod lub JSON) albo binarne (na przykład obrazy lub pliki PDF).

• **Monity**: To predefiniowane szablony zawierające sugerowane monity, które umożliwiają realizację bardziej złożonych przepływów pracy.

### Zalety MCP

MCP oferuje agentom AI znaczące korzyści:

• **Dynamiczne wykrywanie narzędzi**: Agenci mogą dynamicznie otrzymywać od serwera listę dostępnych narzędzi wraz z opisami ich działania. Różni się to od tradycyjnych interfejsów API, które często wymagają statycznego kodu integracji, co oznacza, że każda zmiana w API wymaga aktualizacji kodu. MCP oferuje podejście „zintegruj raz”, zapewniające większą elastyczność.

• **Współdziałanie między modelami LLM**: MCP działa z różnymi modelami LLM, zapewniając elastyczność w wyborze modeli bazowych i ocenie ich pod kątem lepszej wydajności.

• **Ustandaryzowane zabezpieczenia**: MCP obejmuje standardową metodę uwierzytelniania, co zwiększa skalowalność przy dodawaniu dostępu do kolejnych serwerów MCP. Jest to prostsze niż zarządzanie różnymi kluczami i typami uwierzytelniania dla wielu tradycyjnych interfejsów API.

### Przykład MCP

![Diagram MCP](../../../translated_images/pl/mcp-diagram.e4ca1cbd551444a1.webp)

Wyobraź sobie, że użytkownik chce zarezerwować lot za pomocą asystenta AI opartego na MCP.

1. **Połączenie**: Asystent AI (klient MCP) łączy się z serwerem MCP udostępnionym przez linię lotniczą.

2. **Wykrywanie narzędzi**: Klient pyta serwer MCP linii lotniczej: „Jakie narzędzia są dostępne?”. Serwer odpowiada, podając narzędzia takie jak „wyszukaj loty” i „zarezerwuj loty”.

3. **Wywołanie narzędzia**: Następnie prosisz asystenta AI: „Wyszukaj lot z Portland do Honolulu”. Asystent AI, korzystając z modelu LLM, rozpoznaje, że musi wywołać narzędzie „wyszukaj loty”, i przekazuje odpowiednie parametry (miejsce wylotu, miejsce docelowe) do serwera MCP.

4. **Wykonanie i odpowiedź**: Serwer MCP, działający jako pośrednik, wykonuje rzeczywiste wywołanie wewnętrznego interfejsu API rezerwacji linii lotniczej. Następnie odbiera informacje o locie (np. dane JSON) i odsyła je asystentowi AI.

5. **Dalsza interakcja**: Asystent AI przedstawia dostępne loty. Gdy wybierzesz lot, asystent może wywołać narzędzie „zarezerwuj lot” na tym samym serwerze MCP, kończąc rezerwację.

## Protokół Agent-to-Agent (A2A)

Podczas gdy MCP skupia się na łączeniu modeli LLM z narzędziami, **protokół Agent-to-Agent (A2A)** idzie o krok dalej, umożliwiając komunikację i współpracę między różnymi agentami AI. A2A łączy agentów AI działających w różnych organizacjach, środowiskach i stosach technologicznych, aby wspólnie realizowali zadania.

Przyjrzymy się komponentom i zaletom A2A oraz przykładowemu zastosowaniu go w naszej aplikacji turystycznej.

[Notatnik agenta turystycznego](./code_samples/11-a2a-agent-framework.ipynb) przekazuje wiadomości między agentami w jednym procesie Pythona. Korzysta ze [standardowej konfiguracji kursu](../00-course-setup/README.md), a nie z klienta ani serwera A2A.

Aby zamiast tego połączyć się ze zdalnym agentem A2A, zainstaluj [opcjonalne zależności A2A](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) w tym samym środowisku. W katalogu głównym repozytorium uruchom `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`. Spowoduje to zainstalowanie adaptera `agent-framework-a2a` w wersji zapoznawczej od Microsoftu oraz zgodnej biblioteki protokołu `a2a-sdk`. Przykład klienta znajdziesz w sekcji [Połącz się z agentem A2A](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python).

### Główne komponenty A2A

A2A umożliwia komunikację między agentami i ich współpracę przy realizacji części zadania użytkownika. Każdy komponent protokołu ma w tym swój udział:

#### Karta agenta

Podobnie jak serwer MCP udostępnia listę narzędzi, karta agenta zawiera:
- Nazwę agenta.
- **Opis zadań ogólnych**, które wykonuje.
- **Listę konkretnych umiejętności** wraz z opisami, które pomagają innym agentom (a nawet użytkownikom) zrozumieć, kiedy i dlaczego warto wywołać danego agenta.
- **Bieżący adres URL punktu końcowego** agenta
- **Wersję** i **możliwości** agenta, takie jak przesyłanie odpowiedzi strumieniowo i powiadomienia push.

#### Wykonawca agenta

Wykonawca agenta odpowiada za **przekazywanie kontekstu czatu użytkownika zdalnemu agentowi**; zdalny agent potrzebuje go, by zrozumieć zadanie do wykonania. Na serwerze A2A agent korzysta z własnego dużego modelu językowego (LLM), aby analizować przychodzące żądania i wykonywać zadania przy użyciu własnych narzędzi wewnętrznych.

#### Artefakt

Po wykonaniu żądanego zadania przez zdalnego agenta jego rezultat jest tworzony jako artefakt. Artefakt **zawiera wynik pracy agenta**, **opis wykonanych czynności** oraz **kontekst tekstowy** przekazywany za pośrednictwem protokołu. Po wysłaniu artefaktu połączenie ze zdalnym agentem zostaje zamknięte do czasu, gdy znów będzie potrzebne.

#### Kolejka zdarzeń

Ten komponent służy do **obsługi aktualizacji i przekazywania wiadomości**. Jest szczególnie ważny w systemach agentowych działających w środowisku produkcyjnym, ponieważ zapobiega zamknięciu połączenia między agentami przed ukończeniem zadania, zwłaszcza gdy jego realizacja trwa dłużej.

### Zalety A2A

• **Usprawniona współpraca**: Umożliwia agentom różnych dostawców i platform wzajemną komunikację, udostępnianie kontekstu i współpracę, ułatwiając płynną automatyzację w systemach, które tradycyjnie nie były ze sobą połączone.

• **Elastyczny wybór modelu**: Każdy agent A2A może samodzielnie zdecydować, którego modelu LLM użyje do obsługi żądań, co pozwala dobierać zoptymalizowane lub dostrojone modele dla poszczególnych agentów — w przeciwieństwie do pojedynczego połączenia z modelem LLM w niektórych scenariuszach MCP.

• **Wbudowane uwierzytelnianie**: Uwierzytelnianie jest bezpośrednio zintegrowane z protokołem A2A, zapewniając solidne zabezpieczenia interakcji między agentami.

### Przykład A2A

![Diagram A2A](../../../translated_images/pl/A2A-Diagram.8666928d648acc26.webp)

Rozwińmy nasz scenariusz rezerwacji podróży, tym razem z użyciem A2A.

1. **Żądanie użytkownika do systemu wieloagentowego**: Użytkownik korzysta z klienta/agenta A2A „Agenta turystycznego”, na przykład mówiąc: „Zarezerwuj mi na przyszły tydzień całą podróż do Honolulu, w tym loty, hotel i samochód z wypożyczalni”.

2. **Koordynacja przez agenta turystycznego**: Agent turystyczny otrzymuje to złożone żądanie. Korzysta z modelu LLM, aby przeanalizować zadanie i ustalić, że musi skontaktować się z innymi wyspecjalizowanymi agentami.

3. **Komunikacja między agentami**: Agent turystyczny korzysta następnie z protokołu A2A, aby połączyć się z agentami realizującymi kolejne etapy, takimi jak „Agent linii lotniczej”, „Agent hotelowy” i „Agent wypożyczalni samochodów”, utworzonymi przez różne firmy.

4. **Delegowanie realizacji zadań**: Agent turystyczny wysyła konkretne zadania do tych wyspecjalizowanych agentów (np. „Znajdź loty do Honolulu”, „Zarezerwuj hotel”, „Wypożycz samochód”). Każdy z tych agentów, działając w oparciu o własne modele LLM i korzystając z własnych narzędzi (którymi mogą być serwery MCP), realizuje przypisaną mu część rezerwacji.

5. **Zbiorcza odpowiedź**: Gdy wszyscy agenci realizujący kolejne etapy wykonają swoje zadania, agent turystyczny zestawia wyniki (szczegóły lotu, potwierdzenie rezerwacji hotelu i wypożyczenia samochodu) i wysyła użytkownikowi kompleksową odpowiedź w formie rozmowy.

## Natural Language Web (NLWeb)

Strony internetowe od dawna są głównym sposobem uzyskiwania przez użytkowników dostępu do informacji i danych w internecie.

Przyjrzyjmy się różnym komponentom NLWeb, jego zaletom oraz przykładowi działania NLWeb w naszej aplikacji turystycznej.

### Komponenty NLWeb

- **Aplikacja NLWeb (podstawowy kod usługi)**: System, który przetwarza pytania zadawane w języku naturalnym. Łączy różne elementy platformy, aby tworzyć odpowiedzi. Można o nim myśleć jak o **silniku obsługującym funkcje języka naturalnego** na stronie internetowej.

- **Protokół NLWeb**: To **podstawowy zestaw reguł interakcji ze stroną internetową w języku naturalnym**. Zwraca odpowiedzi w formacie JSON (często z użyciem Schema.org). Jego celem jest stworzenie prostej podstawy dla „sieci AI”, podobnie jak HTML umożliwił udostępnianie dokumentów online.

- **Serwer MCP (punkt końcowy Model Context Protocol)**: Każda konfiguracja NLWeb działa również jako **serwer MCP**. Oznacza to, że może **udostępniać narzędzia (takie jak metoda „ask”) i dane** innym systemom AI. W praktyce dzięki temu treści i funkcje strony internetowej mogą być wykorzystywane przez agentów AI, a sama strona może stać się częścią szerszego „ekosystemu agentów”.

- **Modele osadzające**: Modele te służą do **przekształcania treści strony internetowej w reprezentacje numeryczne zwane wektorami** (osadzeniami). Wektory te odwzorowują znaczenie w sposób, który umożliwia komputerom porównywanie i wyszukiwanie danych. Są przechowywane w specjalnej bazie danych, a użytkownicy mogą wybrać model osadzający, którego chcą użyć.

- **Wektorowa baza danych (mechanizm wyszukiwania)**: Ta baza danych **przechowuje osadzenia treści strony internetowej**. Gdy ktoś zadaje pytanie, NLWeb sprawdza wektorową bazę danych, aby szybko znaleźć najbardziej trafne informacje. Zwraca szybką listę możliwych odpowiedzi uporządkowanych według podobieństwa. NLWeb współpracuje z różnymi systemami przechowywania wektorów, takimi jak Qdrant, Snowflake, Milvus, Azure AI Search i Elasticsearch.

### NLWeb na przykładzie

![NLWeb](../../../translated_images/pl/nlweb-diagram.c1e2390b310e5fe4.webp)

Wróćmy do naszej strony internetowej służącej do rezerwacji podróży, tym razem opartej na NLWeb.

1. **Wczytywanie danych**: Istniejące katalogi produktów na stronie turystycznej (np. wykazy lotów, opisy hoteli, pakiety wycieczek) są formatowane przy użyciu Schema.org lub wczytywane za pośrednictwem kanałów RSS. Narzędzia NLWeb wczytują te ustrukturyzowane dane, tworzą osadzenia i zapisują je w lokalnej lub zdalnej wektorowej bazie danych.

2. **Zapytanie w języku naturalnym (użytkownik)**: Użytkownik odwiedza stronę internetową i zamiast poruszać się po menu, wpisuje w interfejsie czatu: „Znajdź mi przyjazny rodzinom hotel w Honolulu z basenem na przyszły tydzień”.

3. **Przetwarzanie przez NLWeb**: Aplikacja NLWeb odbiera to zapytanie. Przesyła je do modelu LLM w celu zrozumienia, a jednocześnie przeszukuje swoją wektorową bazę danych pod kątem odpowiednich ofert hoteli.

4. **Trafne wyniki**: Model LLM pomaga zinterpretować wyniki wyszukiwania z bazy danych, znaleźć najlepsze dopasowania na podstawie kryteriów „przyjazny rodzinom”, „basen” i „Honolulu”, a następnie sformułować odpowiedź w języku naturalnym. Co ważne, odpowiedź zawiera informacje o rzeczywistych hotelach z katalogu strony, dzięki czemu unika się zmyślonych danych.

5. **Interakcja z agentem AI**: Ponieważ NLWeb działa jako serwer MCP, zewnętrzny agent turystyczny AI może również połączyć się z instancją NLWeb tej strony internetowej. Agent AI może wtedy użyć metody MCP `ask`, aby bezpośrednio wysłać zapytanie do strony: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. Instancja NLWeb przetworzy je, korzystając ze swojej bazy danych zawierającej informacje o restauracjach (jeśli została wczytana), i zwróci ustrukturyzowaną odpowiedź JSON.

### Masz więcej pytań o MCP/A2A/NLWeb?

Dołącz do [serwera Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D), aby spotkać innych uczestników kursu, wziąć udział w dyżurach konsultacyjnych i uzyskać odpowiedzi na pytania dotyczące agentów AI.

## Zasoby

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