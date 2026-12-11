# Wdrażanie skalowalnych agentów za pomocą Microsoft Foundry

![Wdrażanie skalowalnych agentów](../../../translated_images/pl/lesson-16-thumbnail.d78cace536bc5d50.webp)

Do tej pory w kursie tworzyłeś agentów działających na Twoim laptopie, w notatniku, sterowanych przez `az login` i kilka zmiennych środowiskowych. To dokładnie właściwy sposób nauki. Nie jest to jednak właściwy sposób na uruchomienie agenta, od którego o 3 nad ranem zależą tysiące klientów.

Ta lekcja dotyczy różnicy między „działa na moim komputerze” a „działa niezawodnie i przystępnie cenowo w środowisku produkcyjnym”. Zniwelujemy tę różnicę, korzystając z **Microsoft Foundry** oraz **Microsoft Foundry Agent Service**, i zrobimy to, tworząc prawdziwego agenta obsługi klienta wyposażonego w narzędzia, wyszukiwanie, pamięć, ewaluację i monitorowanie.

## Wprowadzenie

W tej lekcji omówimy:

- Różnicę między **prototypowym agentem** a **wdrożonym agentem**, oraz to, dlaczego przejście między nimi dotyczy przede wszystkim wszystkiego, co znajduje się *wokół* modelu.
- **Wzorce wdrażania** agentów: hostowani po stronie klienta, hostowani jako usługa (agenci hostowani), a także koordynowani za pomocą przepływów pracy.
- Cykl życia **agenta** w Microsoft Foundry — tworzenie, wersjonowanie, wdrażanie, ewaluacja, obserwacja i wycofywanie.
- **Strategie skalowania**: kierowanie do modeli, buforowanie, współbieżność i projektowanie bezstanowe.
- **Obserwowalność** z użyciem OpenTelemetry i śledzenia w Foundry.
- **Optymalizacja kosztów** dzięki doborowi modeli, kierowaniu do nich i bramkom ewaluacyjnym.
- **Zagadnienia dotyczące przedsiębiorstw**: ład, zatwierdzanie przez człowieka i bezpieczne uruchamianie serwerów MCP w środowisku produkcyjnym.

## Cele nauki

Po ukończeniu tej lekcji będziesz wiedzieć, jak:

- Wybrać właściwy wzorzec wdrażania dla danego obciążenia agenta.
- Wdrożyć agenta w Microsoft Foundry Agent Service, aby był wersjonowany, zarządzany i obserwowalny.
- Oprzyrządować agenta na potrzeby śledzenia i skonfigurować potok ewaluacyjny uruchamiany przed każdym wydaniem.
- Zastosować kierowanie do modeli i buforowanie, aby kontrolować opóźnienia i koszty przy dużej skali.
- Dodać bramkę zatwierdzania przez człowieka dla działań wysokiego ryzyka i bezpiecznie zintegrować serwer MCP w środowisku produkcyjnym.

## Wymagania wstępne

Zakładamy, że ukończyłeś wcześniejsze lekcje i swobodnie posługujesz się następującymi zagadnieniami:

