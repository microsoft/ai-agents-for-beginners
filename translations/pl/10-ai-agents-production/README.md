# Agenci AI w środowisku produkcyjnym: obserwowalność i ewaluacja

[![Agenci AI w środowisku produkcyjnym](../../../translated_images/pl/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

W miarę jak agenci AI przechodzą od eksperymentalnych prototypów do zastosowań w rzeczywistym świecie, coraz ważniejsza staje się możliwość zrozumienia ich zachowania, monitorowania wydajności i systematycznej oceny wyników.

## Cele nauki

Po ukończeniu tej lekcji dowiesz się, jak/rozumieć:
- Podstawowe pojęcia związane z obserwowalnością i ewaluacją agentów
- Techniki poprawy wydajności, kosztów i skuteczności agentów
- Co i jak systematycznie oceniać w agentach AI
- Jak kontrolować koszty wdrażania agentów AI w środowisku produkcyjnym
- Jak instrumentować agentów utworzonych przy użyciu Microsoft Agent Framework

Celem jest wyposażenie Cię w wiedzę potrzebną do przekształcenia agentów typu „czarna skrzynka” w przejrzyste, łatwe w zarządzaniu i niezawodne systemy.

_**Uwaga:** Ważne jest wdrażanie bezpiecznych i godnych zaufania agentów AI. Zapoznaj się również z lekcją [Tworzenie godnych zaufania agentów AI](../06-building-trustworthy-agents/README.md) .._

## Ślady i spany

Narzędzia do obserwowalności, takie jak [Langfuse](https://langfuse.com/) lub [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) zwykle przedstawiają przebiegi agentów jako ślady i spany.

- **Ślad** przedstawia pełne zadanie agenta, od początku do końca (na przykład obsługę zapytania użytkownika).
- **Spany** to poszczególne kroki w ramach śladu (na przykład wywołanie modelu językowego lub pobranie danych).

![Drzewo śladu w Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Bez obserwowalności agent AI może sprawiać wrażenie „czarnej skrzynki” — jego stan wewnętrzny i sposób rozumowania są nieprzejrzyste, co utrudnia diagnozowanie problemów i optymalizację wydajności. Dzięki obserwowalności agenci stają się „szklanymi skrzynkami”, zapewniając przejrzystość niezbędną do budowania zaufania i dbania o to, by działały zgodnie z założeniami. 

## Dlaczego obserwowalność ma znaczenie w środowisku produkcyjnym

Wdrożenie agentów AI w środowisku produkcyjnym wiąże się z nowymi wyzwaniami i wymaganiami. Obserwowalność nie jest już tylko „miłym dodatkiem”, lecz kluczową funkcjonalnością:

*   **Debugowanie i analiza przyczyn źródłowych**: Gdy agent zawiedzie lub wygeneruje nieoczekiwany wynik, narzędzia do obserwowalności dostarczają śladów, które pomagają wskazać źródło błędu. Jest to szczególnie ważne w przypadku złożonych agentów, które mogą wykonywać wiele wywołań LLM, korzystać z narzędzi i stosować logikę warunkową.
*   **Zarządzanie opóźnieniami i kosztami**: Agenci AI często korzystają z LLM-ów i innych zewnętrznych interfejsów API, za które naliczane są opłaty za token lub wywołanie. Obserwowalność pozwala dokładnie śledzić te wywołania i wskazywać operacje, które są zbyt wolne lub kosztowne. Dzięki temu zespoły mogą optymalizować prompty, wybierać wydajniejsze modele lub przeprojektowywać przepływy pracy, aby zarządzać kosztami operacyjnymi i zapewnić użytkownikom dobre doświadczenia.
*   **Zaufanie, bezpieczeństwo i zgodność**: W wielu zastosowaniach ważne jest zapewnienie, że agenci zachowują się bezpiecznie i etycznie. Obserwowalność zapewnia ścieżkę audytu działań i decyzji agenta. Można jej użyć do wykrywania i ograniczania problemów, takich jak wstrzykiwanie promptów, generowanie szkodliwych treści czy niewłaściwe przetwarzanie danych umożliwiających identyfikację osoby (PII). Możesz na przykład przejrzeć ślady, aby zrozumieć, dlaczego agent udzielił określonej odpowiedzi lub użył konkretnego narzędzia.
*   **Ciągłe doskonalenie**: Dane z obserwowalności stanowią podstawę iteracyjnego procesu tworzenia oprogramowania. Monitorując działanie agentów w rzeczywistych warunkach, zespoły mogą wskazywać obszary wymagające poprawy, gromadzić dane do dostrajania modeli i weryfikować wpływ wprowadzonych zmian. Tworzy to pętlę sprzężenia zwrotnego, w której wnioski z ewaluacji online w środowisku produkcyjnym wspierają eksperymenty i udoskonalenia offline, co stopniowo poprawia działanie agentów.

## Kluczowe metryki do śledzenia

Aby monitorować i rozumieć zachowanie agentów, należy śledzić różne metryki i sygnały. Konkretne metryki mogą się różnić w zależności od przeznaczenia agenta, ale niektóre z nich mają uniwersalne znaczenie.

Oto niektóre z najczęściej monitorowanych przez narzędzia do obserwowalności metryk:

**Opóźnienie:** Jak szybko agent odpowiada? Długi czas oczekiwania negatywnie wpływa na doświadczenia użytkowników. Mierz opóźnienia zadań i poszczególnych kroków, śledząc przebiegi agenta. Na przykład agenta, który potrzebuje 20 sekund na wszystkie wywołania modelu, można przyspieszyć, korzystając z szybszego modelu lub uruchamiając wywołania modelu równolegle.

**Koszty:** Jaki jest koszt jednego przebiegu agenta? Korzystanie z LLM-ów wiąże się z opłatami za token, podobnie jak zewnętrzne interfejsy API — za wywołanie. Częste używanie narzędzi lub wiele promptów może szybko zwiększyć koszty. Jeśli na przykład agent wywołuje LLM pięć razy, aby nieznacznie poprawić jakość, trzeba ocenić, czy uzasadnia to poniesiony koszt, czy też można ograniczyć liczbę wywołań lub użyć tańszego modelu. Monitorowanie w czasie rzeczywistym może również pomóc wykrywać nieoczekiwane skoki kosztów (np. błędy powodujące nadmierną liczbę wywołań API).

**Błędy żądań:** Ile żądań zakończyło się niepowodzeniem? Mogą to być błędy API lub nieudane wywołania narzędzi. Aby zwiększyć odporność agenta na takie problemy w środowisku produkcyjnym, możesz skonfigurować mechanizmy awaryjne lub ponawianie prób. Na przykład, jeśli dostawca LLM A nie działa, przełączasz się na dostawcę LLM B jako zapasowego.

**Opinie użytkowników:** Bezpośrednia ocena przez użytkowników dostarcza cennych informacji. Może obejmować wyraźne oceny (👍pozytywna/👎negatywna, ⭐od 1 do 5 gwiazdek) lub komentarze tekstowe. Powtarzające się negatywne opinie powinny zwrócić Twoją uwagę, ponieważ wskazują, że agent nie działa zgodnie z oczekiwaniami. 

**Pośrednie opinie użytkowników:** Zachowania użytkowników dostarczają pośrednich informacji zwrotnych nawet bez wyraźnych ocen. Mogą obejmować natychmiastowe przeformułowanie pytania, ponawianie zapytań lub kliknięcie przycisku ponowienia. Jeśli na przykład użytkownicy wielokrotnie zadają to samo pytanie, oznacza to, że agent nie działa zgodnie z oczekiwaniami.

**Dokładność:** Jak często agent generuje poprawne lub pożądane wyniki? Definicje dokładności są różne (np. poprawność rozwiązywania problemów, dokładność wyszukiwania informacji, zadowolenie użytkowników). Pierwszym krokiem jest określenie, na czym polega sukces agenta. Dokładność można śledzić za pomocą automatycznych kontroli, wyników ewaluacji lub etykiet realizacji zadań. Można na przykład oznaczać ślady jako „zakończone powodzeniem” lub „niepowodzenie”. 

**Automatyczne metryki ewaluacyjne:** Możesz też skonfigurować automatyczne ewaluacje. Możesz na przykład użyć LLM-u do oceny wyników agenta, np. pod kątem ich przydatności i dokładności. Dostępnych jest też kilka bibliotek open source, które pomagają oceniać różne aspekty działania agenta. Na przykład [RAGAS](https://docs.ragas.io/) w przypadku agentów RAG lub [LLM Guard](https://github.com/protectai/llm-guard) do wykrywania szkodliwego języka lub wstrzykiwania promptów. 

W praktyce połączenie tych metryk zapewnia najlepszy wgląd w kondycję agenta AI. W tym rozdziale [notatnik z przykładem](./code_samples/10-expense_claim-demo.ipynb)pokażemy, jak te metryki sprawdzają się w praktyce, ale najpierw omówimy typowy przepływ ewaluacji.

## Instrumentowanie agenta

Aby gromadzić dane śledzenia, musisz instrumentować swój kod. Celem jest instrumentacja kodu agenta, aby generował ślady i metryki, które platforma do obserwowalności może przechwytywać, przetwarzać i wizualizować.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) stało się branżowym standardem obserwowalności LLM-ów. Zapewnia zestaw interfejsów API, SDK i narzędzi do generowania, gromadzenia i eksportowania danych telemetrycznych. 

Istnieje wiele bibliotek do instrumentacji, które opakowują istniejące frameworki agentów i ułatwiają eksportowanie spanów OpenTelemetry do narzędzia do obserwowalności. Microsoft Agent Framework natywnie integruje się z OpenTelemetry. Poniżej przedstawiono przykład instrumentacji agenta MAF:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Ten [notatnik z przykładem](./code_samples/10-expense_claim-demo.ipynb) w tym rozdziale pokaże, jak instrumentować agenta MAF.

**Ręczne tworzenie spanów:** Biblioteki do instrumentacji zapewniają dobrą podstawę, ale często potrzebne są bardziej szczegółowe lub niestandardowe informacje. Możesz ręcznie tworzyć spany, aby dodać własną logikę aplikacji. Co ważniejsze, można wzbogacać automatycznie lub ręcznie utworzone spany o niestandardowe atrybuty (znane również jako tagi lub metadane). Atrybuty te mogą obejmować dane specyficzne dla danej firmy, obliczenia pośrednie lub dowolny kontekst przydatny podczas debugowania lub analizy, taki jak `user_id`, `session_id`, lub `model_version`.

Przykład ręcznego tworzenia śladów i spanów przy użyciu [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Ewaluacja agentów

Obserwowalność dostarcza nam metryki, ale ewaluacja polega na analizie tych danych (i przeprowadzaniu testów) w celu określenia, jak dobrze działa agent AI i jak można go ulepszyć. Innymi słowy, gdy masz już ślady i metryki, jak wykorzystać je do oceny agenta i podejmowania decyzji? 

Regularna ewaluacja jest ważna, ponieważ agenci AI często działają niedeterministycznie i mogą się zmieniać (w wyniku aktualizacji lub zmian w zachowaniu modelu) — bez ewaluacji nie będziesz wiedzieć, czy Twój „inteligentny agent” rzeczywiście dobrze wykonuje swoje zadania, czy jego działanie uległo pogorszeniu.

Ewaluacje agentów AI dzielą się na dwie kategorie: **ewaluację online** oraz **ewaluację offline**. Obie są wartościowe i wzajemnie się uzupełniają. Zwykle zaczynamy od ewaluacji offline, ponieważ jest to minimalny wymagany krok przed wdrożeniem dowolnego agenta.

### Ewaluacja offline

![Elementy zbioru danych w Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Polega ona na ewaluacji agenta w kontrolowanych warunkach, zwykle z użyciem testowych zbiorów danych, a nie rzeczywistych zapytań użytkowników. Korzystasz z wyselekcjonowanych zbiorów danych, dla których znasz oczekiwane wyniki lub poprawne zachowanie, a następnie uruchamiasz na nich agenta. 

Jeśli na przykład tworzysz agenta rozwiązującego tekstowe zadania matematyczne, możesz przygotować [testowy zbiór danych](https://huggingface.co/datasets/openai/gsm8k) zawierający 100 zadań ze znanymi odpowiedziami. Ewaluację offline często przeprowadza się podczas tworzenia oprogramowania (i może ona być częścią potoków CI/CD) służących do sprawdzania ulepszeń lub zapobiegania regresjom. Jej zaletą jest to, że jest **powtarzalna i pozwala uzyskać jasne metryki dokładności, ponieważ dysponujesz danymi referencyjnymi**. Możesz także symulować zapytania użytkowników i porównywać odpowiedzi agenta z odpowiedziami wzorcowymi albo korzystać z opisanych wcześniej automatycznych metryk. 

Kluczowym wyzwaniem ewaluacji offline jest zapewnienie, że testowy zbiór danych jest kompleksowy i pozostaje aktualny — agent może dobrze działać na stałym zbiorze testowym, ale w środowisku produkcyjnym napotkać zupełnie inne zapytania. Dlatego należy aktualizować zbiory testowe o nowe przypadki brzegowe i przykłady odzwierciedlające rzeczywiste scenariusze. Przydatne jest połączenie niewielkich zestawów „testów dymnych” z większymi zestawami ewaluacyjnymi: małe zestawy pozwalają szybko przeprowadzać kontrole, a większe zapewniają szerszy obraz wydajności.

### Ewaluacja online 

![Przegląd metryk obserwowalności](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Polega ona na ewaluacji agenta w rzeczywistym środowisku, czyli podczas faktycznego użycia w środowisku produkcyjnym. Ewaluacja online obejmuje monitorowanie działania agenta podczas rzeczywistych interakcji z użytkownikami i ciągłą analizę rezultatów. 

Możesz na przykład śledzić współczynniki powodzenia, poziom zadowolenia użytkowników lub inne metryki dotyczące rzeczywistego ruchu. Zaletą ewaluacji online jest to, że **uwzględnia sytuacje, których możesz nie przewidzieć w warunkach testowych** — pozwala obserwować zmiany zachowania modelu w czasie (jeśli skuteczność agenta spada wraz ze zmianą wzorców danych wejściowych) oraz wykrywać nieoczekiwane zapytania lub sytuacje, których nie uwzględniono w danych testowych. Zapewnia ona rzeczywisty obraz zachowania agenta w praktyce. 

Ewaluacja online często obejmuje gromadzenie pośrednich i bezpośrednich opinii użytkowników, jak omówiono wcześniej, a także ewentualne przeprowadzanie testów w trybie shadow lub testów/A/B (w których nowa wersja agenta działa równolegle ze starą, aby umożliwić ich porównanie). Wyzwaniem jest uzyskanie wiarygodnych etykiet lub ocen dla rzeczywistych interakcji — można polegać na opiniach użytkowników lub metrykach dalszych etapów (takich jak kliknięcie wyniku przez użytkownika). 

### Łączenie obu podejść

Ewaluacje online i offline nie wykluczają się wzajemnie — doskonale się uzupełniają. Wnioski z monitorowania online (np. nowe typy zapytań użytkowników, z którymi agent radzi sobie słabo) można wykorzystać do rozszerzania i ulepszania offline'owych zbiorów testowych. Z kolei agentów osiągających dobre wyniki w testach offline można wdrażać z większą pewnością i monitorować online. 

Wiele zespołów stosuje następujący cykl: 

_ewaluacja offline —> wdrożenie —> monitorowanie online —> gromadzenie nowych przypadków niepowodzeń —> dodawanie ich do offline'owego zbioru danych —> udoskonalanie agenta —> powtórzenie cyklu_.

## Typowe problemy

Podczas wdrażania agentów AI w środowisku produkcyjnym możesz napotkać różne wyzwania. Oto kilka typowych problemów i możliwych rozwiązań:

| **Problem**    | **Możliwe rozwiązanie**   |
| ------------- | ------------------ |
| Agent AI nie wykonuje zadań w sposób spójny | - Udoskonal prompt przekazywany agentowi AI; jasno określ cele.<br>- Sprawdź, czy podział zadań na podzadania i powierzenie ich kilku agentom może pomóc. |
| Agent AI wpada w niekończące się pętle  | - Określ jasne warunki i kryteria zakończenia, aby agent wiedział, kiedy przerwać proces.<br>- W przypadku złożonych zadań wymagających rozumowania i planowania użyj większego modelu wyspecjalizowanego w zadaniach związanych z rozumowaniem. |
| Wywołania narzędzi przez agenta AI nie działają prawidłowo   | - Przetestuj i sprawdź wyniki działania narzędzia poza systemem agenta.<br>- Udoskonal zdefiniowane parametry, prompty i nazwy narzędzi.  |
| System wieloagentowy nie działa w sposób spójny | - Udoskonal prompty przekazywane poszczególnym agentom, aby były konkretne i różniły się od siebie.<br>- Zbuduj system hierarchiczny, w którym agent „routingowy” lub kontroler określa, który agent jest odpowiedni. |

Wiele z tych problemów można skuteczniej identyfikować dzięki obserwowalności. Omówione wcześniej ślady i metryki pomagają dokładnie wskazać, w którym miejscu przepływu pracy agenta pojawiają się problemy, dzięki czemu debugowanie i optymalizacja są znacznie wydajniejsze.

## Zarządzanie kosztami

Oto kilka strategii zarządzania kosztami wdrażania agentów AI w środowisku produkcyjnym:

**Korzystanie z mniejszych modeli:** małe modele językowe (SLM) mogą dobrze sprawdzać się w niektórych zastosowaniach agentowych i znacznie obniżyć koszty. Jak wspomniano wcześniej, najlepszym sposobem na sprawdzenie, jak dobrze SLM sprawdzi się w danym przypadku użycia, jest zbudowanie systemu ewaluacji pozwalającego określić i porównać jego wydajność z większymi modelami. Warto używać SLM-ów do prostszych zadań, takich jak klasyfikacja intencji czy ekstrakcja parametrów, a większe modele pozostawić do złożonego wnioskowania.

**Korzystanie z modelu routera:** Podobną strategią jest korzystanie z różnych modeli o różnych rozmiarach. Możesz użyć LLM-a,/SLM-a lub funkcji bezserwerowej do kierowania żądań na podstawie ich złożoności do najlepiej dopasowanych modeli. Pomoże to również obniżyć koszty, a zarazem zapewnić odpowiednią wydajność przy właściwych zadaniach. Na przykład proste zapytania można kierować do mniejszych, szybszych modeli, a kosztownych, dużych modeli używać wyłącznie do złożonych zadań wymagających wnioskowania.

**Buforowanie odpowiedzi:** Dobrym sposobem na ograniczenie liczby podobnych żądań jest identyfikowanie typowych próśb i zadań oraz udzielanie odpowiedzi, zanim trafią do systemu agentowego. Możesz nawet wdrożyć przepływ, który za pomocą prostszych modeli AI określi podobieństwo danego żądania do żądań zapisanych w pamięci podręcznej. Ta strategia może znacznie obniżyć koszty w przypadku często zadawanych pytań lub typowych przepływów pracy.

## Zobaczmy, jak to działa w praktyce

Aby uruchomić [notatnik ewaluacyjny Foundry](./code_samples/10-python-agent-framework.ipynb), wykonaj [konfigurację kursu](../00-course-setup/README.md#verify-your-setup). Ewaluator korzysta z tego samego wdrożenia modelu i nie wymaga zewnętrznej usługi telemetrycznej.

W [przykładowym notatniku w tej sekcji](./code_samples/10-expense_claim-demo.ipynb)zobaczymy przykłady wykorzystania narzędzi obserwowalności do monitorowania i ewaluacji naszego agenta.


### Masz więcej pytań o agentów AI w środowisku produkcyjnym?

Dołącz do [serwera Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) aby spotkać innych uczestników, wziąć udział w konsultacjach i uzyskać odpowiedzi na pytania dotyczące agentów AI.

## Gotowi do wdrożenia?

Wiesz już, jak obserwować agenta za pomocą śladów, spanów i metryk oraz jak przeprowadzać jego ewaluację offline i online. Te zagadnienia będą rozwijane w kolejnych lekcjach, w tym w lekcji 16 poświęconej wdrażaniu na dużą skalę. Jeśli szukasz osobnego, kompleksowego kursu, który łączy praktyki produkcyjne w pracy nad jednym agentem, zapoznaj się z:

**[Tworzenie agentów AI od podstaw do wdrożenia produkcyjnego](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** to kurs, który należy realizować po kolei, pracując na jednym przykładzie: agencie do **wdrażania programistów**. . Przeprowadza on tego agenta przez cały cykl życia:

- **Projektowanie**, a następnie **budowanie** z użyciem Microsoft Agent Framework.
- **Ewaluacja** w Microsoft Foundry z zastosowaniem omówionych w tej lekcji metod ewaluacji offline i online.
- **Wdrożenie** jako hostowany agent oraz przygotowanie go do środowiska produkcyjnego: zarządzanie, pamięć, zestaw narzędzi oparty na MCP i A2A.

Ten kurs omawia zagadnienia związane ze środowiskiem produkcyjnym w wielu lekcjach, natomiast kurs „Od podstaw do wdrożenia produkcyjnego” łączy je w kompleksową ścieżkę pracy nad jednym agentem.

## Poprzednia lekcja

[Wzorzec projektowy metapoznania](../09-metacognition/README.md)

## Następna lekcja

[Protokoły agentowe](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->