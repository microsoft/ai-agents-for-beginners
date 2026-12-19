[![Agentic RAG](../../../translated_images/pl/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Kliknij powyższy obraz, aby obejrzeć film z tej lekcji)_

# Agentic RAG

Ta lekcja zawiera kompleksowy przegląd Agentic Retrieval-Augmented Generation (Agentic RAG), nowego paradygmatu sztucznej inteligencji, w którym duże modele językowe (LLM-y) autonomicznie planują kolejne działania, jednocześnie pobierając informacje ze źródeł zewnętrznych. W przeciwieństwie do statycznych schematów pobierania, a następnie odczytu, Agentic RAG obejmuje iteracyjne wywołania LLM, przeplatane wywołaniami narzędzi lub funkcji oraz ustrukturyzowanymi wynikami. System ocenia rezultaty, udoskonala zapytania, w razie potrzeby uruchamia dodatkowe narzędzia i powtarza ten cykl aż do uzyskania satysfakcjonującego rozwiązania.

## Wprowadzenie

W przypadku [notatnika Python](./code_samples/05-python-agent-framework.ipynb), wykonaj [konfigurację notatnika Foundry](../00-course-setup/README.md#verify-your-setup). Baza wiedzy znajduje się w pamięci: nie jest potrzebna usługa Azure AI Search, indeks ani klucz.

W tej lekcji omówimy

- **Poznaj Agentic RAG:**  Poznaj nowy paradygmat sztucznej inteligencji, w którym duże modele językowe (LLM-y) autonomicznie planują kolejne działania, jednocześnie pobierając informacje z zewnętrznych źródeł danych.
- **Poznaj iteracyjny schemat twórca–weryfikator:** Zrozum pętlę iteracyjnych wywołań LLM, przeplatanych wywołaniami narzędzi lub funkcji oraz ustrukturyzowanymi wynikami, zaprojektowaną z myślą o poprawie poprawności i obsłudze nieprawidłowych zapytań.
- **Poznaj praktyczne zastosowania:** Wskaż sytuacje, w których Agentic RAG sprawdza się najlepiej, takie jak środowiska, w których priorytetem jest poprawność, złożone interakcje z bazami danych oraz rozbudowane przepływy pracy.

## Cele nauczania

Po ukończeniu tej lekcji dowiesz się, jak/rozumieć:

- **Zrozumienie Agentic RAG:** Poznaj nowy paradygmat sztucznej inteligencji, w którym duże modele językowe (LLM-y) autonomicznie planują kolejne działania, jednocześnie pobierając informacje z zewnętrznych źródeł danych.
- **Iteracyjny schemat twórca–weryfikator:** Poznaj koncepcję pętli iteracyjnych wywołań LLM, przeplatanych wywołaniami narzędzi lub funkcji oraz ustrukturyzowanymi wynikami, zaprojektowanej z myślą o poprawie poprawności i obsłudze nieprawidłowych zapytań.
- **Samodzielne prowadzenie procesu rozumowania:** Zrozum zdolność systemu do samodzielnego prowadzenia procesu rozumowania i podejmowania decyzji o sposobie rozwiązywania problemów bez polegania na z góry określonych ścieżkach.
- **Przepływ pracy:** Dowiedz się, jak model agentowy samodzielnie decyduje o pobraniu raportów o trendach rynkowych, wyszukaniu danych o konkurencji, zestawieniu wewnętrznych wskaźników sprzedaży, syntezie ustaleń i ocenie strategii.
- **Pętle iteracyjne, integracja narzędzi i pamięć:** Dowiedz się, jak system opiera się na zapętlonym wzorcu interakcji, zachowując stan i pamięć na kolejnych etapach, aby unikać powtarzania pętli i podejmować świadome decyzje.
- **Obsługa błędów i samokorekta:** Poznaj skuteczne mechanizmy samokorekty systemu, obejmujące ponawianie prób i zapytań, korzystanie z narzędzi diagnostycznych oraz przekazywanie spraw do nadzoru człowieka.
- **Granice autonomii:** Poznaj ograniczenia Agentic RAG, koncentrując się na autonomii ograniczonej do danej domeny, zależności od infrastruktury i przestrzeganiu zabezpieczeń.
- **Praktyczne zastosowania i korzyści:** Wskaż sytuacje, w których Agentic RAG sprawdza się najlepiej, takie jak środowiska, w których priorytetem jest poprawność, złożone interakcje z bazami danych oraz rozbudowane przepływy pracy.
- **Zarządzanie, przejrzystość i zaufanie:** Poznaj znaczenie zarządzania i przejrzystości, w tym objaśnialnego rozumowania, kontroli stronniczości i nadzoru człowieka.

## Czym jest Agentic RAG?

Agentic Retrieval-Augmented Generation (Agentic RAG) to nowy paradygmat sztucznej inteligencji, w którym duże modele językowe (LLM-y) autonomicznie planują kolejne działania, jednocześnie pobierając informacje ze źródeł zewnętrznych. W przeciwieństwie do statycznych schematów pobierania, a następnie odczytu, Agentic RAG obejmuje iteracyjne wywołania LLM, przeplatane wywołaniami narzędzi lub funkcji oraz ustrukturyzowanymi wynikami. System ocenia rezultaty, udoskonala zapytania, w razie potrzeby uruchamia dodatkowe narzędzia i powtarza ten cykl aż do uzyskania satysfakcjonującego rozwiązania. Ten iteracyjny schemat „twórca–weryfikator” poprawia poprawność, obsługuje nieprawidłowe zapytania i zapewnia wysoką jakość wyników.

System aktywnie samodzielnie prowadzi proces rozumowania, przepisuje nieudane zapytania, wybiera inne metody wyszukiwania i łączy wiele narzędzi — takich jak wyszukiwanie wektorowe w Azure AI Search, bazy danych SQL czy niestandardowe interfejsy API — przed sformułowaniem ostatecznej odpowiedzi. Cechą wyróżniającą system agentowy jest zdolność do samodzielnego prowadzenia procesu rozumowania. Tradycyjne implementacje RAG opierają się na z góry określonych ścieżkach, natomiast system agentowy autonomicznie ustala kolejność działań na podstawie jakości znalezionych informacji.

## Definicja Agentic Retrieval-Augmented Generation (Agentic RAG)

Agentic Retrieval-Augmented Generation (Agentic RAG) to nowy paradygmat rozwoju sztucznej inteligencji, w którym LLM-y nie tylko pobierają informacje z zewnętrznych źródeł danych, ale także autonomicznie planują kolejne działania. W przeciwieństwie do statycznych schematów pobierania, a następnie odczytu, lub starannie opracowanych sekwencji promptów, Agentic RAG obejmuje pętlę iteracyjnych wywołań LLM, przeplatanych wywołaniami narzędzi lub funkcji oraz ustrukturyzowanymi wynikami. Na każdym etapie system ocenia uzyskane rezultaty, decyduje, czy udoskonalić zapytania, w razie potrzeby uruchamia dodatkowe narzędzia i powtarza ten cykl aż do uzyskania satysfakcjonującego rozwiązania.

Ten iteracyjny schemat działania „twórca–weryfikator” ma poprawiać poprawność, obsługiwać nieprawidłowe zapytania kierowane do ustrukturyzowanych baz danych (np. NL2SQL)i zapewniać wyważone wyniki wysokiej jakości. Zamiast polegać wyłącznie na starannie zaprojektowanych łańcuchach promptów, system aktywnie samodzielnie prowadzi proces rozumowania. Może przepisywać nieudane zapytania, wybierać inne metody wyszukiwania i łączyć wiele narzędzi — takich jak wyszukiwanie wektorowe w Azure AI Search, bazy danych SQL czy niestandardowe interfejsy API — przed sformułowaniem ostatecznej odpowiedzi. Dzięki temu nie są potrzebne nadmiernie złożone struktury orkiestracji. Zamiast nich stosunkowo prosta pętla „wywołanie LLM → użycie narzędzia → wywołanie LLM → …” może zapewnić zaawansowane i dobrze ugruntowane wyniki.

![Podstawowa pętla Agentic RAG](../../../translated_images/pl/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Samodzielne prowadzenie procesu rozumowania

Cechą wyróżniającą system „agentowy” jest zdolność do samodzielnego prowadzenia procesu rozumowania. Tradycyjne implementacje RAG często polegają na tym, że człowiek z góry określa ścieżkę dla modelu: łańcuch myśli opisujący, co i kiedy należy pobrać.
Gdy jednak system jest rzeczywiście agentowy, samodzielnie decyduje, jak podejść do problemu. Nie tylko wykonuje skrypt, lecz autonomicznie ustala kolejność działań na podstawie jakości znalezionych informacji.
Na przykład, gdy poprosi się go o opracowanie strategii wprowadzenia produktu na rynek, nie polega wyłącznie na prompcie opisującym cały proces badawczy i decyzyjny. Zamiast tego model agentowy samodzielnie decyduje, aby:

1. Pobrać aktualne raporty o trendach rynkowych za pomocą Bing Web Grounding
2. Wyszukać istotne dane o konkurencji za pomocą Azure AI Search.
3.	Zestawić historyczne, wewnętrzne wskaźniki sprzedaży za pomocą Azure SQL Database.
4. Połączyć ustalenia w spójną strategię, której opracowanie koordynuje Azure OpenAI Service.
5.	Ocenić strategię pod kątem luk lub niespójności i w razie potrzeby zainicjować kolejną rundę wyszukiwania.
O wszystkich tych krokach — udoskonalaniu zapytań, wyborze źródeł i powtarzaniu działań aż do uzyskania „satysfakcjonującej” odpowiedzi — decyduje model, a nie człowiek, który wcześniej zaprogramował ich przebieg.

## Pętle iteracyjne, integracja narzędzi i pamięć

![Architektura integracji narzędzi](../../../translated_images/pl/tool-integration.0f569710b5c17c10.webp)

System agentowy opiera się na zapętlonym wzorcu interakcji:

- **Pierwsze wywołanie:** Cel użytkownika (czyli prompt użytkownika,) jest przekazywany do LLM.
- **Wywołanie narzędzia:** Jeśli model wykryje brakujące informacje lub niejednoznaczne instrukcje, wybiera narzędzie lub metodę wyszukiwania — na przykład zapytanie do wektorowej bazy danych (np. hybrydowe wyszukiwanie Azure AI Search w danych prywatnych) lub ustrukturyzowane zapytanie SQL — aby zebrać więcej kontekstu.
- **Ocena i udoskonalenie:** Po przeanalizowaniu zwróconych danych model decyduje, czy informacje są wystarczające. Jeśli nie, udoskonala zapytanie, próbuje użyć innego narzędzia lub zmienia podejście.
- **Powtarzanie aż do uzyskania satysfakcjonującego wyniku:** Cykl ten trwa, aż model uzna, że ma wystarczająco dużo jasnych informacji i dowodów, aby udzielić przemyślanej odpowiedzi końcowej.
- **Pamięć i stan:** Ponieważ system zachowuje stan i pamięć na kolejnych etapach, może przypominać sobie wcześniejsze próby i ich wyniki, unikając powtarzania pętli i podejmując bardziej świadome decyzje w miarę postępu.

Z czasem tworzy to wrażenie rozwijającego się zrozumienia, które pozwala modelowi realizować złożone zadania wieloetapowe bez konieczności ciągłego angażowania człowieka do interwencji lub modyfikowania promptu.

## Obsługa błędów i samokorekta

Autonomia Agentic RAG obejmuje również skuteczne mechanizmy samokorekty. Gdy system napotka przeszkodę — na przykład pobierze nieistotne dokumenty lub natrafi na nieprawidłowe zapytania — może:

- **Ponawiać próby i zapytania:** Zamiast zwracać odpowiedzi o niewielkiej wartości, model próbuje nowych strategii wyszukiwania, przepisuje zapytania do baz danych lub sprawdza alternatywne zbiory danych.
- **Korzystać z narzędzi diagnostycznych:** System może wywoływać dodatkowe funkcje zaprojektowane tak, aby pomóc w debugowaniu etapów rozumowania lub potwierdzić poprawność pobranych danych. Narzędzia takie jak Azure AI Tracing będą ważne dla zapewnienia skutecznej obserwowalności i monitorowania.
- **Korzystać z nadzoru człowieka:** W sytuacjach obarczonych wysokim ryzykiem lub przy wielokrotnie nieudanych próbach model może zasygnalizować niepewność i poprosić człowieka o wskazówki. Gdy człowiek przekaże korygującą informację zwrotną, model może uwzględnić tę naukę w przyszłości.

To iteracyjne i dynamiczne podejście pozwala modelowi stale się doskonalić, dzięki czemu nie jest on systemem działającym na zasadzie pojedynczej próby, lecz uczy się na błędach popełnionych w danej sesji.

![Mechanizm samokorekty](../../../translated_images/pl/self-correction.da87f3783b7f174b.webp)

## Granice autonomii

Pomimo autonomii w ramach wykonywanego zadania Agentic RAG nie jest odpowiednikiem sztucznej inteligencji ogólnej. Jego możliwości „agentowe” ograniczają się do narzędzi, źródeł danych i zasad udostępnionych przez twórców. Nie może tworzyć własnych narzędzi ani wychodzić poza ustalone granice domeny. Jego mocną stroną jest natomiast dynamiczna orkiestracja dostępnych zasobów.
Najważniejsze różnice w porównaniu z bardziej zaawansowanymi formami sztucznej inteligencji to:

1. **Autonomia ograniczona do domeny:** Systemy Agentic RAG koncentrują się na realizacji celów określonych przez użytkownika w znanej domenie i wykorzystują strategie, takie jak przepisywanie zapytań lub wybór narzędzi, aby poprawiać wyniki.
2. **Zależność od infrastruktury:** Możliwości systemu zależą od narzędzi i danych zintegrowanych przez twórców. Bez interwencji człowieka system nie może przekroczyć tych granic.
3. **Przestrzeganie zabezpieczeń:** Wytyczne etyczne, zasady zgodności z przepisami i polityki biznesowe pozostają bardzo ważne. Swoboda działania agenta jest zawsze ograniczona przez środki bezpieczeństwa i mechanizmy nadzoru (miejmy nadzieję?)

## Praktyczne zastosowania i korzyści

Agentic RAG sprawdza się szczególnie w sytuacjach wymagających iteracyjnego udoskonalania i precyzji:

1. **Środowiska, w których priorytetem jest poprawność:** W przypadku kontroli zgodności, analiz regulacyjnych lub badań prawnych model agentowy może wielokrotnie weryfikować fakty, konsultować wiele źródeł i przepisywać zapytania, aż uzyska dokładnie sprawdzoną odpowiedź.
2. **Złożone interakcje z bazami danych:** W przypadku danych ustrukturyzowanych, gdy zapytania często mogą kończyć się niepowodzeniem lub wymagać modyfikacji, system może samodzielnie udoskonalać je za pomocą Azure SQL lub Microsoft Fabric OneLake, zapewniając zgodność końcowego wyniku wyszukiwania z intencją użytkownika.
3. **Rozbudowane przepływy pracy:** Dłuższe sesje mogą ewoluować w miarę pojawiania się nowych informacji. Agentic RAG może stale uwzględniać nowe dane i zmieniać strategie, zdobywając coraz większą wiedzę o danym obszarze problemowym.

## Zarządzanie, przejrzystość i zaufanie

W miarę jak systemy te stają się coraz bardziej autonomiczne w rozumowaniu, kluczowe znaczenie mają zarządzanie i przejrzystość:

- **Objaśnialne rozumowanie:** Model może udostępnić ścieżkę audytu obejmującą wykonane zapytania, wykorzystane źródła i etapy rozumowania, które doprowadziły go do wniosku. Narzędzia takie jak Azure AI Content Safety i Azure AI Tracing / oraz GenAIOps mogą pomóc w zachowaniu przejrzystości i ograniczaniu ryzyka.
- **Kontrola stronniczości i zrównoważone wyszukiwanie:** Twórcy mogą dostrajać strategie wyszukiwania, aby uwzględniać zrównoważone, reprezentatywne źródła danych, a także regularnie kontrolować wyniki pod kątem stronniczości lub wypaczonych wzorców, korzystając z niestandardowych modeli dostępnych dla zaawansowanych zespołów data science używających Azure Machine Learning.
- **Nadzór człowieka i zgodność:** W przypadku zadań wrażliwych kontrola człowieka pozostaje niezbędna. Agentic RAG nie zastępuje ludzkiego osądu przy podejmowaniu decyzji o wysokiej stawce — wspomaga go, dostarczając dokładniej zweryfikowane możliwości.

Niezbędne są narzędzia zapewniające przejrzysty zapis działań. Bez nich debugowanie procesu wieloetapowego może być bardzo trudne. Zobacz poniższy przykład przebiegu agenta w Literal AI (firmie stojącej za Chainlit) :

![Przykład przebiegu agenta](../../../translated_images/pl/AgentRunExample.471a94bc40cbdc0c.webp)

## Podsumowanie

Agentic RAG stanowi naturalny etap rozwoju sposobu, w jaki systemy sztucznej inteligencji obsługują złożone zadania wymagające intensywnego przetwarzania danych. Dzięki zastosowaniu zapętlonego wzorca interakcji, autonomicznemu wybieraniu narzędzi i udoskonalaniu zapytań aż do uzyskania wysokiej jakości wyniku system wykracza poza statyczne wykonywanie promptów i staje się bardziej adaptacyjnym decydentem uwzględniającym kontekst. Choć jego możliwości nadal ograniczają infrastruktura określona przez człowieka i wytyczne etyczne, funkcje agentowe umożliwiają bogatsze, bardziej dynamiczne i ostatecznie użyteczniejsze interakcje ze sztuczną inteligencją zarówno dla przedsiębiorstw, jak i użytkowników końcowych.

### Masz więcej pytań o Agentic RAG?

Dołącz do [serwera Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) , aby poznać innych uczących się, wziąć udział w dyżurach konsultacyjnych i uzyskać odpowiedzi na pytania dotyczące agentów AI.

## Dodatkowe materiały

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Implementowanie generowania wspomaganego wyszukiwaniem (RAG) za pomocą Azure OpenAI Service: Dowiedz się, jak korzystać z własnych danych za pomocą Azure OpenAI Service. Ten moduł Microsoft Learn zawiera kompleksowy przewodnik po implementacji RAG</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Ocena i obserwowalność w Microsoft Foundry</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Czym jest Agentic RAG | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentic RAG: kompletny przewodnik po generowaniu wspomaganym wyszukiwaniem z użyciem agentów — wiadomości ze świata generowania RAG</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">Agentowy RAG: zwiększ możliwości swojego RAG dzięki reformulacji zapytań i samodzielnemu ich formułowaniu! Książka kucharska Hugging Face dotycząca otwartej sztucznej inteligencji</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Dodawanie warstw agentowych do RAG</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">Przyszłość asystentów wiedzy: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Jak tworzyć systemy agentowego RAG</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Skalowanie agentów AI za pomocą usługi Microsoft Foundry Agent Service</a>

### Artykuły naukowe

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: iteracyjne udoskonalanie z wykorzystaniem informacji zwrotnej od samego siebie</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: agenci językowi wykorzystujący werbalne uczenie ze wzmocnieniem</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: duże modele językowe potrafią korygować własne błędy dzięki krytycznej ocenie z użyciem narzędzi</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Agentic Retrieval-Augmented Generation: przegląd agentowego RAG</a>

## Testowanie dymne tego agenta (Opcjonalnie)

Gdy nauczysz się wdrażać agentów w [Lekcji 16](../16-deploying-scalable-agents/README.md), możesz przeprowadzić test dymny agenta z tej lekcji `TravelRAGAgent` — sprawdzając, czy jego odpowiedzi pozostają oparte na bazie wiedzy — za pomocą [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Zobacz [`tests/README.md`](../tests/README.md) aby dowiedzieć się, jak go uruchomić.

## Poprzednia lekcja

[Wzorzec projektowy użycia narzędzi](../04-tool-use/README.md)

## Następna lekcja

[Tworzenie godnych zaufania agentów AI](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->