[![Projektowanie systemów wieloagentowych](../../../translated_images/pl/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Kliknij powyższy obraz, aby obejrzeć nagranie tej lekcji)_

# Wzorce projektowe systemów wieloagentowych

Gdy tylko zaczniesz pracować nad projektem obejmującym wielu agentów, musisz rozważyć wzorzec projektowy systemu wieloagentowego. Może jednak nie być od razu jasne, kiedy przejść na system wieloagentowy i jakie są jego zalety.

## Wprowadzenie

[Notatnik dotyczący systemów wieloagentowych](./code_samples/08-python-agent-framework.ipynb) używa jednego wdrożenia Foundry dla wszystkich agentów. Wykonaj [konfigurację kursu](../00-course-setup/README.md#verify-your-setup); ten notatnik nie wymaga połączenia z Bing.

W tej lekcji odpowiemy na następujące pytania:

- W jakich scenariuszach można stosować systemy wieloagentowe?
- Jakie są zalety korzystania z wielu agentów w porównaniu z jednym agentem wykonującym wiele zadań?
- Jakie są podstawowe elementy implementacji wzorca projektowego systemu wieloagentowego?
- Jak możemy obserwować interakcje między wieloma agentami?

## Cele nauki

Po tej lekcji będziesz umieć:

- Rozpoznawać scenariusze, w których można stosować systemy wieloagentowe
- Rozpoznawać zalety korzystania z wielu agentów w porównaniu z jednym agentem.
- Rozumieć podstawowe elementy implementacji wzorca projektowego systemu wieloagentowego.

Jaki jest szerszy kontekst?

*Systemy wieloagentowe to wzorzec projektowy, który umożliwia wielu agentom wspólną pracę nad osiągnięciem wspólnego celu*.

Ten wzorzec jest szeroko stosowany w różnych dziedzinach, w tym w robotyce, systemach autonomicznych i przetwarzaniu rozproszonym.

## Scenariusze zastosowania systemów wieloagentowych

W jakich scenariuszach warto stosować wiele agentów? Odpowiedź brzmi: jest wiele sytuacji, w których użycie wielu agentów przynosi korzyści, zwłaszcza w następujących przypadkach:

- **Duże obciążenia**: Duże obciążenia można podzielić na mniejsze zadania i przypisać je różnym agentom, co pozwala na równoległe przetwarzanie i szybsze ukończenie pracy. Przykładem może być zadanie przetwarzania dużej ilości danych.
- **Złożone zadania**: Złożone zadania, podobnie jak duże obciążenia, można podzielić na mniejsze podzadania i przypisać różnym agentom, z których każdy specjalizuje się w określonym aspekcie zadania. Dobrym przykładem są pojazdy autonomiczne, w których różni agenci zarządzają nawigacją, wykrywaniem przeszkód i komunikacją z innymi pojazdami.
- **Różnorodna wiedza specjalistyczna**: Różni agenci mogą dysponować różnorodną wiedzą specjalistyczną, dzięki czemu skuteczniej niż pojedynczy agent obsługują różne aspekty zadania. Dobrym przykładem jest opieka zdrowotna, w której agenci mogą zarządzać diagnostyką, planami leczenia i monitorowaniem pacjentów.

## Zalety korzystania z wielu agentów zamiast jednego

System z jednym agentem może dobrze sprawdzać się w przypadku prostych zadań, ale przy bardziej złożonych zadaniach korzystanie z wielu agentów ma kilka zalet:

- **Specjalizacja**: Każdy agent może specjalizować się w określonym zadaniu. Brak specjalizacji pojedynczego agenta oznacza, że jest on w stanie zrobić wszystko, ale może nie wiedzieć, co zrobić w obliczu złożonego zadania. Może na przykład podjąć się zadania, do którego nie jest najlepiej przygotowany.
- **Skalowalność**: Łatwiej skalować systemy przez dodanie kolejnych agentów niż przez przeciążanie jednego agenta.
- **Odporność na awarie**: Jeśli jeden agent ulegnie awarii, pozostali mogą nadal działać, zapewniając niezawodność systemu.

Rozważmy przykład: zarezerwujmy podróż dla użytkownika. System z jednym agentem musiałby obsłużyć wszystkie aspekty procesu rezerwacji podróży — od wyszukania lotów po rezerwację hoteli i samochodów na wynajem. Aby to osiągnąć, agent musiałby mieć narzędzia do obsługi wszystkich tych zadań. Mogłoby to doprowadzić do powstania złożonego, monolitycznego systemu, który trudno utrzymywać i skalować. Z kolei system wieloagentowy mógłby mieć różnych agentów wyspecjalizowanych w wyszukiwaniu lotów, rezerwacji hoteli i wynajmie samochodów. Dzięki temu system byłby bardziej modułowy, łatwiejszy w utrzymaniu i skalowalny.

Porównajmy to z biurem podróży prowadzonym przez rodzinę z biurem podróży działającym na zasadzie franczyzy. W rodzinnym biurze podróży jeden agent obsługiwałby wszystkie aspekty procesu rezerwacji podróży, natomiast w biurze franczyzowym różni agenci zajmowaliby się poszczególnymi aspektami tego procesu.

## Podstawowe elementy implementacji wzorca projektowego systemu wieloagentowego

Zanim zaimplementujesz wzorzec projektowy systemu wieloagentowego, musisz poznać jego podstawowe elementy.

Przyjrzyjmy się ponownie przykładowi rezerwacji podróży dla użytkownika, aby lepiej to zobrazować. W tym przypadku podstawowe elementy obejmowałyby:

- **Komunikacja między agentami**: Agenci wyszukujący loty, rezerwujący hotele i wynajmujący samochody muszą się komunikować i udostępniać informacje o preferencjach oraz ograniczeniach użytkownika. Musisz określić protokoły i metody tej komunikacji. W praktyce oznacza to, że agent wyszukujący loty musi komunikować się z agentem rezerwującym hotele, aby upewnić się, że hotel zostanie zarezerwowany na te same daty co lot. Agenci muszą więc udostępniać informacje o datach podróży użytkownika, co oznacza, że musisz zdecydować, *które agenty udostępniają informacje i w jaki sposób to robią*.
- **Mechanizmy koordynacji**: Agenci muszą koordynować swoje działania, aby spełnić preferencje i ograniczenia użytkownika. Użytkownik może na przykład preferować hotel w pobliżu lotniska, a ograniczeniem może być dostępność samochodów na wynajem wyłącznie na lotnisku. Oznacza to, że agent rezerwujący hotel musi koordynować działania z agentem wynajmującym samochody, aby spełnić preferencje i ograniczenia użytkownika. Musisz więc zdecydować, *w jaki sposób agenci będą koordynować swoje działania*.
- **Architektura agentów**: Agenci muszą mieć wewnętrzną strukturę umożliwiającą podejmowanie decyzji i uczenie się na podstawie interakcji z użytkownikiem. Oznacza to, że agent wyszukujący loty musi mieć wewnętrzną strukturę pozwalającą mu decydować, które loty polecić użytkownikowi. Musisz więc zdecydować, *w jaki sposób agenci będą podejmować decyzje i uczyć się na podstawie interakcji z użytkownikiem*. Przykładem uczenia się i doskonalenia agenta może być wykorzystanie przez agenta wyszukującego loty modelu uczenia maszynowego do polecania użytkownikowi lotów na podstawie jego wcześniejszych preferencji.
- **Widoczność interakcji między agentami**: Musisz mieć wgląd w to, jak poszczególni agenci wchodzą ze sobą w interakcje. Potrzebujesz więc narzędzi i technik do śledzenia aktywności i interakcji agentów. Mogą to być narzędzia do rejestrowania i monitorowania, narzędzia wizualizacyjne oraz metryki wydajności.
- **Wzorce systemów wieloagentowych**: Istnieją różne wzorce implementacji systemów wieloagentowych, takie jak architektura scentralizowana, zdecentralizowana i hybrydowa. Musisz wybrać wzorzec najlepiej dopasowany do swojego przypadku użycia.
- **Udział człowieka w pętli**: W większości przypadków człowiek będzie uczestniczył w procesie i musisz poinstruować agentów, kiedy mają poprosić o jego interwencję. Może to na przykład nastąpić, gdy użytkownik poprosi o konkretny hotel lub lot, którego agenci nie polecili, albo gdy agenci będą potrzebować potwierdzenia przed zarezerwowaniem lotu lub hotelu.

## Widoczność interakcji między agentami

Ważne jest, aby mieć wgląd w to, jak poszczególni agenci wchodzą ze sobą w interakcje. Taka widoczność ma kluczowe znaczenie dla debugowania, optymalizacji i zapewnienia skutecznego działania całego systemu. Aby ją uzyskać, potrzebujesz narzędzi i technik do śledzenia aktywności i interakcji agentów. Mogą to być narzędzia do rejestrowania i monitorowania, narzędzia wizualizacyjne oraz metryki wydajności.

Na przykład w przypadku rezerwacji podróży dla użytkownika możesz mieć pulpit nawigacyjny pokazujący stan każdego agenta, preferencje i ograniczenia użytkownika oraz interakcje między agentami. Pulpit mógłby wyświetlać daty podróży użytkownika, loty polecane przez agenta lotów, hotele polecane przez agenta hoteli oraz samochody polecane przez agenta wynajmu samochodów. Zapewniłoby to jasny obraz interakcji między agentami i tego, czy preferencje oraz ograniczenia użytkownika są spełniane.

Przyjrzyjmy się bliżej każdemu z tych aspektów.

- **Narzędzia do rejestrowania i monitorowania**: Warto rejestrować każde działanie podjęte przez agenta. Wpis w dzienniku może zawierać informacje o agencie, który podjął działanie, o samym działaniu, czasie jego podjęcia i jego wyniku. Informacje te można następnie wykorzystać do debugowania, optymalizacji i nie tylko.

- **Narzędzia wizualizacyjne**: Narzędzia wizualizacyjne mogą pomóc w bardziej intuicyjnym przedstawieniu interakcji między agentami. Możesz na przykład utworzyć graf pokazujący przepływ informacji między agentami. Może on pomóc w identyfikowaniu wąskich gardeł, nieefektywności i innych problemów w systemie.

- **Metryki wydajności**: Metryki wydajności mogą pomóc w śledzeniu skuteczności systemu wieloagentowego. Możesz na przykład śledzić czas potrzebny na wykonanie zadania, liczbę zadań wykonanych w jednostce czasu oraz trafność rekomendacji agentów. Informacje te mogą pomóc w identyfikowaniu obszarów wymagających poprawy i optymalizacji systemu.

## Wzorce systemów wieloagentowych

Przyjrzyjmy się konkretnym wzorcom, których możemy użyć do tworzenia aplikacji wieloagentowych. Oto kilka interesujących wzorców, które warto rozważyć:

### Czat grupowy

Ten wzorzec jest przydatny, gdy chcesz utworzyć aplikację czatu grupowego, w której wielu agentów może komunikować się ze sobą. Typowe zastosowania tego wzorca obejmują współpracę zespołową, obsługę klienta i sieci społecznościowe.

W tym wzorcu każdy agent reprezentuje użytkownika czatu grupowego, a wiadomości są wymieniane między agentami za pomocą protokołu komunikacyjnego. Agenci mogą wysyłać wiadomości na czat grupowy, odbierać wiadomości z czatu grupowego i odpowiadać na wiadomości od innych agentów.

Ten wzorzec można zaimplementować za pomocą architektury scentralizowanej, w której wszystkie wiadomości są przekazywane przez serwer centralny, lub architektury zdecentralizowanej, w której wiadomości są wymieniane bezpośrednio.

![Czat grupowy](../../../translated_images/pl/multi-agent-group-chat.ec10f4cde556babd.webp)

### Przekazywanie zadań

Ten wzorzec jest przydatny, gdy chcesz utworzyć aplikację, w której wielu agentów może przekazywać sobie zadania.

Typowe zastosowania tego wzorca obejmują obsługę klienta, zarządzanie zadaniami i automatyzację przepływu pracy.

W tym wzorcu każdy agent reprezentuje zadanie lub etap przepływu pracy, a agenci mogą przekazywać zadania innym agentom na podstawie wcześniej zdefiniowanych reguł.

![Przekazywanie zadań](../../../translated_images/pl/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Filtrowanie kolaboracyjne

Ten wzorzec jest przydatny, gdy chcesz utworzyć aplikację, w której wielu agentów może współpracować przy formułowaniu rekomendacji dla użytkowników.

Współpraca wielu agentów jest przydatna, ponieważ każdy z nich może mieć inną wiedzę specjalistyczną i wnosić odmienny wkład w proces rekomendacji.

Rozważmy przykład użytkownika, który chce otrzymać rekomendację dotyczącą najlepszych akcji do kupienia na giełdzie.

- **Ekspert branżowy**:. Jeden agent może być ekspertem w określonej branży.
- **Analiza techniczna**: Inny agent może być ekspertem w analizie technicznej.
- **Analiza fundamentalna**: kolejny agent może być ekspertem w analizie fundamentalnej. Współpracując, agenci mogą przygotować dla użytkownika bardziej kompleksową rekomendację.

![Rekomendacja](../../../translated_images/pl/multi-agent-filtering.d959cb129dc9f608.webp)

## Scenariusz: Proces zwrotu pieniędzy

Rozważmy scenariusz, w którym klient chce uzyskać zwrot pieniędzy za produkt. W proces ten może być zaangażowanych kilku agentów, ale podzielmy ich na agentów przeznaczonych specjalnie do tego procesu oraz agentów ogólnego zastosowania, których można używać w innych procesach.

**Agenci przeznaczeni do procesu zwrotu pieniędzy**:

Poniżej przedstawiono przykładowych agentów, którzy mogą być zaangażowani w proces zwrotu pieniędzy:

- **Agent klienta**: Ten agent reprezentuje klienta i odpowiada za rozpoczęcie procesu zwrotu pieniędzy.
- **Agent sprzedawcy**: Ten agent reprezentuje sprzedawcę i odpowiada za przetworzenie zwrotu pieniędzy.
- **Agent płatności**: Ten agent reprezentuje proces płatności i odpowiada za zwrot środków klientowi.
- **Agent ds. rozwiązywania problemów**: Ten agent reprezentuje proces rozwiązywania problemów i odpowiada za rozwiązywanie kwestii pojawiających się podczas procesu zwrotu pieniędzy.
- **Agent ds. zgodności**: Ten agent reprezentuje proces zapewniania zgodności i odpowiada za dopilnowanie, aby proces zwrotu pieniędzy był zgodny z przepisami i zasadami.

**Agenci ogólnego zastosowania**:

Z tych agentów mogą korzystać inne obszary Twojej firmy.

- **Agent ds. wysyłki**: Ten agent reprezentuje proces wysyłki i odpowiada za odesłanie produktu do sprzedawcy. Można go używać zarówno w procesie zwrotu pieniędzy, jak i do ogólnej wysyłki produktu, na przykład po jego zakupie.
- **Agent ds. opinii**: Ten agent reprezentuje proces zbierania opinii i odpowiada za gromadzenie informacji zwrotnych od klienta. Opinie można zbierać w dowolnym momencie, nie tylko podczas procesu zwrotu pieniędzy.
- **Agent ds. eskalacji**: Ten agent reprezentuje proces eskalacji i odpowiada za przekazywanie problemów do zespołu wsparcia wyższego poziomu. Tego typu agenta można użyć w każdym procesie, w którym trzeba eskalować problem.
- **Agent ds. powiadomień**: Ten agent reprezentuje proces powiadamiania i odpowiada za wysyłanie klientowi powiadomień na różnych etapach procesu zwrotu pieniędzy.
- **Agent ds. analityki**: Ten agent reprezentuje proces analityczny i odpowiada za analizowanie danych związanych z procesem zwrotu pieniędzy.
- **Agent ds. audytu**: Ten agent reprezentuje proces audytu i odpowiada za kontrolę procesu zwrotu pieniędzy, aby upewnić się, że jest on prawidłowo realizowany.
- **Agent ds. raportowania**: Ten agent reprezentuje proces raportowania i odpowiada za generowanie raportów dotyczących procesu zwrotu pieniędzy.
- **Agent ds. wiedzy**: Ten agent reprezentuje proces zarządzania wiedzą i odpowiada za utrzymywanie bazy wiedzy zawierającej informacje związane z procesem zwrotu pieniędzy. Agent ten może dysponować wiedzą zarówno na temat zwrotów, jak i innych obszarów działalności firmy.
- **Agent ds. bezpieczeństwa**: Ten agent reprezentuje proces zapewniania bezpieczeństwa i odpowiada za ochronę procesu zwrotu pieniędzy.
- **Agent ds. jakości**: Ten agent reprezentuje proces zapewniania jakości i odpowiada za dbanie o jakość procesu zwrotu pieniędzy.

Powyżej wymieniono całkiem sporo agentów — zarówno tych przeznaczonych do procesu zwrotu pieniędzy, jak i agentów ogólnego zastosowania, których można używać w innych obszarach działalności firmy. Mamy nadzieję, że pomoże Ci to zdecydować, których agentów użyć w systemie wieloagentowym.

## Zadanie

Zaprojektuj system wieloagentowy na potrzeby procesu obsługi klienta. Określ, którzy agenci biorą udział w tym procesie, jakie pełnią role i obowiązki oraz jak współdziałają ze sobą. Weź pod uwagę zarówno agentów przeznaczonych do obsługi klienta, jak i agentów ogólnego zastosowania, których można używać w innych obszarach działalności.

> Zastanów się, zanim przeczytasz poniższe rozwiązanie — może się okazać, że potrzebujesz więcej agentów, niż sądzisz.

> WSKAZÓWKA: Pomyśl o różnych etapach procesu obsługi klienta i uwzględnij również agentów potrzebnych w każdym systemie.

## Rozwiązanie

[Rozwiązanie](./solution/solution.md)

## Sprawdź swoją wiedzę

### Pytanie 1

Który scenariusz najlepiej nadaje się do zastosowania systemu wieloagentowego?

- [ ] A1: Bot pomocy technicznej odpowiada na często zadawane pytania, korzystając z jednej bazy wiedzy i niewielkiego zestawu narzędzi.
- [ ] A2: Proces zwrotu pieniędzy wymaga odrębnych ról związanych z wykrywaniem oszustw, płatnościami i zgodnością z przepisami. Każda z nich ma własne narzędzia, a ich wyniki trzeba skoordynować.
- [ ] A3: Ta sama prosta prośba o klasyfikację pojawia się tysiące razy na godzinę.

### Pytanie 2

Kiedy pojedynczy agent jest zazwyczaj lepszym wyborem?

- [ ] A1: Zadanie można wykonać, korzystając z jednego zestawu instrukcji i narzędzi, bez przekazywania go specjalistom.
- [ ] A2: Agent ma dostęp do więcej niż jednego narzędzia.
- [ ] A3: Proces wymaga odrębnych ról z różnymi uprawnieniami i niezależnymi ścieżkami audytu.

[Rozwiązanie quizu](./solution/solution-quiz.md)

## Podsumowanie

W tej lekcji omówiliśmy wzorzec projektowy systemu wieloagentowego, w tym scenariusze, w których można go zastosować, zalety korzystania z wielu agentów zamiast jednego, podstawowe elementy implementacji tego wzorca oraz sposoby uzyskiwania wglądu w interakcje między agentami.

### Masz więcej pytań o wzorzec projektowy systemu wieloagentowego?

Dołącz do [serwera Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D), aby poznać innych uczestników, wziąć udział w konsultacjach i uzyskać odpowiedzi na pytania dotyczące agentów AI.

## Dodatkowe zasoby

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Dokumentacja Microsoft Agent Framework</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Wzorce projektowe systemów agentowych</a>


## Poprzednia lekcja

[Projektowanie planowania](../07-planning-design/README.md)

## Następna lekcja

[Metapoznanie w agentach AI](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->