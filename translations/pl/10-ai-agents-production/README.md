# Agenci AI w środowisku produkcyjnym: obserwowalność i ewaluacja

[![Agenci AI w środowisku produkcyjnym](../../../translated_images/pl/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

W miarę jak agenci AI przechodzą od prototypów eksperymentalnych do zastosowań w świecie rzeczywistym, coraz ważniejsza staje się możliwość zrozumienia ich zachowania, monitorowania wydajności i systematycznej oceny wyników.

## Cele nauki

Po ukończeniu tej lekcji będziesz wiedzieć, jak/rozumieć:
- Podstawowe pojęcia związane z obserwowalnością i ewaluacją agentów
- Techniki poprawy wydajności, kosztów i skuteczności agentów
- Co i jak systematycznie oceniać w agentach AI
- Jak kontrolować koszty wdrażania agentów AI w środowisku produkcyjnym
- Jak instrumentować agentów utworzonych za pomocą Microsoft Agent Framework

Celem jest wyposażenie Cię w wiedzę niezbędną do przekształcenia agentów będących „czarnymi skrzynkami” w przejrzyste, łatwe w zarządzaniu i godne zaufania systemy.

_**Uwaga:** Ważne jest wdrażanie bezpiecznych i godnych zaufania agentów AI. Zajrzyj również do lekcji [Tworzenie godnych zaufania agentów AI](../06-building-trustworthy-agents/README.md) na ten temat._

## Ślady i spany

Narzędzia do obserwowalności, takie jak [Langfuse](https://langfuse.com/) lub [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) zazwyczaj przedstawiają przebiegi agentów jako ślady i spany.

- **Ślad** przedstawia kompletne zadanie agenta od początku do końca (na przykład obsługę zapytania użytkownika).
- **Spany** to poszczególne kroki w ramach śladu (na przykład wywołanie modelu językowego lub pobranie danych).

![Drzewo śladu w Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Bez obserwowalności agent AI może przypominać „czarną skrzynkę” — jego stan wewnętrzny i sposób rozumowania są nieprzejrzyste, co utrudnia diagnozowanie problemów i optymalizację wydajności. Obserwowalność zmienia agentów w „szklane skrzynki”, zapewniając przejrzystość niezbędną do budowania zaufania i upewnienia się, że działają zgodnie z założeniami. 

## Dlaczego obserwowalność ma znaczenie w środowisku produkcyjnym

Przeniesienie agentów AI do środowiska produkcyjnego wiąże się z nowymi wyzwaniami i wymaganiami. Obserwowalność przestaje być „miłym dodatkiem” i staje się kluczową funkcją:

*   **Debugowanie i analiza przyczyn źródłowych**: Gdy agent zawiedzie lub wygeneruje nieoczekiwany wynik, narzędzia do obserwowalności udostępniają ślady, które pozwalają wskazać źródło błędu. Jest to szczególnie ważne w przypadku złożonych agentów, które mogą obejmować wiele wywołań LLM, interakcje z narzędziami i logikę warunkową.
*   **Zarządzanie opóźnieniami i kosztami**: Agenci AI często korzystają z LLM i innych zewnętrznych interfejsów API, których użycie jest rozliczane za token lub wywołanie. Obserwowalność umożliwia precyzyjne śledzenie tych wywołań i pomaga zidentyfikować operacje, które są nadmiernie powolne lub kosztowne. Dzięki temu zespoły mogą optymalizować prompty, wybierać wydajniejsze modele lub przeprojektowywać przepływy pracy, aby kontrolować koszty operacyjne i zapewnić użytkownikom dobre doświadczenia.
*   **Zaufanie, bezpieczeństwo i zgodność**: W wielu zastosowaniach ważne jest, aby agenci działali bezpiecznie i etycznie. Obserwowalność zapewnia ścieżkę audytu działań i decyzji agenta. Można jej użyć do wykrywania problemów, takich jak wstrzykiwanie promptów, generowanie szkodliwych treści lub niewłaściwe obchodzenie się z danymi osobowymi umożliwiającymi identyfikację (PII). Możesz na przykład przejrzeć ślady, aby zrozumieć, dlaczego agent udzielił określonej odpowiedzi lub użył konkretnego narzędzia.
*   **Ciągłe doskonalenie**: Dane z obserwowalności stanowią podstawę iteracyjnego procesu rozwoju. Monitorując działanie agentów w rzeczywistych warunkach, zespoły mogą zidentyfikować obszary wymagające poprawy, zebrać dane do dostrajania modeli i zweryfikować wpływ wprowadzonych zmian. Tworzy to pętlę sprzężenia zwrotnego, w której wnioski z ewaluacji online w środowisku produkcyjnym wspierają eksperymenty i udoskonalenia offline, prowadząc do stopniowej poprawy działania agentów.

## Kluczowe metryki do śledzenia

Aby monitorować i zrozumieć zachowanie agenta, należy śledzić różne metryki i sygnały. Konkretne metryki mogą się różnić w zależności od przeznaczenia agenta, ale niektóre z nich mają uniwersalne znaczenie.

Oto kilka najczęściej monitorowanych przez narzędzia do obserwowalności metryk:

**Opóźnienie:** Jak szybko odpowiada agent? Długi czas oczekiwania negatywnie wpływa na doświadczenia użytkowników. Mierz opóźnienia dla zadań i poszczególnych kroków, śledząc przebiegi agenta. Na przykład działanie agenta, który potrzebuje 20 sekund na wszystkie wywołania modelu, można przyspieszyć, używając szybszego modelu lub wykonując wywołania modeli równolegle.

**Koszty:** Ile kosztuje pojedynczy przebieg agenta? Wywołania LLM używane przez agentów AI są rozliczane za token, a zewnętrzne interfejsy API — za wywołanie. Częste używanie narzędzi lub wiele promptów może szybko zwiększyć koszty. Jeśli na przykład agent wywołuje LLM pięć razy, aby nieznacznie poprawić jakość, należy ocenić, czy koszt jest uzasadniony, czy też można ograniczyć liczbę wywołań lub użyć tańszego modelu. Monitorowanie w czasie rzeczywistym może również pomóc wykryć nieoczekiwane skoki kosztów (np. błędy powodujące nadmierną liczbę wywołań API).

**Błędy żądań:** Ile żądań zakończyło się niepowodzeniem? Mogą to być błędy interfejsu API lub nieudane wywołania narzędzi. Aby zwiększyć odporność agenta na takie problemy w środowisku produkcyjnym, możesz skonfigurować mechanizmy awaryjne lub ponawianie prób. Na przykład jeśli dostawca LLM A nie działa, możesz przełączyć się na dostawcę LLM B jako rozwiązanie zapasowe.

**Opinie użytkowników:** Bezpośrednie oceny użytkowników dostarczają cennych informacji. Mogą to być jawne oceny (👍 pozytywna ocena/👎 negatywna ocena, ⭐ od 1 do 5 gwiazdek) lub komentarze tekstowe. Powtarzające się negatywne opinie powinny zwrócić Twoją uwagę, ponieważ oznaczają, że agent nie działa zgodnie z oczekiwaniami. 

**Pośrednie opinie użytkowników:** Zachowania użytkowników dostarczają pośrednich informacji zwrotnych, nawet bez jawnych ocen. Mogą to być natychmiastowe przeformułowanie pytania, ponowne zadawanie tych samych pytań lub kliknięcie przycisku ponowienia. Jeśli na przykład zauważysz, że użytkownicy wielokrotnie zadają to samo pytanie, oznacza to, że agent nie działa zgodnie z oczekiwaniami.

**Dokładność:** Jak często agent generuje poprawne lub pożądane wyniki? Definicje dokładności są różne (np. poprawność rozwiązywania problemów, dokładność wyszukiwania informacji, satysfakcja użytkownika). Pierwszym krokiem jest określenie, jak wygląda sukces w przypadku Twojego agenta. Dokładność możesz śledzić za pomocą automatycznych kontroli, wyników ewaluacji lub etykiet określających ukończenie zadania. Możesz na przykład oznaczać ślady jako „powodzenie” lub „niepowodzenie”. 

**Automatyczne metryki ewaluacji:** Możesz również skonfigurować automatyczne ewaluacje. Możesz na przykład użyć LLM do oceny wyników agenta, np. pod kątem ich przydatności i dokładności. Istnieje też kilka bibliotek open source, które pomagają oceniać różne aspekty działania agenta. Np. [RAGAS](https://docs.ragas.io/) w przypadku agentów RAG lub [LLM Guard](https://github.com/protectai/llm-guard) do wykrywania szkodliwego języka lub wstrzykiwania promptów. 

W praktyce połączenie tych metryk zapewnia najlepszy ogląd kondycji agenta AI. W tym rozdziale [przykładowy notatnik](./code_samples/10-expense_claim-demo.ipynb), pokażemy, jak te metryki wyglądają na rzeczywistych przykładach, ale najpierw przyjrzymy się typowemu przepływowi pracy związanej z ewaluacją.

## Instrumentowanie agenta

Aby zbierać dane śledzenia, musisz instrumentować swój kod. Celem jest instrumentowanie kodu agenta tak, by emitował ślady i metryki, które platforma do obserwowalności może przechwytywać, przetwarzać i wizualizować.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) stało się standardem branżowym w dziedzinie obserwowalności LLM. Zapewnia zestaw interfejsów API, zestawów SDK i narzędzi do generowania, zbierania i eksportowania danych telemetrycznych. 

Istnieje wiele bibliotek instrumentacyjnych, które opakowują istniejące frameworki agentów i ułatwiają eksportowanie spanów OpenTelemetry do narzędzi do obserwowalności. Microsoft Agent Framework natywnie integruje się z OpenTelemetry. Poniżej znajduje się przykład instrumentowania agenta MAF:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

W [przykładowym notatniku](./code_samples/10-expense_claim-demo.ipynb) z tego rozdziału pokazano, jak instrumentować agenta MAF.

**Ręczne tworzenie spanów:** Biblioteki instrumentacyjne zapewniają dobrą podstawę, ale często potrzebne są bardziej szczegółowe lub niestandardowe informacje. Możesz ręcznie tworzyć spany, aby dodawać własną logikę aplikacji. Co ważniejsze, można wzbogacać nimi spany utworzone automatycznie lub ręcznie, dodając niestandardowe atrybuty (znane również jako tagi lub metadane). Atrybuty te mogą obejmować dane specyficzne dla firmy, obliczenia pośrednie lub dowolny kontekst przydatny podczas debugowania lub analizy, taki jak `user_id`, `session_id`, lub `model_version`.

Przykład ręcznego tworzenia śladów i spanów za pomocą [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Ewaluacja agentów

Obserwowalność dostarcza nam metryk, natomiast ewaluacja polega na analizie tych danych (i przeprowadzaniu testów) w celu ustalenia, jak dobrze działa agent AI i jak można go ulepszyć. Innymi słowy, gdy masz już ślady i metryki, jak wykorzystać je do oceny agenta i podejmowania decyzji? 

Regularna ewaluacja jest ważna, ponieważ agenci AI często działają niedeterministycznie i mogą się zmieniać (wskutek aktualizacji lub zmiany zachowania modelu) — bez ewaluacji nie dowiesz się, czy Twój „inteligentny agent” dobrze wykonuje swoje zadania, czy też jego działanie się pogorszyło.

Istnieją dwie kategorie ewaluacji agentów AI: **ewaluacja online** oraz **ewaluacja offline**. Obie są wartościowe i wzajemnie się uzupełniają. Zwykle zaczynamy od ewaluacji offline, ponieważ jest to minimalny niezbędny krok przed wdrożeniem dowolnego agenta.

### Ewaluacja offline

![Elementy zestawu danych w Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Polega ona na ocenie agenta w kontrolowanym środowisku, zazwyczaj z użyciem zestawów danych testowych, a nie zapytań od użytkowników na żywo. Korzystasz z przygotowanych zestawów danych, dla których znasz oczekiwane wyniki lub poprawne zachowanie, a następnie uruchamiasz na nich agenta. 

Jeśli na przykład tworzysz agenta rozwiązującego matematyczne zadania tekstowe, możesz mieć [testowy zestaw danych](https://huggingface.co/datasets/openai/gsm8k) zawierający 100 zadań ze znanymi odpowiedziami. Ewaluację offline często przeprowadza się podczas tworzenia oprogramowania (i może ona stanowić część potoków CI/CD) służących do weryfikowania ulepszeń lub zapobiegania regresjom. Jej zaletą jest to, że jest **powtarzalna i pozwala uzyskać jednoznaczne metryki dokładności, ponieważ dysponujesz wartościami referencyjnymi**. Możesz również symulować zapytania użytkowników i porównywać odpowiedzi agenta z idealnymi odpowiedziami albo korzystać z opisanych powyżej automatycznych metryk. 

Kluczowym wyzwaniem związanym z ewaluacją offline jest zapewnienie, że testowy zestaw danych jest kompleksowy i pozostaje aktualny — agent może dobrze działać na stałym zestawie testowym, ale napotkać w środowisku produkcyjnym zupełnie inne zapytania. Dlatego należy aktualizować zestawy testowe o nowe przypadki brzegowe i przykłady odzwierciedlające sytuacje z życia wzięte. Warto łączyć niewielkie zestawy „testów dymnych” z większymi zestawami ewaluacyjnymi: małe zestawy do szybkich kontroli, a większe do szerszej oceny wydajności.

### Ewaluacja online 

![Przegląd metryk obserwowalności](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Oznacza to ocenę agenta w środowisku produkcyjnym, czyli podczas rzeczywistego użytkowania. Ewaluacja online obejmuje monitorowanie działania agenta w interakcjach z prawdziwymi użytkownikami i ciągłą analizę wyników. 

Możesz na przykład śledzić współczynniki powodzenia, oceny satysfakcji użytkowników lub inne metryki dotyczące rzeczywistego ruchu. Zaletą ewaluacji online jest to, że **pozwala dostrzec rzeczy, których możesz nie przewidzieć w warunkach laboratoryjnych** — możesz obserwować zmiany działania modelu w czasie (jeśli skuteczność agenta spada wraz ze zmianą wzorców danych wejściowych) oraz wykrywać nieoczekiwane zapytania lub sytuacje, których nie było w danych testowych. Zapewnia to rzeczywisty obraz zachowania agenta w praktyce. 

Ewaluacja online często obejmuje zbieranie pośrednich i jawnych opinii użytkowników, o których była mowa, a także ewentualne przeprowadzanie testów w trybie shadow lub testów A/B (, w których nowa wersja agenta działa równolegle ze starą, aby umożliwić ich porównanie). Wyzwaniem jest uzyskanie wiarygodnych etykiet lub ocen dla interakcji na żywo — może być konieczne poleganie na opiniach użytkowników lub metrykach dalszych etapów (takich jak kliknięcie wyniku przez użytkownika). 

### Łączenie obu podejść

Ewaluacja online i offline nie wykluczają się wzajemnie — doskonale się uzupełniają. Wnioski z monitorowania online (np. nowe rodzaje zapytań użytkowników, przy których agent działa słabo) można wykorzystać do rozszerzania i ulepszania zestawów danych testowych offline. Z kolei agentów, którzy dobrze wypadają w testach offline, można z większą pewnością wdrażać i monitorować online. 

Wiele zespołów stosuje pętlę: 

_ewaluacja offline —> wdrożenie —> monitorowanie online —> zbieranie nowych przypadków niepowodzeń —> dodawanie ich do zestawu danych offline —> udoskonalanie agenta —> powtórzenie_.

## Typowe problemy

Podczas wdrażania agentów AI w środowisku produkcyjnym możesz napotkać różne wyzwania. Oto kilka typowych problemów i możliwych rozwiązań:

| **Problem**    | **Możliwe rozwiązanie**   |
| ------------- | ------------------ |
| Agent AI nie wykonuje zadań w sposób spójny | - Udoskonal prompt przekazany agentowi AI; jasno określ cele.<br>- Ustal, czy podział zadań na podzadania i przydzielenie ich wielu agentom może pomóc. |
| Agent AI wpada w ciągłe pętle  | - Określ jasne warunki zakończenia, aby agent wiedział, kiedy przerwać działanie.<br>- W przypadku złożonych zadań wymagających rozumowania i planowania użyj większego modelu wyspecjalizowanego w zadaniach związanych z rozumowaniem. |
| Wywołania narzędzi przez agenta AI nie działają prawidłowo   | - Przetestuj i zweryfikuj wyniki narzędzia poza systemem agenta.<br>- Udoskonal zdefiniowane parametry, prompty i nazewnictwo narzędzi.  |
| System wieloagentowy nie działa w sposób spójny | - Udoskonal prompty przekazywane poszczególnym agentom, aby były konkretne i różniły się od siebie.<br>- Zbuduj system hierarchiczny, używając agenta „kierującego ruchem” lub agenta-kontrolera, który określi, który agent jest odpowiedni. |

Wiele z tych problemów można skuteczniej wykrywać dzięki wdrożonej obserwowalności. Omówione wcześniej ślady i metryki pomagają dokładnie wskazać, w którym miejscu przepływu pracy agenta występują problemy, znacznie usprawniając debugowanie i optymalizację.

## Zarządzanie kosztami

Oto kilka strategii kontrolowania kosztów wdrażania agentów AI w środowisku produkcyjnym:

**Korzystanie z mniejszych modeli:** małe modele językowe (SLM) mogą dobrze sprawdzać się w niektórych zastosowaniach agentowych i znacznie obniżyć koszty. Jak wspomniano wcześniej, najlepszym sposobem na sprawdzenie, jak dobrze SLM sprawdzi się w danym zastosowaniu, jest zbudowanie systemu ewaluacji, który pozwoli określić i porównać jego skuteczność ze skutecznością większych modeli. Warto używać SLM do prostszych zadań, takich jak klasyfikacja intencji lub ekstrakcja parametrów, a większe modele pozostawić do złożonego wnioskowania.

**Korzystanie z modelu routera:** Podobną strategią jest użycie różnych modeli o różnych rozmiarach. Możesz użyć modelu LLM/SLM lub funkcji bezserwerowej do kierowania żądań do najlepiej dopasowanych modeli na podstawie ich złożoności. Pozwoli to również obniżyć koszty, a zarazem zapewnić odpowiednią skuteczność w przypadku właściwych zadań. Na przykład kieruj proste zapytania do mniejszych, szybszych modeli, a kosztownych, dużych modeli używaj tylko do złożonych zadań wymagających wnioskowania.

**Buforowanie odpowiedzi:** Rozpoznawanie częstych zapytań i zadań oraz udostępnianie odpowiedzi, zanim trafią do systemu agentowego, to dobry sposób na ograniczenie liczby podobnych żądań. Możesz nawet wdrożyć przepływ, który za pomocą prostszych modeli AI określa podobieństwo danego żądania do żądań zapisanych w pamięci podręcznej. Ta strategia może znacznie obniżyć koszty w przypadku często zadawanych pytań lub typowych przepływów pracy.

## Zobaczmy, jak to działa w praktyce

Aby uruchomić [notatnik ewaluacyjny Foundry](./code_samples/10-python-agent-framework.ipynb), wykonaj [konfigurację kursu](../00-course-setup/README.md#verify-your-setup). Ewaluator korzysta z tego samego wdrożenia modelu i nie wymaga zewnętrznej usługi telemetrycznej.

W [przykładowym notatniku w tej sekcji](./code_samples/10-expense_claim-demo.ipynb)zobaczymy przykłady wykorzystania narzędzi obserwowalności do monitorowania i ewaluacji naszego agenta.


### Masz więcej pytań o agentów AI w środowisku produkcyjnym?

Dołącz do [serwera Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) , aby poznać innych uczestników, wziąć udział w konsultacjach i uzyskać odpowiedzi na pytania dotyczące agentów AI.

## Gotowi do wdrożenia?

Wiesz już, jak obserwować agenta za pomocą śladów, zakresów i metryk oraz jak przeprowadzać jego ewaluację offline i online. Te zagadnienia są rozwijane w kolejnych lekcjach, w tym w lekcji 16 poświęconej wdrażaniu na dużą skalę. Jeśli szukasz osobnego, kompleksowego kursu, który pokazuje praktyki produkcyjne na przykładzie jednego agenta, zapoznaj się z kursem:

**[Tworzenie agentów AI od zera do środowiska produkcyjnego](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** jest przeznaczony do realizacji po kolei na przykładzie jednego agenta: **agenta wdrażania programistów**. Przeprowadza tego agenta przez cały cykl życia:

- **projektowanie**, następnie **tworzenie** za pomocą Microsoft Agent Framework.
- **Ewaluacja** w Microsoft Foundry z zastosowaniem omówionych w tej lekcji koncepcji ewaluacji offline i online.
- **Wdrożenie** jako hostowanego agenta i przygotowanie go do środowiska produkcyjnego: ład, pamięć, zestaw narzędzi oparty na MCP oraz A2A.

Ten kurs przedstawia koncepcje związane ze środowiskiem produkcyjnym w kilku lekcjach, a Zero To Production łączy je w kompleksową ścieżkę, której bohaterem jest jeden agent.

## Poprzednia lekcja

[Wzorzec projektowy metapoznania](../09-metacognition/README.md)

## Następna lekcja

[Protokoły agentowe](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->