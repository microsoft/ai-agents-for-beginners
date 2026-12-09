[![Agentic RAG](../../../translated_images/pl/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Kliknij powyższy obraz, aby obejrzeć film z tej lekcji)_

# Agentic RAG

Ta lekcja zawiera kompleksowy przegląd Agentic Retrieval-Augmented Generation (Agentic RAG) — nowego paradygmatu AI, w którym duże modele językowe (LLM) autonomicznie planują kolejne kroki, pobierając informacje ze źródeł zewnętrznych. W odróżnieniu od statycznych wzorców pobierania, a następnie odczytu, Agentic RAG obejmuje iteracyjne wywołania LLM, przeplatane wywołaniami narzędzi lub funkcji oraz ustrukturyzowanymi wynikami. System ocenia wyniki, dopracowuje zapytania, w razie potrzeby wywołuje dodatkowe narzędzia i kontynuuje ten cykl aż do uzyskania satysfakcjonującego rozwiązania.

## Wprowadzenie

W przypadku [notatnika Python](./code_samples/05-python-agent-framework.ipynb) wykonaj [konfigurację notatnika Foundry](../00-course-setup/README.md#verify-your-setup). Jego baza wiedzy znajduje się w pamięci: nie jest potrzebna usługa Azure AI Search, indeks ani klucz.

Ta lekcja obejmuje

- **Poznanie Agentic RAG:**  Dowiedz się o nowym paradygmacie AI, w którym duże modele językowe (LLM) autonomicznie planują kolejne kroki, pobierając informacje z zewnętrznych źródeł danych.
- **Zrozumienie iteracyjnego schematu twórca-kontroler:** Poznaj pętlę iteracyjnych wywołań LLM, przeplatanych wywołaniami narzędzi lub funkcji oraz ustrukturyzowanymi wynikami, zaprojektowaną z myślą o poprawie poprawności i obsłudze nieprawidłowo sformułowanych zapytań.
- **Poznanie praktycznych zastosowań:** Określ scenariusze, w których Agentic RAG sprawdza się najlepiej, takie jak środowiska, w których najważniejsza jest poprawność, złożone interakcje z bazami danych i rozbudowane przepływy pracy.

## Cele edukacyjne

Po ukończeniu tej lekcji dowiesz się, jak/zrozumiesz:

- **Poznanie Agentic RAG:** Dowiedz się o nowym paradygmacie AI, w którym duże modele językowe (LLM) autonomicznie planują kolejne kroki, pobierając informacje z zewnętrznych źródeł danych.
- **Iteracyjny schemat twórca-kontroler:** Poznaj koncepcję pętli iteracyjnych wywołań LLM, przeplatanych wywołaniami narzędzi lub funkcji oraz ustrukturyzowanymi wynikami, zaprojektowanej z myślą o poprawie poprawności i obsłudze nieprawidłowo sformułowanych zapytań.
- **Samodzielne prowadzenie procesu rozumowania:** Zrozum, na czym polega zdolność systemu do samodzielnego prowadzenia procesu rozumowania i podejmowania decyzji o sposobie rozwiązywania problemów bez polegania na z góry określonych ścieżkach.
- **Przepływ pracy:** Dowiedz się, jak model agentowy samodzielnie decyduje o pobraniu raportów dotyczących trendów rynkowych, zidentyfikowaniu danych o konkurencji, zestawieniu wewnętrznych wskaźników sprzedaży, syntezie ustaleń i ocenie strategii.
- **Pętle iteracyjne, integracja narzędzi i pamięć:** Dowiedz się, jak system korzysta z zapętlonego wzorca interakcji, zachowując stan i pamięć na kolejnych etapach, aby unikać powtarzających się pętli i podejmować świadome decyzje.
- **Obsługa trybów awarii i samokorekta:** Poznaj skuteczne mechanizmy samokorekty systemu, w tym iterowanie i ponowne wysyłanie zapytań, korzystanie z narzędzi diagnostycznych oraz poleganie na nadzorze człowieka.
- **Granice autonomii:** Poznaj ograniczenia Agentic RAG, koncentrując się na autonomii specyficznej dla danej dziedziny, zależności od infrastruktury i przestrzeganiu zabezpieczeń.
- **Praktyczne zastosowania i korzyści:** Określ scenariusze, w których Agentic RAG sprawdza się najlepiej, takie jak środowiska, w których najważniejsza jest poprawność, złożone interakcje z bazami danych i rozbudowane przepływy pracy.
- **Ład, przejrzystość i zaufanie:** Poznaj znaczenie ładu i przejrzystości, w tym wyjaśnialnego procesu rozumowania, kontroli uprzedzeń i nadzoru człowieka.

## Czym jest Agentic RAG?

Agentic Retrieval-Augmented Generation (Agentic RAG) to nowy paradygmat AI, w którym duże modele językowe (LLM) autonomicznie planują kolejne kroki, pobierając informacje ze źródeł zewnętrznych. W odróżnieniu od statycznych wzorców pobierania, a następnie odczytu, Agentic RAG obejmuje iteracyjne wywołania LLM, przeplatane wywołaniami narzędzi lub funkcji oraz ustrukturyzowanymi wynikami. System ocenia wyniki, dopracowuje zapytania, w razie potrzeby wywołuje dodatkowe narzędzia i kontynuuje ten cykl aż do uzyskania satysfakcjonującego rozwiązania. Ten iteracyjny schemat „twórca-kontroler” poprawia poprawność, obsługuje nieprawidłowo sformułowane zapytania i zapewnia wysoką jakość wyników.

System samodzielnie prowadzi proces rozumowania, przepisuje nieudane zapytania, wybiera inne metody wyszukiwania i integruje wiele narzędzi — takich jak wyszukiwanie wektorowe w Azure AI Search, bazy danych SQL czy niestandardowe interfejsy API — zanim sformułuje ostateczną odpowiedź. Cechą wyróżniającą system agentowy jest zdolność do samodzielnego prowadzenia procesu rozumowania. Tradycyjne implementacje RAG polegają na z góry określonych ścieżkach, ale system agentowy autonomicznie ustala kolejność kroków na podstawie jakości znalezionych informacji.

## Definicja Agentic Retrieval-Augmented Generation (Agentic RAG)

Agentic Retrieval-Augmented Generation (Agentic RAG) to nowy paradygmat rozwoju AI, w którym LLM nie tylko pobierają informacje z zewnętrznych źródeł danych, lecz także autonomicznie planują kolejne kroki. W odróżnieniu od statycznych wzorców pobierania, a następnie odczytu, lub starannie zaprogramowanych sekwencji promptów, Agentic RAG obejmuje pętlę iteracyjnych wywołań LLM, przeplatanych wywołaniami narzędzi lub funkcji oraz ustrukturyzowanymi wynikami. Na każdym etapie system ocenia uzyskane wyniki, decyduje, czy dopracować zapytania, w razie potrzeby wywołuje dodatkowe narzędzia i kontynuuje ten cykl aż do osiągnięcia satysfakcjonującego rozwiązania.

Ten iteracyjny schemat działania „twórca-kontroler” ma poprawiać poprawność, obsługiwać nieprawidłowo sformułowane zapytania do strukturalnych baz danych (np. NL2SQL) oraz zapewniać zrównoważone wyniki wysokiej jakości. Zamiast polegać wyłącznie na starannie zaprojektowanych łańcuchach promptów, system samodzielnie prowadzi proces rozumowania. Może przepisywać zapytania, które nie przynoszą rezultatów, wybierać inne metody wyszukiwania i integrować wiele narzędzi — takich jak wyszukiwanie wektorowe w Azure AI Search, bazy danych SQL czy niestandardowe interfejsy API — zanim sformułuje ostateczną odpowiedź. Eliminuje to potrzebę korzystania z nadmiernie złożonych platform orkiestracji. Zamiast tego stosunkowo prosta pętla „wywołanie LLM → użycie narzędzia → wywołanie LLM → …” może dawać zaawansowane i dobrze ugruntowane wyniki.

![Podstawowa pętla Agentic RAG](../../../translated_images/pl/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Samodzielne prowadzenie procesu rozumowania

Cechą wyróżniającą system „agentowy” jest jego zdolność do samodzielnego prowadzenia procesu rozumowania. Tradycyjne implementacje RAG często opierają się na ścieżce zdefiniowanej dla modelu z góry przez człowieka: łańcuchu rozumowania, który określa, co i kiedy należy pobrać.
Gdy jednak system jest rzeczywiście agentowy, samodzielnie decyduje, jak podejść do problemu. Nie tylko wykonuje skrypt, lecz autonomicznie ustala kolejność kroków na podstawie jakości znalezionych informacji.
Jeśli na przykład poprosimy go o przygotowanie strategii wprowadzenia produktu na rynek, nie będzie polegać wyłącznie na prompcie opisującym cały przepływ pracy związany z badaniem i podejmowaniem decyzji. Zamiast tego model agentowy samodzielnie decyduje, aby:

1. Pobrać aktualne raporty dotyczące trendów rynkowych, korzystając z Bing Web Grounding
2. Zidentyfikować istotne dane o konkurencji przy użyciu Azure AI Search.
3.	Zestawić historyczne wewnętrzne wskaźniki sprzedaży przy użyciu Azure SQL Database.
4. Zsyntetyzować ustalenia w spójną strategię koordynowaną za pośrednictwem Azure OpenAI Service.
5.	Ocenić strategię pod kątem luk lub niespójności, a w razie potrzeby zainicjować kolejną rundę wyszukiwania.
Wszystkie te kroki — dopracowywanie zapytań, wybieranie źródeł i iterowanie aż do momentu, gdy odpowiedź będzie „zadowalająca” — są decyzjami modelu, a nie działaniami zaprogramowanymi z góry przez człowieka.

## Pętle iteracyjne, integracja narzędzi i pamięć

![Architektura integracji narzędzi](../../../translated_images/pl/tool-integration.0f569710b5c17c10.webp)

System agentowy opiera się na zapętlonym wzorcu interakcji:

- **Wywołanie początkowe:** Cel użytkownika (czyli prompt użytkownika) jest przekazywany do LLM.
- **Wywołanie narzędzia:** Jeśli model wykryje brakujące informacje lub niejednoznaczne instrukcje, wybiera narzędzie lub metodę wyszukiwania — na przykład zapytanie do wektorowej bazy danych (np. wyszukiwanie hybrydowe Azure AI Search w danych prywatnych) albo ustrukturyzowane zapytanie SQL — aby zebrać więcej kontekstu.
- **Ocena i dopracowanie:** Po przeanalizowaniu zwróconych danych model decyduje, czy informacje są wystarczające. Jeśli nie, dopracowuje zapytanie, wypróbowuje inne narzędzie lub zmienia swoje podejście.
- **Powtarzanie aż do uzyskania satysfakcjonującego wyniku:** Cykl trwa do momentu, gdy model uzna, że ma wystarczającą jasność i dowody, by udzielić ostatecznej, dobrze uzasadnionej odpowiedzi.
- **Pamięć i stan:** Ponieważ system zachowuje stan i pamięć na kolejnych etapach, może przywoływać wcześniejsze próby i ich wyniki, unikać powtarzających się pętli oraz podejmować bardziej świadome decyzje w miarę postępów.

Z czasem tworzy to poczucie rozwijającego się zrozumienia i umożliwia modelowi realizowanie złożonych zadań wieloetapowych bez konieczności ciągłej interwencji człowieka lub zmieniania promptu.

## Obsługa trybów awarii i samokorekta

Autonomia Agentic RAG obejmuje również skuteczne mechanizmy samokorekty. Gdy system napotyka ślepą uliczkę — na przykład pobiera nieistotne dokumenty lub natrafia na nieprawidłowo sformułowane zapytania — może:

- **Iterować i ponownie wyszukiwać:** Zamiast zwracać odpowiedzi o niewielkiej wartości, model próbuje nowych strategii wyszukiwania, przepisuje zapytania do baz danych lub sprawdza alternatywne zbiory danych.
- **Korzystać z narzędzi diagnostycznych:** System może wywołać dodatkowe funkcje zaprojektowane tak, by pomóc mu debugować kolejne etapy rozumowania lub potwierdzić poprawność pobranych danych. Narzędzia takie jak Azure AI Tracing będą ważne dla zapewnienia skutecznej obserwowalności i monitorowania.
- **Odwoływać się do nadzoru człowieka:** W przypadku sytuacji o dużym znaczeniu lub powtarzających się niepowodzeń model może zasygnalizować niepewność i poprosić o wskazówki człowieka. Gdy człowiek przekaże informację zwrotną korygującą, model może uwzględnić tę naukę w przyszłości.

To iteracyjne i dynamiczne podejście pozwala modelowi nieustannie się doskonalić, dzięki czemu nie jest on systemem działającym na zasadzie jednej próby, lecz uczy się na własnych błędach w trakcie danej sesji.

![Mechanizm samokorekty](../../../translated_images/pl/self-correction.da87f3783b7f174b.webp)

## Granice autonomii

Mimo autonomii w ramach danego zadania Agentic RAG nie jest odpowiednikiem sztucznej inteligencji ogólnej. Jego możliwości „agentowe” ograniczają się do narzędzi, źródeł danych i zasad udostępnionych przez programistów. Nie może tworzyć własnych narzędzi ani wykraczać poza ustalone granice dziedziny. Zamiast tego doskonale radzi sobie z dynamiczną orkiestracją dostępnych zasobów.
Najważniejsze różnice w porównaniu z bardziej zaawansowanymi formami AI to:

1. **Autonomia specyficzna dla danej dziedziny:** Systemy Agentic RAG skupiają się na osiąganiu celów określonych przez użytkownika w obrębie znanej dziedziny, stosując strategie takie jak przepisywanie zapytań czy wybór narzędzi, aby poprawiać wyniki.
2. **Zależność od infrastruktury:** Możliwości systemu zależą od narzędzi i danych zintegrowanych przez programistów. Bez interwencji człowieka nie może on wyjść poza te granice.
3. **Przestrzeganie zabezpieczeń:** Wytyczne etyczne, zasady zgodności i polityki biznesowe pozostają bardzo ważne. Swoboda agenta jest zawsze ograniczona środkami bezpieczeństwa i mechanizmami nadzoru (miejmy nadzieję?)

## Praktyczne zastosowania i korzyści

Agentic RAG sprawdza się najlepiej w scenariuszach wymagających iteracyjnego dopracowywania i precyzji:

1. **Środowiska, w których najważniejsza jest poprawność:** Podczas kontroli zgodności, analiz regulacyjnych czy badań prawnych model agentowy może wielokrotnie weryfikować fakty, konsultować wiele źródeł i przepisywać zapytania aż do uzyskania dokładnie zweryfikowanej odpowiedzi.
2. **Złożone interakcje z bazami danych:** W przypadku danych strukturalnych, gdy zapytania często mogą kończyć się niepowodzeniem lub wymagać zmian, system może autonomicznie dopracowywać zapytania przy użyciu Azure SQL lub Microsoft Fabric OneLake, zapewniając zgodność końcowych wyników wyszukiwania z intencją użytkownika.
3. **Rozbudowane przepływy pracy:** Dłuższe sesje mogą ewoluować w miarę pojawiania się nowych informacji. Agentic RAG może stale uwzględniać nowe dane i zmieniać strategie w miarę poznawania kolejnych aspektów danego problemu.

## Ład, przejrzystość i zaufanie

W miarę jak systemy te zyskują większą autonomię w procesie rozumowania, kluczowe znaczenie mają ład i przejrzystość:

- **Wyjaśnialny proces rozumowania:** Model może przedstawić ścieżkę audytu obejmującą wysłane zapytania, sprawdzone źródła i kroki rozumowania prowadzące do wniosku. Narzędzia takie jak Azure AI Content Safety i Azure AI Tracing / GenAIOps mogą pomóc zachować przejrzystość i ograniczyć ryzyko.
- **Kontrola uprzedzeń i zrównoważone wyszukiwanie:** Programiści mogą dostrajać strategie wyszukiwania, aby uwzględniały zrównoważone, reprezentatywne źródła danych, a także regularnie audytować wyniki w celu wykrywania uprzedzeń lub zniekształconych wzorców, wykorzystując niestandardowe modele stosowane przez zaawansowane organizacje zajmujące się analizą danych za pomocą Azure Machine Learning.
- **Nadzór człowieka i zgodność:** W przypadku wrażliwych zadań weryfikacja przez człowieka pozostaje niezbędna. Agentic RAG nie zastępuje ludzkiego osądu przy decyzjach o dużym znaczeniu — wspiera go, dostarczając dokładniej zweryfikowane możliwości.

Niezbędne są narzędzia zapewniające przejrzysty zapis działań. Bez nich debugowanie wieloetapowego procesu może być bardzo trudne. Poniżej przedstawiono przykład przebiegu agenta w Literal AI (firmie stojącej za Chainlit):

![Przykład przebiegu agenta](../../../translated_images/pl/AgentRunExample.471a94bc40cbdc0c.webp)

## Podsumowanie

Agentic RAG stanowi naturalną ewolucję sposobu, w jaki systemy AI radzą sobie ze złożonymi zadaniami wymagającymi intensywnego przetwarzania danych. Dzięki zapętlonemu wzorcowi interakcji, autonomicznemu wyborowi narzędzi i dopracowywaniu zapytań aż do uzyskania wyników wysokiej jakości system wykracza poza statyczne wykonywanie promptów i staje się bardziej adaptacyjnym decydentem uwzględniającym kontekst. Choć jego możliwości nadal ograniczają infrastruktura i wytyczne etyczne określone przez człowieka, zdolności agentowe umożliwiają bogatsze, bardziej dynamiczne i ostatecznie bardziej przydatne interakcje z AI — zarówno dla przedsiębiorstw, jak i użytkowników końcowych.

### Masz więcej pytań na temat Agentic RAG?

Dołącz do [Discorda Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D), aby poznać innych uczących się, wziąć udział w konsultacjach i uzyskać odpowiedzi na pytania dotyczące agentów AI.

## Dodatkowe zasoby

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Implementowanie generowania wspomaganego wyszukiwaniem (RAG) za pomocą Azure OpenAI Service: dowiedz się, jak używać własnych danych w Azure OpenAI Service. Ten moduł Microsoft Learn zawiera kompleksowy przewodnik po implementowaniu RAG</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Ocena i obserwowalność w Microsoft Foundry</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Czym jest Agentic RAG | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentic RAG: kompletny przewodnik po generowaniu wspomaganemu wyszukiwaniem opartemu na agentach – aktualności ze świata generowania RAG</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">Agentic RAG: turboładuj swój RAG dzięki reformulacji zapytań i samodzielnemu wyszukiwaniu! Otwarty podręcznik kucharski AI Hugging Face</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Dodawanie warstw agentowych do RAG</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">Przyszłość asystentów wiedzy: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Jak budować agentowe systemy RAG</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Skalowanie agentów AI za pomocą usługi Agent Service w Microsoft Foundry</a>

### Artykuły naukowe

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: iteracyjne doskonalenie z wykorzystaniem samooceny</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: agenci językowi z werbalnym uczeniem ze wzmocnieniem</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: duże modele językowe potrafią samodzielnie korygować błędy dzięki krytyce interaktywnej z narzędziami</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Agentic Retrieval-Augmented Generation: przegląd agentowego RAG</a>

## Testowanie dymne tego agenta (opcjonalnie)

Gdy nauczysz się wdrażać agentów w [Lekcji 16](../16-deploying-scalable-agents/README.md), możesz przeprowadzić test dymny dla `TravelRAGAgent` z tej lekcji — sprawdzając, czy jego odpowiedzi pozostają oparte na bazie wiedzy — za pomocą [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Zobacz [`tests/README.md`](../tests/README.md), aby dowiedzieć się, jak go uruchomić.

## Poprzednia lekcja

[Wzorzec projektowy użycia narzędzi](../04-tool-use/README.md)

## Następna lekcja

[Budowanie godnych zaufania agentów AI](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->