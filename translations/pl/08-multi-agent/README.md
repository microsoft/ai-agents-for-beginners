[![Projektowanie systemów wieloagentowych](../../../translated_images/pl/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Kliknij powyższy obraz, aby obejrzeć film z tej lekcji)_

# Wzorce projektowe dla systemów wieloagentowych

Gdy tylko zaczniesz pracować nad projektem obejmującym wielu agentów, trzeba będzie rozważyć wzorzec projektowy dla systemów wieloagentowych. Może jednak nie być od razu jasne, kiedy przejść na system wieloagentowy i jakie są jego zalety.

## Wprowadzenie

W [notatniku wieloagentowym](./code_samples/08-python-agent-framework.ipynb) wykorzystano jedno wdrożenie Foundry dla wszystkich agentów. Wykonaj [konfigurację kursu](../00-course-setup/README.md#verify-your-setup); w tym notatniku nie jest potrzebne połączenie z Bingiem.

W tej lekcji spróbujemy odpowiedzieć na następujące pytania:

- W jakich sytuacjach zastosowanie wielu agentów ma sens?
- Jakie są zalety korzystania z wielu agentów zamiast jednego agenta wykonującego wiele zadań?
- Jakie są podstawowe elementy implementacji wzorca projektowego dla systemów wieloagentowych?
- Jak uzyskać wgląd w interakcje między wieloma agentami?

## Cele edukacyjne

Po tej lekcji będziesz umieć:

- rozpoznawać sytuacje, w których zastosowanie wielu agentów ma sens
- wskazywać zalety korzystania z wielu agentów zamiast jednego agenta
- rozumieć podstawowe elementy implementacji wzorca projektowego dla systemów wieloagentowych

Jaki jest szerszy kontekst?

*Systemy wieloagentowe to wzorzec projektowy, który pozwala wielu agentom współpracować w celu osiągnięcia wspólnego celu*.

Ten wzorzec jest powszechnie stosowany w różnych dziedzinach, między innymi w robotyce, systemach autonomicznych i przetwarzaniu rozproszonym.

## Sytuacje, w których warto zastosować wielu agentów

W jakich sytuacjach warto korzystać z wielu agentów? Istnieje wiele przypadków, w których jest to korzystne, szczególnie gdy:

- **Duże obciążenie pracą**: Duże obciążenie pracą można podzielić na mniejsze zadania i przydzielić je różnym agentom, co umożliwia przetwarzanie równoległe i szybsze ukończenie pracy. Przykładem może być duże zadanie przetwarzania danych.
- **Złożone zadania**: Podobnie jak w przypadku dużego obciążenia pracą, złożone zadania można podzielić na mniejsze podzadania i przydzielić je różnym agentom, z których każdy specjalizuje się w określonym aspekcie zadania. Dobrym przykładem są pojazdy autonomiczne, w których różni agenci zarządzają nawigacją, wykrywaniem przeszkód i komunikacją z innymi pojazdami.
- **Różnorodna wiedza specjalistyczna**: Różni agenci mogą mieć różną wiedzę specjalistyczną, dzięki czemu skuteczniej niż pojedynczy agent zajmują się poszczególnymi aspektami zadania. Dobrym przykładem jest opieka zdrowotna, w której agenci mogą zajmować się diagnostyką, planami leczenia i monitorowaniem pacjentów.

## Zalety korzystania z wielu agentów zamiast jednego

System z jednym agentem może dobrze sprawdzać się przy prostych zadaniach, ale w przypadku zadań bardziej złożonych korzystanie z wielu agentów ma kilka zalet:

- **Specjalizacja**: Każdy agent może specjalizować się w konkretnym zadaniu. Brak specjalizacji pojedynczego agenta oznacza, że może on wykonywać wszystko, ale w obliczu złożonego zadania może nie wiedzieć, co robić. Może na przykład zająć się zadaniem, do którego nie jest najlepiej przygotowany.
- **Skalowalność**: Łatwiej skalować system, dodając kolejnych agentów, niż przeciążając jednego agenta.
- **Odporność na awarie**: Jeśli jeden agent przestanie działać, pozostałe mogą nadal funkcjonować, zapewniając niezawodność systemu.

Rozważmy przykład rezerwacji podróży dla użytkownika. System z jednym agentem musiałby obsłużyć wszystkie etapy rezerwacji — od wyszukiwania lotów po rezerwowanie hoteli i samochodów. Aby to osiągnąć, pojedynczy agent musiałby mieć narzędzia do obsługi wszystkich tych zadań. Mogłoby to doprowadzić do powstania złożonego, monolitycznego systemu, który trudno utrzymywać i skalować. Z kolei w systemie wieloagentowym różni agenci mogliby specjalizować się w wyszukiwaniu lotów, rezerwowaniu hoteli i samochodów. Dzięki temu system byłby bardziej modułowy, łatwiejszy w utrzymaniu i skalowalny.

Można to porównać do biura podróży prowadzonego przez małą rodzinną firmę i biura podróży działającego w ramach sieci franczyzowej. W małej rodzinnej firmie jeden agent zajmowałby się wszystkimi aspektami rezerwacji podróży, natomiast w sieci franczyzowej różni agenci obsługiwaliby poszczególne aspekty tego procesu.

## Podstawowe elementy implementacji wzorca projektowego dla systemów wieloagentowych

Zanim zaimplementujesz wzorzec projektowy dla systemów wieloagentowych, musisz poznać jego podstawowe elementy.

Przyjrzyjmy się bliżej przykładowi rezerwacji podróży dla użytkownika. Podstawowe elementy obejmowałyby w tym przypadku:

- **Komunikacja między agentami**: Agenci wyszukujący loty oraz rezerwujący hotele i samochody muszą się komunikować i wymieniać informacje o preferencjach oraz ograniczeniach użytkownika. Trzeba zdecydować, jakie protokoły i metody będą służyć do tej komunikacji. W praktyce oznacza to, że agent wyszukujący loty musi komunikować się z agentem rezerwującym hotele, aby hotel został zarezerwowany na te same daty co lot. Oznacza to, że agenci muszą wymieniać się informacjami o datach podróży użytkownika, więc trzeba zdecydować, *które agenty wymieniają się informacjami i w jaki sposób*.
- **Mechanizmy koordynacji**: Agenci muszą koordynować swoje działania, aby uwzględnić preferencje i ograniczenia użytkownika. Użytkownik może na przykład preferować hotel blisko lotniska, a ograniczeniem może być dostępność samochodów wyłącznie na lotnisku. Oznacza to, że agent rezerwujący hotel musi koordynować działania z agentem rezerwującym samochód, aby uwzględnić preferencje i ograniczenia użytkownika. Trzeba więc zdecydować, *w jaki sposób agenci będą koordynować swoje działania*.
- **Architektura agentów**: Agenci muszą mieć wewnętrzną strukturę umożliwiającą podejmowanie decyzji i uczenie się na podstawie interakcji z użytkownikiem. Oznacza to, że agent wyszukujący loty musi mieć wewnętrzną strukturę pozwalającą mu decydować, które loty polecić użytkownikowi. Trzeba więc zdecydować, *w jaki sposób agenci będą podejmować decyzje i uczyć się na podstawie interakcji z użytkownikiem*. Przykładem uczenia się i doskonalenia agenta może być wykorzystanie przez agenta wyszukującego loty modelu uczenia maszynowego do polecania użytkownikowi lotów na podstawie jego wcześniejszych preferencji.
- **Wgląd w interakcje między agentami**: Trzeba mieć wgląd w interakcje między wieloma agentami. W tym celu potrzebne są narzędzia i techniki do śledzenia działań agentów oraz ich wzajemnych interakcji. Mogą to być narzędzia do rejestrowania i monitorowania, narzędzia do wizualizacji oraz metryki wydajności.
- **Wzorce wieloagentowe**: Istnieją różne wzorce implementacji systemów wieloagentowych, takie jak architektury scentralizowane, zdecentralizowane i hybrydowe. Trzeba wybrać wzorzec najlepiej odpowiadający danemu zastosowaniu.
- **Udział człowieka w procesie**: W większości przypadków człowiek będzie uczestniczyć w procesie, a agentom trzeba wskazać, kiedy mają poprosić o jego interwencję. Może to być sytuacja, gdy użytkownik poprosi o konkretny hotel lub lot, którego agenci nie polecili, albo gdy będzie chciał potwierdzić rezerwację lotu lub hotelu.

## Wgląd w interakcje między agentami

Ważne jest, aby mieć wgląd w interakcje między wieloma agentami. Jest on niezbędny do debugowania, optymalizacji i zapewnienia skuteczności całego systemu. W tym celu potrzebne są narzędzia i techniki do śledzenia działań agentów oraz ich wzajemnych interakcji. Mogą to być narzędzia do rejestrowania i monitorowania, narzędzia do wizualizacji oraz metryki wydajności.

Na przykład przy rezerwacji podróży dla użytkownika można udostępnić pulpit nawigacyjny pokazujący stan każdego agenta, preferencje i ograniczenia użytkownika oraz interakcje między agentami. Pulpit mógłby wyświetlać daty podróży użytkownika, loty polecone przez agenta lotów, hotele polecone przez agenta hoteli oraz samochody polecone przez agenta samochodów. Pozwoliłoby to łatwo sprawdzić, jak agenci współpracują i czy spełniane są preferencje oraz ograniczenia użytkownika.

Przyjrzyjmy się bliżej każdemu z tych aspektów.

- **Narzędzia do rejestrowania i monitorowania**: Należy rejestrować każde działanie podjęte przez agenta. Wpis w dzienniku może zawierać informacje o agencie, który podjął działanie, samym działaniu, czasie jego podjęcia i jego wyniku. Informacje te można następnie wykorzystać do debugowania, optymalizacji i nie tylko.

- **Narzędzia do wizualizacji**: Narzędzia do wizualizacji mogą pomóc w bardziej intuicyjnym przedstawieniu interakcji między agentami. Można na przykład utworzyć graf pokazujący przepływ informacji między agentami. Ułatwiłoby to identyfikowanie wąskich gardeł, nieefektywności i innych problemów w systemie.

- **Metryki wydajności**: Metryki wydajności pomagają śledzić skuteczność systemu wieloagentowego. Można na przykład mierzyć czas wykonania zadania, liczbę zadań ukończonych w jednostce czasu oraz trafność rekomendacji agentów. Informacje te pomagają wskazać obszary wymagające poprawy i zoptymalizować system.

## Wzorce wieloagentowe

Przyjrzyjmy się konkretnym wzorcom, których można użyć do tworzenia aplikacji wieloagentowych. Warto rozważyć między innymi następujące wzorce:

### Czat grupowy

Ten wzorzec jest przydatny, gdy chcesz utworzyć aplikację czatu grupowego, w której wielu agentów może komunikować się ze sobą. Typowe zastosowania tego wzorca obejmują współpracę zespołową, obsługę klienta i serwisy społecznościowe.

W tym wzorcu każdy agent reprezentuje uczestnika czatu grupowego, a wiadomości są wymieniane między agentami za pomocą protokołu komunikacyjnego. Agenci mogą wysyłać wiadomości na czat grupowy, odbierać je z czatu i odpowiadać na wiadomości innych agentów.

Wzorzec ten można zaimplementować z użyciem architektury scentralizowanej, w której wszystkie wiadomości są przesyłane przez serwer centralny, albo architektury zdecentralizowanej, w której wiadomości są wymieniane bezpośrednio.

![Czat grupowy](../../../translated_images/pl/multi-agent-group-chat.ec10f4cde556babd.webp)

### Przekazywanie zadań

Ten wzorzec jest przydatny, gdy chcesz utworzyć aplikację, w której wielu agentów może przekazywać sobie zadania.

Typowe zastosowania tego wzorca obejmują obsługę klienta, zarządzanie zadaniami i automatyzację przepływu pracy.

W tym wzorcu każdy agent reprezentuje zadanie lub etap przepływu pracy, a agenci mogą przekazywać zadania innym agentom zgodnie z wcześniej określonymi regułami.

![Przekazywanie zadań](../../../translated_images/pl/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Filtrowanie kolaboratywne

Ten wzorzec jest przydatny, gdy chcesz utworzyć aplikację, w której wielu agentów współpracuje przy tworzeniu rekomendacji dla użytkowników.

Warto zaangażować wielu agentów do współpracy, ponieważ każdy może mieć inną wiedzę specjalistyczną i wnieść odmienny wkład w proces rekomendacji.

Rozważmy przykład użytkownika, który chce uzyskać rekomendację dotyczącą najlepszych akcji do kupienia na giełdzie.

- **Ekspert branżowy**:. Jeden agent może być ekspertem w konkretnej branży.
- **Analiza techniczna**: Inny agent może specjalizować się w analizie technicznej.
- **Analiza fundamentalna**: a kolejny może być ekspertem w analizie fundamentalnej. Współpracując, agenci mogą przygotować bardziej kompleksową rekomendację dla użytkownika.

![Rekomendacja](../../../translated_images/pl/multi-agent-filtering.d959cb129dc9f608.webp)

## Scenariusz: proces zwrotu pieniędzy

Rozważmy sytuację, w której klient próbuje uzyskać zwrot pieniędzy za produkt. W proces może być zaangażowanych wielu agentów, ale podzielmy ich na agentów wyspecjalizowanych w tym procesie oraz agentów ogólnego zastosowania, których można używać również w innych procesach.

**Agenci wyspecjalizowani w procesie zwrotu pieniędzy**:

W procesie zwrotu pieniędzy mogą uczestniczyć następujący agenci:

- **Agent klienta**: Ten agent reprezentuje klienta i odpowiada za rozpoczęcie procesu zwrotu pieniędzy.
- **Agent sprzedawcy**: Ten agent reprezentuje sprzedawcę i odpowiada za przetworzenie zwrotu pieniędzy.
- **Agent płatności**: Ten agent reprezentuje proces płatności i odpowiada za zwrócenie klientowi pieniędzy.
- **Agent ds. rozwiązywania problemów**: Ten agent reprezentuje proces rozwiązywania problemów i odpowiada za rozwiązywanie wszelkich problemów pojawiających się podczas procesu zwrotu pieniędzy.
- **Agent ds. zgodności**: Ten agent reprezentuje proces zapewniania zgodności i odpowiada za dopilnowanie, aby proces zwrotu pieniędzy był zgodny z przepisami i zasadami.

**Agenci ogólnego zastosowania**:

Ci agenci mogą być używani w innych obszarach działalności firmy.

- **Agent wysyłki**: Ten agent reprezentuje proces wysyłki i odpowiada za odesłanie produktu do sprzedawcy. Można go używać zarówno w procesie zwrotu pieniędzy, jak i przy standardowej wysyłce produktu, na przykład po jego zakupie.
- **Agent ds. opinii**: Ten agent reprezentuje proces zbierania opinii i odpowiada za ich gromadzenie od klientów. Opinie można zbierać w dowolnym momencie, nie tylko podczas procesu zwrotu pieniędzy.
- **Agent ds. eskalacji**: Ten agent reprezentuje proces eskalacji i odpowiada za przekazywanie problemów do zespołu wsparcia wyższego szczebla. Tego typu agenta można użyć w każdym procesie, w którym trzeba eskalować problem.
- **Agent powiadomień**: Ten agent reprezentuje proces powiadamiania i odpowiada za wysyłanie klientowi powiadomień na różnych etapach procesu zwrotu pieniędzy.
- **Agent analityczny**: Ten agent reprezentuje proces analizy i odpowiada za analizowanie danych związanych z procesem zwrotu pieniędzy.
- **Agent audytowy**: Ten agent reprezentuje proces audytu i odpowiada za kontrolowanie procesu zwrotu pieniędzy, aby upewnić się, że przebiega on prawidłowo.
- **Agent ds. raportowania**: Ten agent reprezentuje proces raportowania i odpowiada za generowanie raportów dotyczących procesu zwrotu pieniędzy.
- **Agent wiedzy**: Ten agent reprezentuje proces zarządzania wiedzą i odpowiada za prowadzenie bazy wiedzy na temat procesu zwrotu pieniędzy. Może mieć wiedzę zarówno na temat zwrotów, jak i innych obszarów działalności firmy.
- **Agent ds. bezpieczeństwa**: Ten agent reprezentuje proces zapewniania bezpieczeństwa i odpowiada za bezpieczeństwo procesu zwrotu pieniędzy.
- **Agent ds. jakości**: Ten agent reprezentuje proces zapewniania jakości i odpowiada za jakość procesu zwrotu pieniędzy.

Wymieniliśmy całkiem sporo agentów — zarówno tych wyspecjalizowanych w procesie zwrotu pieniędzy, jak i agentów ogólnego zastosowania, których można używać w innych obszarach działalności firmy. Mamy nadzieję, że pomoże ci to zdecydować, których agentów użyć w systemie wieloagentowym.

## Zadanie

Zaprojektuj system wieloagentowy na potrzeby procesu obsługi klienta. Wskaż agentów uczestniczących w tym procesie, ich role i obowiązki oraz sposób, w jaki ze sobą współpracują. Uwzględnij zarówno agentów charakterystycznych dla procesu obsługi klienta, jak i agentów ogólnego przeznaczenia, których można używać w innych obszarach działalności.

> Zastanów się, zanim przeczytasz poniższe rozwiązanie — może się okazać, że potrzebujesz więcej agentów, niż myślisz.

> WSKAZÓWKA: Pomyśl o różnych etapach procesu obsługi klienta i uwzględnij także agentów potrzebnych w każdym systemie.

## Rozwiązanie

[Rozwiązanie](./solution/solution.md)

## Sprawdź swoją wiedzę

### Pytanie 1

Który scenariusz najlepiej nadaje się do zastosowania systemu wieloagentowego?

- [ ] A1: Bot obsługi klienta odpowiada na często zadawane pytania, korzystając z jednej bazy wiedzy i niewielkiego zestawu narzędzi.
- [ ] A2: Proces zwrotu pieniędzy wymaga odrębnych ról związanych z wykrywaniem oszustw, płatnościami i zgodnością z przepisami. Każda z nich korzysta z własnych narzędzi, a ich wyniki muszą być koordynowane.
- [ ] A3: To samo proste zadanie klasyfikacji jest wykonywane tysiące razy na godzinę.

### Pytanie 2

Kiedy pojedynczy agent jest zazwyczaj lepszym wyborem?

- [ ] A1: Zadanie można wykonać przy użyciu jednego zestawu instrukcji i narzędzi, bez przekazywania go specjalistom.
- [ ] A2: Agent ma dostęp do więcej niż jednego narzędzia.
- [ ] A3: Proces wymaga odrębnych ról z różnymi uprawnieniami i niezależnymi ścieżkami audytu.

[Rozwiązania quizu](./solution/solution-quiz.md)

## Podsumowanie

W tej lekcji omówiliśmy wzorzec projektowy systemów wieloagentowych, w tym scenariusze, w których takie systemy mają zastosowanie, zalety korzystania z wielu agentów zamiast pojedynczego agenta, elementy składowe wdrażania wzorca projektowego systemu wieloagentowego oraz sposoby monitorowania interakcji między agentami.

### Masz więcej pytań na temat wzorca projektowego systemów wieloagentowych?

Dołącz do [serwera Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) aby spotkać innych uczestników, wziąć udział w konsultacjach i uzyskać odpowiedzi na pytania dotyczące agentów AI.

## Dodatkowe materiały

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