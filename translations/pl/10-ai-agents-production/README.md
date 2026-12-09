# Agenci AI na produkcji: obserwowalność i ewaluacja

[![Agenci AI na produkcji](../../../translated_images/pl/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Gdy agenci AI przechodzą od eksperymentalnych prototypów do zastosowań w rzeczywistym świecie, ważna staje się możliwość zrozumienia ich zachowania, monitorowania ich wydajności i systematycznej ewaluacji ich wyników.

## Cele nauki

Po ukończeniu tej lekcji będziesz wiedzieć, jak i rozumieć:
- Podstawowe pojęcia związane z obserwowalnością i ewaluacją agentów
- Techniki poprawiania wydajności, kosztów i skuteczności agentów
- Co i jak systematycznie oceniać w przypadku agentów AI
- Jak kontrolować koszty wdrażania agentów AI na produkcję
- Jak instrumentować agentów utworzonych za pomocą Microsoft Agent Framework

Celem jest wyposażenie Cię w wiedzę potrzebną do przekształcenia agentów typu „czarna skrzynka” w przejrzyste, łatwe w zarządzaniu i niezawodne systemy.

_**Uwaga:** Ważne jest wdrażanie bezpiecznych i godnych zaufania agentów AI. Zapoznaj się również z lekcją [Tworzenie godnych zaufania agentów AI](../06-building-trustworthy-agents/README.md)._

## Ślady i zakresy

Narzędzia do obserwowalności, takie jak [Langfuse](https://langfuse.com/) lub [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry), zazwyczaj przedstawiają przebiegi agentów jako ślady i zakresy.

- **Ślad** przedstawia kompletne zadanie agenta od początku do końca (na przykład obsługę zapytania użytkownika).
- **Zakresy** to poszczególne kroki w obrębie śladu (na przykład wywołanie modelu językowego lub pobieranie danych).

![Drzewo śladów w Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Bez obserwowalności agent AI może przypominać „czarną skrzynkę” — jego stan wewnętrzny i proces rozumowania są nieprzejrzyste, co utrudnia diagnozowanie problemów i optymalizację wydajności. Dzięki obserwowalności agenci stają się „szklanymi skrzynkami”, zapewniając przejrzystość niezbędną do budowania zaufania i zagwarantowania, że działają zgodnie z założeniami.

## Dlaczego obserwowalność ma znaczenie w środowiskach produkcyjnych

Przeniesienie agentów AI do środowisk produkcyjnych wiąże się z nowymi wyzwaniami i wymaganiami. Obserwowalność nie jest już „miłym dodatkiem”, lecz kluczową funkcją:

*   **Debugowanie i analiza przyczyn źródłowych**: Gdy agent zawiedzie lub wygeneruje nieoczekiwany wynik, narzędzia do obserwowalności udostępniają ślady potrzebne do wskazania źródła błędu. Jest to szczególnie ważne w przypadku złożonych agentów, które mogą wykonywać wiele wywołań LLM, korzystać z narzędzi i stosować logikę warunkową.
*   **Zarządzanie opóźnieniami i kosztami**: Agenci AI często korzystają z LLM i innych zewnętrznych interfejsów API, za które opłaty naliczane są za token lub wywołanie. Obserwowalność umożliwia precyzyjne śledzenie tych wywołań, pomagając identyfikować operacje, które są nadmiernie powolne lub kosztowne. Dzięki temu zespoły mogą optymalizować prompty, wybierać wydajniejsze modele lub przeprojektowywać przepływy pracy, aby zarządzać kosztami operacyjnymi i zapewnić użytkownikom dobre doświadczenia.
*   **Zaufanie, bezpieczeństwo i zgodność**: W wielu zastosowaniach ważne jest, aby agenci działali bezpiecznie i etycznie. Obserwowalność zapewnia ścieżkę audytu działań i decyzji agenta. Można jej użyć do wykrywania i ograniczania problemów, takich jak wstrzykiwanie promptów, generowanie szkodliwych treści lub niewłaściwe przetwarzanie danych osobowych (PII). Możesz na przykład przejrzeć ślady, aby zrozumieć, dlaczego agent udzielił określonej odpowiedzi lub użył konkretnego narzędzia.
*   **Ciągłe cykle doskonalenia**: Dane dotyczące obserwowalności stanowią podstawę iteracyjnego procesu tworzenia. Monitorując działanie agentów w rzeczywistym świecie, zespoły mogą identyfikować obszary wymagające poprawy, gromadzić dane do dostrajania modeli i weryfikować wpływ wprowadzonych zmian. Tworzy to pętlę informacji zwrotnej, w której wnioski z produkcyjnej ewaluacji online pomagają w eksperymentach i udoskonaleniach offline, prowadząc do stopniowej poprawy wydajności agentów.

## Kluczowe metryki do śledzenia

Aby monitorować i rozumieć zachowanie agentów, należy śledzić szereg metryk i sygnałów. Konkretne metryki mogą się różnić w zależności od przeznaczenia agenta, ale niektóre z nich są istotne w każdym przypadku.

Oto niektóre z najczęściej monitorowanych przez narzędzia do obserwowalności metryk:

**Opóźnienie:** Jak szybko agent odpowiada? Długi czas oczekiwania negatywnie wpływa na doświadczenia użytkowników. Należy mierzyć opóźnienia zadań i poszczególnych kroków, śledząc przebiegi agenta. Na przykład agenta, który wykonuje wszystkie wywołania modelu w ciągu 20 sekund, można przyspieszyć, używając szybszego modelu lub uruchamiając wywołania modelu równolegle.

**Koszty:** Ile kosztuje jeden przebieg agenta? Agenci AI korzystają z wywołań LLM rozliczanych za token lub z zewnętrznych interfejsów API. Częste używanie narzędzi lub wiele promptów może szybko zwiększyć koszty. Jeśli na przykład agent pięć razy wywołuje LLM, aby nieznacznie poprawić jakość, musisz ocenić, czy koszt jest uzasadniony, czy można ograniczyć liczbę wywołań lub użyć tańszego modelu. Monitorowanie w czasie rzeczywistym może również pomóc w wykrywaniu nieoczekiwanych skoków (np. błędów powodujących nadmierną liczbę wywołań interfejsu API w pętli).

**Błędy żądań:** Ile żądań obsłużonych przez agenta zakończyło się niepowodzeniem? Mogą to być błędy interfejsu API lub nieudane wywołania narzędzi. Aby agent był odporniejszy na takie problemy w środowisku produkcyjnym, możesz skonfigurować mechanizmy awaryjne lub ponawianie prób. Np. jeśli dostawca LLM A nie działa, możesz przełączyć się na dostawcę LLM B jako rozwiązanie zapasowe.

**Opinie użytkowników:** Zbieranie bezpośrednich ocen użytkowników dostarcza cennych informacji. Mogą to być jawne oceny (👍kciuk w górę/👎w dół, ⭐1–5 gwiazdek) lub komentarze tekstowe. Powtarzające się negatywne opinie powinny zwrócić Twoją uwagę, ponieważ świadczą o tym, że agent nie działa zgodnie z oczekiwaniami.

**Pośrednie opinie użytkowników:** Zachowania użytkowników dostarczają pośrednich informacji zwrotnych, nawet bez jawnych ocen. Mogą to być natychmiastowe przeformułowania pytania, powtarzane zapytania lub kliknięcie przycisku ponowienia. Np. jeśli zauważysz, że użytkownicy wielokrotnie zadają to samo pytanie, świadczy to o tym, że agent nie działa zgodnie z oczekiwaniami.

**Dokładność:** Jak często agent generuje poprawne lub pożądane wyniki? Definicje dokładności są różne (np. poprawność rozwiązywania problemów, dokładność wyszukiwania informacji, zadowolenie użytkowników). Pierwszym krokiem jest określenie, jak wygląda sukces w przypadku Twojego agenta. Dokładność możesz śledzić za pomocą automatycznych kontroli, wyników ewaluacji lub etykiet ukończenia zadań. Możesz na przykład oznaczać ślady jako „zakończone powodzeniem” lub „niepowodzenie”.

**Automatyczne metryki ewaluacyjne:** Możesz również skonfigurować automatyczne ewaluacje. Możesz na przykład użyć LLM do oceny wyniku agenta, np. pod kątem tego, czy jest pomocny, dokładny lub nie. Istnieje także kilka bibliotek open source, które pomagają oceniać różne aspekty agenta. Np. [RAGAS](https://docs.ragas.io/) dla agentów RAG lub [LLM Guard](https://github.com/protectai/llm-guard) do wykrywania szkodliwego języka lub wstrzykiwania promptów.

W praktyce połączenie tych metryk zapewnia najlepszy obraz kondycji agenta AI. W [przykładowym notatniku](./code_samples/10-expense_claim-demo.ipynb) do tego rozdziału pokażemy Ci, jak te metryki wyglądają w rzeczywistych przykładach, ale najpierw dowiemy się, jak wygląda typowy przepływ pracy związany z ewaluacją.

## Instrumentowanie agenta

Aby gromadzić dane śledzenia, musisz instrumentować swój kod. Celem jest instrumentowanie kodu agenta w taki sposób, aby generował ślady i metryki, które platforma do obserwowalności może przechwytywać, przetwarzać i wizualizować.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) stało się branżowym standardem obserwowalności LLM. Udostępnia zestaw interfejsów API, zestawów SDK i narzędzi do generowania, gromadzenia i eksportowania danych telemetrycznych.

Istnieje wiele bibliotek instrumentacyjnych, które integrują się z istniejącymi platformami agentów i ułatwiają eksportowanie zakresów OpenTelemetry do narzędzia do obserwowalności. Microsoft Agent Framework natywnie integruje się z OpenTelemetry. Poniżej znajduje się przykład instrumentowania agenta MAF:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

[Przykładowy notatnik](./code_samples/10-expense_claim-demo.ipynb) w tym rozdziale pokaże, jak instrumentować agenta MAF.

**Ręczne tworzenie zakresów:** Biblioteki instrumentacyjne zapewniają dobrą podstawę, ale często potrzebne są bardziej szczegółowe lub niestandardowe informacje. Możesz ręcznie tworzyć zakresy, aby dodać niestandardową logikę aplikacji. Co ważniejsze, możesz wzbogacać automatycznie lub ręcznie utworzone zakresy o niestandardowe atrybuty (nazywane również tagami lub metadanymi). Atrybuty te mogą obejmować dane specyficzne dla danej dziedziny, obliczenia pośrednie lub dowolny kontekst przydatny do debugowania lub analizy, taki jak `user_id`, `session_id` lub `model_version`.

Przykład ręcznego tworzenia śladów i zakresów za pomocą [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3):

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Ewaluacja agentów

Obserwowalność dostarcza nam metryk, ale ewaluacja to proces analizowania tych danych (i przeprowadzania testów), aby określić, jak dobrze działa agent AI i jak można go ulepszyć. Innymi słowy, gdy masz już te ślady i metryki, jak wykorzystać je do oceny agenta i podejmowania decyzji?

Regularna ewaluacja jest ważna, ponieważ agenci AI często są niedeterministyczni i mogą ewoluować (w wyniku aktualizacji lub zmian w zachowaniu modelu) — bez ewaluacji nie będziesz wiedzieć, czy Twój „inteligentny agent” rzeczywiście dobrze wykonuje swoje zadanie, czy też jego działanie uległo pogorszeniu.

Istnieją dwie kategorie ewaluacji agentów AI: **ewaluacja online** i **ewaluacja offline**. Obie są wartościowe i wzajemnie się uzupełniają. Zazwyczaj zaczynamy od ewaluacji offline, ponieważ jest to minimalny niezbędny krok przed wdrożeniem dowolnego agenta.

### Ewaluacja offline

![Elementy zestawu danych w Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Polega ona na ewaluacji agenta w kontrolowanych warunkach, zazwyczaj z użyciem zestawów danych testowych, a nie zapytań od użytkowników na żywo. Korzystasz z wyselekcjonowanych zestawów danych, w których znasz oczekiwany wynik lub prawidłowe zachowanie, a następnie uruchamiasz na nich agenta.

Jeśli na przykład utworzyłeś agenta rozwiązującego tekstowe zadania matematyczne, możesz mieć [zestaw danych testowych](https://huggingface.co/datasets/openai/gsm8k) zawierający 100 problemów ze znanymi odpowiedziami. Ewaluację offline często przeprowadza się w trakcie tworzenia (i może ona stanowić część potoków CI/CD), aby sprawdzać ulepszenia lub zapobiegać regresjom. Jej zaletą jest **powtarzalność oraz możliwość uzyskania jasnych metryk dokładności, ponieważ dysponujesz prawdziwymi odpowiedziami**. Możesz również symulować zapytania użytkowników i porównywać odpowiedzi agenta z idealnymi odpowiedziami albo używać opisanych powyżej metryk automatycznych.

Głównym wyzwaniem związanym z ewaluacją offline jest zapewnienie, że zestaw danych testowych jest kompleksowy i pozostaje aktualny — agent może dobrze działać na stałym zestawie testowym, ale w środowisku produkcyjnym napotkać zupełnie inne zapytania. Dlatego należy aktualizować zestawy testowe o nowe przypadki brzegowe i przykłady odzwierciedlające rzeczywiste scenariusze​. Przydatne jest połączenie niewielkich przypadków „testów dymnych” z większymi zestawami ewaluacyjnymi: małe zestawy służą do szybkich kontroli, a większe do uzyskiwania szerszych metryk wydajności​.

### Ewaluacja online

![Przegląd metryk obserwowalności](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Odnosi się ona do ewaluacji agenta w rzeczywistym środowisku, czyli podczas faktycznego użytkowania na produkcji. Ewaluacja online obejmuje monitorowanie wydajności agenta w interakcjach z rzeczywistymi użytkownikami i ciągłą analizę wyników.

Możesz na przykład śledzić współczynniki powodzenia, oceny zadowolenia użytkowników lub inne metryki dotyczące ruchu na żywo. Zaletą ewaluacji online jest to, że **wychwytuje rzeczy, których możesz nie przewidzieć w warunkach laboratoryjnych** — możesz obserwować zmiany zachowania modelu w czasie (jeśli skuteczność agenta spada w miarę zmiany wzorców danych wejściowych) oraz wykrywać nieoczekiwane zapytania lub sytuacje, których nie uwzględniono w danych testowych​. Zapewnia ona prawdziwy obraz tego, jak agent zachowuje się w rzeczywistym świecie.

Ewaluacja online często obejmuje gromadzenie pośrednich i jawnych opinii użytkowników, o których była mowa, a także ewentualne przeprowadzanie testów w trybie cienia lub testów A/B (w których nowa wersja agenta działa równolegle, aby można ją było porównać ze starą). Wyzwaniem jest to, że uzyskanie wiarygodnych etykiet lub ocen dla interakcji na żywo może być trudne — można polegać na opiniach użytkowników lub metrykach dalszych etapów (np. na tym, czy użytkownik kliknął wynik).

### Łączenie obu podejść

Ewaluacje online i offline nie wykluczają się wzajemnie; w dużym stopniu się uzupełniają. Wnioski z monitorowania online (np. nowe typy zapytań użytkowników, w przypadku których agent działa słabo) można wykorzystać do rozszerzenia i ulepszenia offline’owych zestawów danych testowych. Z kolei agentów, którzy dobrze wypadają w testach offline, można z większą pewnością wdrażać i monitorować online.

Wiele zespołów stosuje pętlę:

_ewaluacja offline -> wdrożenie -> monitorowanie online -> gromadzenie nowych przypadków niepowodzeń -> dodawanie ich do zestawu danych offline -> udoskonalanie agenta -> powtarzanie_.

## Typowe problemy

Podczas wdrażania agentów AI na produkcję możesz napotkać różne wyzwania. Oto kilka typowych problemów i ich potencjalne rozwiązania:

| **Problem**    | **Potencjalne rozwiązanie**   |
| ------------- | ------------------ |
| Agent AI nie wykonuje zadań w sposób spójny | - Udoskonal prompt przekazany agentowi AI; jasno określ cele.<br>- Zidentyfikuj zadania, które można podzielić na podzadania i powierzyć wielu agentom. |
| Agent AI wpada w ciągłe pętle  | - Upewnij się, że określono jasne warunki zakończenia, aby agent wiedział, kiedy przerwać proces.<br>- W przypadku złożonych zadań wymagających rozumowania i planowania użyj większego modelu wyspecjalizowanego w zadaniach wymagających rozumowania. |
| Wywołania narzędzi przez agenta AI nie działają dobrze   | - Przetestuj i zweryfikuj wynik narzędzia poza systemem agenta.<br>- Udoskonal zdefiniowane parametry, prompty i nazwy narzędzi.  |
| System wielu agentów nie działa w sposób spójny | - Udoskonal prompty przekazywane poszczególnym agentom, aby były konkretne i różniły się od siebie.<br>- Zbuduj system hierarchiczny z agentem „kierującym” lub kontrolerem, który będzie określał, który agent jest właściwy. |

Wiele z tych problemów można skuteczniej identyfikować dzięki zastosowaniu obserwowalności. Omówione wcześniej ślady i metryki pomagają dokładnie wskazać miejsce występowania problemów w przepływie pracy agenta, znacznie usprawniając debugowanie i optymalizację.

## Zarządzanie kosztami

Oto kilka strategii zarządzania kosztami wdrażania agentów AI na produkcję:

**Korzystanie z mniejszych modeli:** Małe modele językowe (SLM) mogą dobrze sprawdzać się w niektórych agentowych przypadkach użycia i znacząco obniżyć koszty. Jak wspomniano wcześniej, zbudowanie systemu ewaluacji pozwalającego określić i porównać wydajność z większymi modelami to najlepszy sposób na zrozumienie, jak dobrze SLM sprawdzi się w danym przypadku użycia. Rozważ użycie SLM do prostszych zadań, takich jak klasyfikacja intencji lub wyodrębnianie parametrów, a większe modele zachowaj do złożonego rozumowania.

**Korzystanie z modelu routera:** Podobną strategią jest korzystanie z różnych modeli o różnych rozmiarach. Możesz użyć LLM/SLM lub funkcji bezserwerowej do kierowania żądań na podstawie ich złożoności do najlepiej dopasowanych modeli. Pomoże to również obniżyć koszty, a zarazem zapewnić odpowiednią wydajność przy właściwych zadaniach. Na przykład kieruj proste zapytania do mniejszych, szybszych modeli, a kosztownych, dużych modeli używaj tylko do złożonych zadań wymagających rozumowania.

**Buforowanie odpowiedzi:** Rozpoznawanie często powtarzających się żądań i zadań oraz udostępnianie odpowiedzi, zanim trafią do systemu agentowego, to dobry sposób na ograniczenie liczby podobnych żądań. Możesz nawet wdrożyć przepływ, który za pomocą prostszych modeli AI określi, jak bardzo żądanie jest podobne do żądań zapisanych w pamięci podręcznej. Ta strategia może znacząco obniżyć koszty w przypadku często zadawanych pytań lub typowych przepływów pracy.

## Zobaczmy, jak to działa w praktyce

Aby uruchomić [notatnik ewaluacyjny Foundry](./code_samples/10-python-agent-framework.ipynb), wykonaj [konfigurację kursu](../00-course-setup/README.md#verify-your-setup). Jego ewaluator korzysta z tego samego wdrożenia modelu i nie wymaga zewnętrznej usługi telemetrycznej.

W [przykładowym notatniku z tej sekcji](./code_samples/10-expense_claim-demo.ipynb) zobaczymy przykłady wykorzystania narzędzi obserwowalności do monitorowania i ewaluacji naszego agenta.


### Masz więcej pytań o agentów AI w środowisku produkcyjnym?

Dołącz do [serwera Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D), aby poznać innych uczestników kursu, wziąć udział w konsultacjach i uzyskać odpowiedzi na pytania dotyczące agentów AI.

## Poprzednia lekcja

[Wzorzec projektowy metapoznania](../09-metacognition/README.md)

## Następna lekcja

[Protokoły agentowe](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->