- Tworzenie agentów za pomocą [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (lekcja 14).
- [Korzystanie z narzędzi](../04-tool-use/README.md) (lekcja 4) oraz [agentic RAG](../05-agentic-rag/README.md) (lekcja 5).
- [Pamięć agentów](../13-agent-memory/README.md) (lekcja 13) oraz [Protokoły agentów / MCP](../11-agentic-protocols/README.md) (lekcja 11).
- [Obserwowalność i ewaluacja](../10-ai-agents-production/README.md) (lekcja 10) — ta lekcja bezpośrednio na niej bazuje.

Potrzebne będą również:

- Subskrypcja **Azure** oraz **projekt Microsoft Foundry** z co najmniej jednym wdrożonym modelem czatu.
- Interfejs **Azure CLI** zalogowany w katalogu projektu, z rolą **Foundry User** w projekcie. Wykonaj [instrukcje konfiguracji kursu i weryfikacji logowania](../00-course-setup/README.md#verify-your-setup).
- Python 3.12 lub nowszy oraz pakiety z repozytorium [`requirements.txt`](../../../requirements.txt).

Jedno wdrożenie i dane zasad przechowywane w pamięci wystarczą do wykonania całego notatnika. Aby wypróbować dwa poziomy kierowania, ustaw `AZURE_AI_SMALL_MODEL` i `AZURE_AI_LARGE_MODEL` na rzeczywiste nazwy wdrożeń w tym samym projekcie. Jeśli chcesz opcjonalnie użyć Azure AI Search, podaj oba `AZURE_SEARCH_SERVICE_ENDPOINT` oraz klucz zapytań tylko do odczytu w `AZURE_SEARCH_API_KEY`. Istniejący indeks (`contoso-policies`, lub `AZURE_SEARCH_INDEX_NAME`) musi zawierać tekst zasad, który można wyszukiwać, i zwracać go w polu `content` . Notatnik odpytuje indeks, ale go nie tworzy ani nie wypełnia.

## Od prototypu do środowiska produkcyjnego: co naprawdę się zmienia

Prototypowy agent i agent produkcyjny mają tę samą podstawową pętlę — rozumowanie, wywoływanie narzędzi, odpowiadanie. Zmienia się wszystko, co otacza tę pętlę. Model stanowi może 20% agenta produkcyjnego; pozostałe 80% to szkielet operacyjny.

| Aspekt | Prototyp | Środowisko produkcyjne |
| --- | --- | --- |
| **Hosting** | Działa w Twoim notatniku | Działa jako hostowana usługa, z wersjonowaniem i stopniowym wdrażaniem |
| **Tożsamość** | Twój `az login` token | Tożsamość zarządzana z ograniczonym zakresem RBAC |
| **Stan** | Przechowywany w pamięci, tracony po ponownym uruchomieniu | Przechowywany zewnętrznie (magazyn wątków, usługa pamięci) |
| **Błędy** | Widzisz ślad stosu | Ponowienia, mechanizmy awaryjne, kolejka komunikatów utraconych i alerty |
| **Koszt** | „To tylko kilka centów” | Śledzony dla każdego żądania, kierowany, buforowany i ograniczany budżetem |
| **Jakość** | Oceniasz wynik na oko | Automatycznie ewaluowany przed każdym wydaniem |
| **Zaufanie** | Zatwierdzasz każde działanie | Zasady + udział człowieka w pętli przy działaniach ryzykownych |

Miej tę tabelę na uwadze. Każda z poniższych sekcji odpowiada jednemu z jej wierszy.

## Wzorce wdrażania agentów

Będziesz stosować trzy wzorce, często łącząc je ze sobą.

Zanim wybierzesz środowisko uruchomieniowe dla produkcji, porównaj [przegląd typów agentów Microsoft w lekcji 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Wybierz agenta promptowego Foundry, jeśli wystarczą model, instrukcje i narzędzia, albo agenta hostowanego, jeśli potrzebujesz własnego środowiska, stanu, oprogramowania pośredniczącego lub orkiestracji wielu agentów. Agent promptowy z mechanizmem Microsoft Copilot (wersja zapoznawcza) umożliwia zarządzane, wieloetapowe korzystanie z plików, narzędzi i umiejętności, ale Microsoft nie zaleca używania tej wersji zapoznawczej w obciążeniach produkcyjnych. Mechanizm ten jest wyborem środowiska uruchomieniowego dla agenta promptowego, a nie odrębnym typem agenta.

### 1. Agenci hostowani po stronie klienta

Obiekt agenta działa wewnątrz *procesu* Twojej aplikacji. Twój kod wywołuje bezpośrednio dostawcę modelu; pętla rozumowania działa w Twojej usłudze. Tak właśnie działały wszystkie wcześniejsze lekcje.

- **Stosuj, gdy** potrzebujesz pełnej kontroli nad pętlą, własnego oprogramowania pośredniczącego lub osadzasz agenta w istniejącym zapleczu.
- **Kompromis**: samodzielnie odpowiadasz za skalowanie, stan i odporność.

### 2. Agenci hostowani (Foundry Agent Service)

Spakuj własny kod agenta i jego środowisko w kontenerze. Twój kod odpowiada za pętlę rozumowania i orkiestrację; Foundry uruchamia kontener i udostępnia punkt końcowy, tożsamość, skalowanie oraz obserwowalność. Różni się to od agenta promptowego, w przypadku którego Foundry odpowiada również za orkiestrację.

- **Stosuj, gdy** potrzebujesz własnego środowiska, stanu, oprogramowania pośredniczącego lub orkiestracji wielu agentów z hostingiem zarządzanym przez Foundry.
- **Kompromis**: nadal utrzymujesz logikę agenta i jego zależności, mimo że hostingiem zarządza Foundry.

### 3. Przepływy pracy agentów

Wielu agentów (i narzędzia) łączy się w graf z jawnym przepływem sterowania — krokami sekwencyjnymi, rozgałęzieniami, węzłami zatwierdzania przez człowieka oraz trwałymi punktami kontrolnymi, które mogą wstrzymać i wznowić działanie. To możliwości **Workflows** Microsoft Agent Framework zastosowane do wdrożeń na dużą skalę.

- **Stosuj, gdy** pojedyncze zadanie obejmuje kilka wyspecjalizowanych agentów lub wymaga etapu zatwierdzania w trakcie realizacji.
- **Kompromis**: więcej elementów do obsługi; wymagana jest obserwowalność na poziomie orkiestracji.

```mermaid
flowchart TB
    subgraph P1[Client-Hosted]
        A1[Your App Process] --> M1[Model Provider]
    end
    subgraph P2[Hosted Agent]
        A2[Thin Client] --> F2[Foundry Agent Service]
        F2 --> M2[Your Container: Agent Loop + Model and Tool Calls]
    end
    subgraph P3[Agent Workflow]
        A3[Orchestrator] --> S1[Triage Agent]
        S1 --> S2[Resolver Agent]
        S2 --> H[Human Approval Node]
        H --> S3[Action Agent]
    end
```

## Cykl życia agenta w Microsoft Foundry

Wdrożenie agenta nie jest jednorazowym `push`. To pętla, bardzo podobna do cyklu wydania oprogramowania, bo właśnie tym jest.

```mermaid
flowchart LR
    Create[Create / Author] --> Version[Version]
    Version --> Evaluate[Evaluate offline]
    Evaluate -->|passes gate| Deploy[Deploy hosted]
    Evaluate -->|fails gate| Create
    Deploy --> Observe[Observe online]
    Observe --> Improve[Collect failures]
    Improve --> Create
    Deploy --> Retire[Retire old version]
```

Kluczowa idea, zaczerpnięta z [lekcji 10](../10-ai-agents-production/README.md): **ewaluacja offline jest bramką, a nie dodatkiem.** Nowa wersja agenta nie zostanie wydana, dopóki nie spełni progów ewaluacji. Obserwowalność online pozwala następnie uwzględniać rzeczywiste awarie w zestawie testów offline. Na tym polega cały cykl.

## Strategie skalowania

Skalowanie agenta różni się od skalowania bezstanowego interfejsu API, ponieważ każde żądanie może wywołać wiele kosztownych wywołań modeli i narzędzi. Większość obciążenia można obsłużyć za pomocą czterech technik.

**Bezstanowa obsługa żądań.** Nie przechowuj w pamięci procesu stanu poszczególnych użytkowników. Zapisuj wątki konwersacji w magazynie wątków Foundry lub usłudze pamięci, aby dowolna instancja mogła obsłużyć dowolne żądanie. Dzięki temu możesz skalować poziomo — dodawać instancje bez konieczności utrzymywania sesji na tych samych serwerach.

**Kierowanie do modeli.** Nie każde żądanie wymaga najbardziej zaawansowanego (i najdroższego) modelu. Kieruj proste żądania — klasyfikację intencji i krótkie odpowiedzi faktograficzne — do małego, szybkiego modelu, a duży model rezerwuj do złożonego rozumowania. Funkcja **Model Router** może zrobić to za Ciebie; możesz też samodzielnie zaimplementować prosty klasyfikator. W laboratorium zbudujesz własną wersję.

**Buforowanie odpowiedzi.** Wiele zapytań do pomocy technicznej jest do siebie bardzo podobnych („jak zresetować hasło?”). Buforuj odpowiedzi na częste pytania i udostępniaj je bez wywoływania modelu. Nawet umiarkowana liczba trafień w pamięć podręczną znacząco obniża koszty i opóźnienia.

**Współbieżność i kontrola napływu.** Dostawcy modeli nakładają limity szybkości. Ogranicz współbieżność, ponawiaj próby z wykładniczym opóźnieniem i obsługuj błędy w kontrolowany sposób (zakolejkowana odpowiedź „zajmujemy się tym” jest lepsza niż błąd 500).

```mermaid
flowchart LR
    Q[User query] --> C{Cache hit?}
    C -->|yes| R[Return cached answer]
    C -->|no| Router{Complexity?}
    Router -->|simple| SLM[Small model]
    Router -->|complex| LLM[Large model]
    SLM --> Out[Response]
    LLM --> Out
    Out --> Store[Cache + trace]
```

## Obserwowalność w środowisku produkcyjnym

Nie możesz zarządzać tym, czego nie widzisz. Jak omówiono w lekcji 10, Microsoft Agent Framework natywnie generuje **ślady OpenTelemetry** — każde wywołanie modelu i narzędzia oraz każdy krok orkiestracji staje się zakresem. W środowisku produkcyjnym eksportujesz te zakresy do Microsoft Foundry (lub dowolnego zaplecza zgodnego z OTel) aby móc:

- Śledzić pojedynczą skargę klienta od początku do końca, obejmując każde wywołanie modelu i narzędzia.
- Monitorować opóźnienia p50/i p95 oraz koszt żądania w czasie.
- Wykrywać skoki wskaźnika błędów i anomalie kosztów, zanim zauważą je użytkownicy (lub zespół finansowy) .

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Atrybuty, takie jak `customer.tier` i `routed.model` pozwalają zamienić ścianę śladów w odpowiedzi na konkretne pytania („czy żądania klientów korporacyjnych zbyt często trafiają do małego modelu?”).

## Optymalizacja kosztów

Koszty agentów produkcyjnych wynikają przede wszystkim z tokenów. Oto trzy dźwignie, uporządkowane według wpływu:

1. **Dobierz model do potrzeb.** Mały model, który przechodzi bramkę ewaluacyjną, jest niemal zawsze tańszy niż duży model, który również ją przechodzi. Użyj ewaluacji, aby *wykazać* że mały model jest wystarczająco dobry, zamiast z ostrożności domyślnie wybierać największy model.
2. **Kieruj żądania według złożoności.** Jak wyżej — płać za duży model tylko w przypadku żądań wymagających jego możliwości rozumowania.
3. **Buforuj intensywnie.** Najtańsze wywołanie modelu to takie, którego nie wykonujesz.

Bramki ewaluacyjne i kontrola kosztów to ta sama praktyka oglądana z dwóch stron: ewaluacja określa *minimalny poziom jakości*, a kierowanie i buforowanie pomagają utrzymać *koszt* możliwie blisko tego minimum.

## Zagadnienia dotyczące wdrażania w przedsiębiorstwach

**Ład.** Agenci hostowani dziedziczą ustawienia RBAC, bezpieczeństwo treści i rejestrowanie audytowe z Foundry. Nadaj każdemu agentowi tożsamość zarządzaną z minimalnymi niezbędnymi uprawnieniami — dostępem tylko do odczytu bazy wiedzy, ograniczonym dostępem do interfejsu API systemu obsługi zgłoszeń i niczym więcej.

**Udział człowieka w pętli.** Niektóre działania mają zbyt poważne konsekwencje, by całkowicie je zautomatyzować — zwrot pieniędzy, usunięcie konta czy przekazanie sprawy zespołowi prawnemu. Microsoft Agent Framework obsługuje narzędzia **wymagające zatwierdzenia** : agent proponuje działanie, jego wykonanie zostaje wstrzymane, człowiek zatwierdza je lub odrzuca, a przepływ pracy jest wznawiany. Poznałeś tę podstawową funkcję w [lekcji 6](../06-building-trustworthy-agents/README.md); tutaj wdrażasz ją w praktyce.

**MCP w środowisku produkcyjnym.** [MCP](../11-agentic-protocols/README.md) pozwala agentowi korzystać z narzędzi zewnętrznych za pośrednictwem standardowego interfejsu. W środowisku produkcyjnym traktuj każdy serwer MCP jako niezaufaną granicę: przypnij wersję serwera, uruchamiaj go z tożsamością o ograniczonych uprawnieniach, weryfikuj jego wyniki i nigdy nie udostępniaj mu sekretów. Serwer MCP jest zależnością, a zależności należy aktualizować, audytować i obejmować limitami szybkości.

```mermaid
flowchart TB
    subgraph Dev[Development Architecture]
        D1[Notebook] --> D2[Agent Framework]
        D2 --> D3[Model Provider]
        D2 --> D4[Local tools]
    end
    subgraph Deploy[Deployment Architecture]
        E1[CI pipeline] --> E2[Evaluation gate]
        E2 -->|pass| E3[Foundry Agent Service]
        E3 --> E4[Versioned hosted agent]
    end
    subgraph Run[Runtime Architecture]
        F1[Client app] --> F2[Hosted agent]
        F2 --> F3[Model Router]
        F2 --> F4[Azure AI Search RAG]
        F2 --> F5[Memory service]
        F2 --> F6[MCP tools]
        F2 --> F7[OTel -> Foundry tracing]
        F2 --> F8[Human approval]
    end
```

Te trzy diagramy — tworzenie, wdrażanie i środowisko uruchomieniowe — przedstawiają tego samego agenta na trzech etapach jego życia. W dalszej części laboratorium krok po kroku go zbudujesz.

## Laboratorium praktyczne: gotowy do produkcji agent obsługi klienta

Otwórz [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) i wykonaj wszystkie kroki. Zbudujesz **agenta obsługi klienta Contoso** z uwzględnieniem wszystkich zagadnień produkcyjnych:

1. **Wywoływanie narzędzi** — sprawdzanie statusu zamówień i otwieranie zgłoszeń do pomocy technicznej.
2. **RAG** — odpowiadanie na pytania o zasady na podstawie bazy wiedzy (Azure AI Search, z awaryjnym rozwiązaniem wykorzystującym pamięć operacyjną, dzięki któremu notatnik działa bez zasobu Search).
3. **Pamięć** — zapamiętywanie klienta między kolejnymi turami rozmowy.
4. **Kierowanie do modeli** — klasyfikator złożoności kieruje każde żądanie do małego lub dużego modelu.
5. **Buforowanie odpowiedzi** — powtarzające się pytania są obsługiwane z pamięci podręcznej.
6. **Zatwierdzanie przez człowieka** — zwroty przekraczające ustalony próg wymagają zatwierdzenia przez człowieka.
7. **Potok ewaluacyjny** — niewielki zestaw testów offline ocenia agenta i pełni funkcję bramki wydania.
8. **Obserwowalność** — śledzenie OpenTelemetry dla każdego żądania.

### Przewodnik

Notatnik jest zorganizowany tak, by każdy aspekt produkcyjny stanowił samodzielną, gotową do uruchomienia sekcję. Jego sednem jest procedura obsługi żądań łącząca kierowanie i buforowanie:

```python
async def handle_support_request(query: str, customer_id: str) -> str:
    # 1. Serve from cache when we can.
    cached = response_cache.get(normalize(query))
    if cached:
        return cached

    # 2. Route by complexity to control cost.
    model = "gpt-5-nano" if is_simple(query) else "gpt-5-mini"

    # 3. Run the agent inside a trace span for observability.
    with tracer.start_as_current_span("support_request") as span:
        span.set_attribute("routed.model", model)
        span.set_attribute("customer.id", customer_id)
        response = await support_agent.run(query, model=model)

    # 4. Cache and return.
    response_cache.set(normalize(query), response.text)
    return response.text
```

Bramka ewaluacyjna chroniąca wydanie wygląda następująco:

```python
async def evaluation_gate(agent, test_cases, threshold: float = 0.8) -> bool:
    passed = 0
    for case in test_cases:
        result = await agent.run(case["input"])
        if score_response(result.text, case["expected"]) >= 0.8:
            passed += 1
    pass_rate = passed / len(test_cases)
    print(f"Evaluation pass rate: {pass_rate:.0%} (gate: {threshold:.0%})")
    return pass_rate >= threshold  # only deploy if the gate passes
```

Przeczytaj każdy wiersz — w notatniku celowo zastosowano proste podstawowe elementy, aby nic nie było ukryte za wywołaniem funkcji środowiska.

## Weryfikacja wdrożonego agenta za pomocą testów dymnych

Opisana wyżej bramka ewaluacyjna działa *offline* na obiekcie agenta. Po wdrożeniu agenta jako agenta hostowanego potrzebujesz jeszcze jednej, tańszej kontroli: **czy wdrożony punkt końcowy rzeczywiście odpowiada??**

Wdrożenie zakończone „powodzeniem” dowodzi jedynie, że płaszczyzna sterowania zaakceptowała definicję — nie dowodzi, że agent odpowiada. Brakująca zależność, nieprawidłowe kierowanie do modelu lub wygasłe połączenie mogą sprawić, że wdrożenie będzie oznaczone na zielono, ale nie zwróci żadnego wyniku. Test **dymny** wykrywa takie problemy w kilka sekund przy każdym wdrożeniu, bez kosztów pełnej ewaluacji.

To repozytorium zawiera gotowy do użycia potok testów dymnych oparty na [teście dymnym AI](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Katalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) zawiera prompty i asercje dla agenta pomocy technicznej Contoso (odpowiedzi oparte na politykach, wyszukiwanie zamówień, trzymanie się tematu i ciągłość wątków wieloetapowych). Katalogi agentów z pozostałych lekcji znajdują się obok — zobacz [`tests/README.md`](../tests/README.md).
- **Przepływ pracy** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) loguje się za pomocą Azure OIDC i wysyła każdy prompt metodą POST do punktu końcowego Responses agenta, przerywając zadanie w przypadku niespełnienia dowolnej asercji.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Uruchom go na karcie **Actions** po wdrożeniu agenta, podając punkt końcowy projektu Foundry i nazwę agenta. Tożsamość federacyjna wywołuje punkt końcowy bez modyfikowania agenta: przyznaj jej rolę **Foundry Agent Consumer** dla agenta lub projektu, jeśli chcesz testować wielu agentów. Potraktuj te warstwy jak piramidę: testy dymne (czy agent jest osiągalny i odpowiada?) uruchamiane przy każdym wdrożeniu, ewaluacja offline (czy nadaje się do wdrożenia?) uruchamiana przed promocją, a ewaluacja online (jak agent radzi sobie w praktyce?) uruchamiana w sposób ciągły.

## Sprawdź swoją wiedzę

Sprawdź, czy wszystko rozumiesz, zanim przejdziesz do zadania.

**1. Jaka część agenta produkcyjnego to w przybliżeniu „model”, a co stanowi resztę?**

<details>
<summary>Odpowiedź</summary>

Model stanowi mniejszą część systemu — często szacuje się ją na około 20%. Reszta to szkielet operacyjny: hosting i wersjonowanie, tożsamość i RBAC, stan przechowywany poza agentem, obsługa błędów, śledzenie kosztów, ewaluacja i mechanizmy kontroli z udziałem człowieka. Przejście do środowiska produkcyjnego polega głównie na zbudowaniu wszystkiego *wokół* pętli rozumowania.
</details>

**2. Kiedy warto wybrać agenta hostowanego zamiast agenta hostowanego po stronie klienta?**

<details>
<summary>Odpowiedź</summary>

Wybierz agenta hostowanego, jeśli chcesz zachować własny framework i pętlę rozumowania, a jednocześnie powierzyć Foundry zarządzanie hostingiem kontenera, punktem końcowym, skalowaniem, tożsamością i obserwowalnością. Nadal odpowiadasz za swój kod i zależności. Wybierz hosting po stronie klienta, jeśli kod musi działać w procesie własnej aplikacji; wybierz agenta opartego na promptach, jeśli chcesz powierzyć Foundry również orkiestrację.
</details>

**3. Dlaczego skalowalny agent musi być bezstanowy w pamięci własnego procesu?**

<details>
<summary>Odpowiedź</summary>

Dzięki temu dowolna instancja może obsłużyć dowolne żądanie, co umożliwia skalowanie poziome bez sesji przypisanych na stałe do konkretnej instancji. Stan konwersacji poszczególnych użytkowników jest przechowywany poza agentem — w magazynie wątków lub usłudze pamięci. Gdyby stan znajdował się w pamięci procesu, zostałby utracony po ponownym uruchomieniu, a swobodne rozdzielanie obciążenia byłoby niemożliwe.
</details>

**4. Jaki problem rozwiązuje kierowanie do modeli i jaki ma związek z ewaluacją?**

<details>
<summary>Odpowiedź</summary>

Kierowanie wysyła proste żądania do małego, taniego i szybkiego modelu, a duży model rezerwuje do zadań wymagających rzeczywistego rozumowania, kontrolując w ten sposób zarówno opóźnienia, jak i koszty. Ma to związek z ewaluacją, ponieważ to ewaluacja *potwierdza* że mały model sprawdza się w danej klasie żądań — kierowanie bez ewaluacji to zgadywanie.
</details>

**5. Czym jest „bramka ewaluacyjna” i w którym miejscu cyklu życia się znajduje?**

<details>
<summary>Odpowiedź</summary>

Bramka ewaluacyjna uruchamia zestaw testów offline na nowej wersji agenta i blokuje wdrożenie, jeśli odsetek zaliczonych testów nie przekracza ustalonego progu. Znajduje się w cyklu życia między etapami „wersja” i „wdrożenie”, dzięki czemu jakość jest warunkiem wydania, a nie czymś sprawdzanym dopiero po wdrożeniu.
</details>

**6. Dlaczego serwer MCP należy traktować w środowisku produkcyjnym jako niezaufaną granicę?**

<details>
<summary>Odpowiedź</summary>

Ponieważ jest to zewnętrzna zależność, z której korzysta agent. Należy przypiąć jej wersję, uruchamiać ją z ograniczoną tożsamością, weryfikować jej wyniki, ograniczać liczbę żądań i nigdy nie ujawniać jej sekretów — stosując te same zasady co wobec każdej zależności zewnętrznej. Jej wyniki trafiają do procesu rozumowania agenta, dlatego zaufanie bez weryfikacji stanowi zagrożenie dla bezpieczeństwa.
</details>

**7. Która pojedyncza zmiana zazwyczaj najbardziej obniża koszt agenta produkcyjnego i dlaczego?**

<details>
<summary>Odpowiedź</summary>

Dobór modelu do potrzeb — użycie najmniejszego modelu, który nadal przechodzi bramkę ewaluacyjną. Koszt zależy głównie od liczby tokenów, a mniejszy model spełniający wymagania jakościowe jest niemal zawsze tańszy od większego. Buforowanie i kierowanie do modeli dodatkowo obniżają koszty, ale największy bezpośredni wpływ ma wybór odpowiedniego modelu bazowego.
</details>

**8. Jaką rolę w obserwowalności odgrywają atrybuty spanów, takie jak `customer.tier` i `routed.model` ??**

<details>
<summary>Odpowiedź</summary>

Pozwalają uzyskać odpowiedzi na pytania biznesowe na podstawie surowych śladów. Bez atrybutów widzisz ścianę spanów; dzięki nim możesz zapytać: „Czy klienci korporacyjni zbyt często trafiają do małego modelu?” albo „Który model obsługuje nasze najwolniejsze żądania?”. Atrybuty umożliwiają analizowanie telemetrii według wymiarów istotnych dla Twojej działalności.
</details>

## Zadanie

Weź agenta obsługi klienta z laboratorium i przygotuj go do konkretnego scenariusza: **agent obsługi rozliczeń subskrypcji dla firmy SaaS.**

Twoje rozwiązanie powinno:

1. **Zastąpić narzędzia** narzędziami związanymi z rozliczeniami: `get_subscription_status`, `get_invoice`, oraz `issue_credit` (kredyty powyżej $50 wymagają ludzkiej akceptacji).
2. **Dodać trzy dokumenty RAG** obejmujące zasady zwrotów firmy, cykl rozliczeniowy i zasady anulowania subskrypcji.
3. **Rozszerzyć zestaw ewaluacyjny** do co najmniej ośmiu przypadków, w tym co najmniej dwóch, które *powinny* uruchamiać ścieżkę wymagającą ludzkiej akceptacji, i potwierdzić, że bramka ewaluacyjna prawidłowo zalicza lub odrzuca testy.
4. **Dodać jeden raport kosztów**: po uruchomieniu dziesięciu zróżnicowanych zapytań przez agenta; wyświetlić, ile z nich trafiło do małego modelu, ile do dużego modelu, a ile obsłużono z pamięci podręcznej.

Napisać krótki akapit (w komórce Markdown) wyjaśniający, jaką regułę kierowania do modeli wybrano i jak można ją zweryfikować na rzeczywistym ruchu. Nie ma jednej poprawnej odpowiedzi — ocenie podlega to, czy kwestie produkcyjne zostały ze sobą spójnie powiązane.

## Podsumowanie

W tej lekcji przenieśliśmy agenta z etapu prototypu do środowiska produkcyjnego przy użyciu Microsoft Foundry:

- Przejście do środowiska produkcyjnego polega przede wszystkim na zbudowaniu **szkieletu operacyjnego** wokół modelu — hostingu, tożsamości, stanu, obsługi błędów, kosztów, jakości i zaufania.
- Poznałeś trzy **wzorce wdrażania** — hosting po stronie klienta, agenty hostowane i przepływy pracy agentów — oraz dowiedziałeś się, kiedy sprawdza się każdy z nich.
- Omówiłeś **cykl życia agenta**, i zobaczyłeś, jak ewaluacja **offline pełni rolę bramki wydania** oraz jak obserwowalność online dostarcza informacji o błędach, które wracają do zestawu testów.
- Zastosowałeś **strategie skalowania** — projektowanie bezstanowe, kierowanie do modeli, buforowanie i ograniczanie współbieżności — i powiązałeś je z **optymalizacją kosztów**.
- Skonfigurowałeś **mechanizmy kontroli dla przedsiębiorstw**: RBAC, akceptację z udziałem człowieka i bezpieczną dla środowiska produkcyjnego integrację MCP.
- Zbudowałeś **gotowego do wdrożenia agenta obsługi klienta** który łączy wszystkie te zagadnienia w kodzie gotowym do uruchomienia.

W następnej lekcji obierzesz przeciwny kierunek: zamiast skalować agentów w chmurze, przeniesiesz ich *z powrotem* na pojedynczą maszynę deweloperską i uruchomisz całkowicie lokalnie.

## Dodatkowe materiały

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentacja Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Omówienie Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router w Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">GitHub Action AI Smoke Test</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Gotowy do wdrożenia?

Poznałeś szkielet operacyjny agenta produkcyjnego: wzorce wdrażania, bramki ewaluacyjne, obserwowalność, kontrolę kosztów i zabezpieczenia dla przedsiębiorstw. Lekcje 17 i 18 są poświęcone lokalnym agentom i bezpieczeństwu agentów. Jeśli chcesz prześledzić osobną, kompleksową ścieżkę produkcyjną, która łączy te praktyki w pracy nad jednym agentem, zapoznaj się z materiałem:

**[Tworzenie agentów AI od podstaw do środowiska produkcyjnego](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** materiał jest przeznaczony do przerabiania po kolei na przykładzie jednego agenta: **agenta wdrażania deweloperów**. Przeprowadza tego agenta przez cały cykl życia:

- **Projektowanie**, a następnie **tworzenie** z użyciem Microsoft Agent Framework.
- **Ewaluacja** w Microsoft Foundry z wykorzystaniem tej samej koncepcji bramki wydania, którą poznano w tej lekcji.
- **Wdrożenie** jako hostowanego agenta i przygotowanie go do pracy w środowisku produkcyjnym: nadzór, pamięć, zestaw narzędzi oparty na MCP i A2A.

Kurs łączy omawiane tutaj zagadnienia produkcyjne, przedstawiając pełny cykl życia jednego agenta.

## Poprzednia lekcja

[Tworzenie agentów obsługujących komputer (CUA)](../15-browser-use/README.md)

## Następna lekcja

[Tworzenie lokalnych agentów AI](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->