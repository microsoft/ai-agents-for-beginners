# Wdrażanie skalowalnych agentów za pomocą Microsoft Foundry

![Wdrażanie skalowalnych agentów](../../../translated_images/pl/lesson-16-thumbnail.d78cace536bc5d50.webp)

Do tej pory w kursie tworzyłeś agentów działających na Twoim laptopie, w notesie, sterowanych przez `az login` i kilka zmiennych środowiskowych. To dokładnie właściwy sposób nauki. Nie jest to jednak właściwy sposób na uruchomienie agenta, od którego tysiące klientów zależą o 3 nad ranem.

Ta lekcja dotyczy różnicy między „działa na moim komputerze” a „działa niezawodnie i przystępnie cenowo w środowisku produkcyjnym”. Zniwelujemy tę różnicę, korzystając z **Microsoft Foundry** oraz **Microsoft Foundry Agent Service**, i zrobimy to, tworząc prawdziwego agenta obsługi klienta wyposażonego w narzędzia, wyszukiwanie, pamięć, ewaluację i monitorowanie.

## Wprowadzenie

W tej lekcji omówimy:

- Różnicę między **agentem prototypowym** a **wdrożonym agentem**, oraz to, dlaczego przejście dotyczy przede wszystkim wszystkiego, co znajduje się *wokół* modelu.
- **Wzorce wdrażania** agentów: hostowane po stronie klienta, hostowane jako usługa (Hosted Agents), a także orkiestracja przepływów pracy.
- Cykl życia **agenta** w Microsoft Foundry — tworzenie, wersjonowanie, wdrażanie, ewaluacja, obserwacja i wycofywanie.
- **Strategie skalowania**: kierowanie do modeli, buforowanie, współbieżność i projektowanie bezstanowe.
- **Obserwowalność** z użyciem OpenTelemetry i śledzenia w Foundry.
- **Optymalizacja kosztów** za pomocą doboru modeli, kierowania i bramek ewaluacyjnych.
- **Zagadnienia dotyczące przedsiębiorstw**: zarządzanie, zatwierdzanie przez człowieka i bezpieczne uruchamianie serwerów MCP w środowisku produkcyjnym.

## Cele nauki

Po ukończeniu tej lekcji będziesz wiedzieć, jak:

- Wybrać odpowiedni wzorzec wdrażania dla danego obciążenia agenta.
- Wdrożyć agenta w Microsoft Foundry Agent Service, aby był wersjonowany, objęty zasadami zarządzania i obserwowalny.
- Oprzyrządować agenta do śledzenia i skonfigurować potok ewaluacyjny uruchamiany przed każdym wydaniem.
- Zastosować kierowanie do modeli i buforowanie, aby kontrolować opóźnienia i koszty przy dużej skali.
- Dodać bramkę zatwierdzania przez człowieka dla działań wysokiego ryzyka i bezpiecznie zintegrować serwer MCP w środowisku produkcyjnym.

## Wymagania wstępne

Zakładamy, że ukończyłeś wcześniejsze lekcje i swobodnie posługujesz się następującymi zagadnieniami:

- Tworzenie agentów za pomocą [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lekcja 14).
- [Korzystanie z narzędzi](../04-tool-use/README.md) (Lekcja 4) oraz [agentic RAG](../05-agentic-rag/README.md) (Lekcja 5).
- [Pamięć agentów](../13-agent-memory/README.md) (Lekcja 13) oraz [Protokoły agentowe / MCP](../11-agentic-protocols/README.md) (Lekcja 11).
- [Obserwowalność i ewaluacja](../10-ai-agents-production/README.md) (Lekcja 10) — ta lekcja bezpośrednio na niej bazuje.

Potrzebne będą również:

- Subskrypcja **Azure** oraz projekt **Microsoft Foundry** z co najmniej jednym wdrożonym modelem czatu.
- Interfejs **Azure CLI** z zalogowanym kontem w katalogu projektu, z rolą **Foundry User** przypisaną do projektu. Postępuj zgodnie z instrukcjami [konfiguracji kursu i sprawdzania logowania](../00-course-setup/README.md#verify-your-setup).
- Python 3.12 lub nowszy oraz pakiety z repozytorium [`requirements.txt`](../../../requirements.txt).

Do wykonania całego notesu wystarczy jedno wdrożenie i dane zasad przechowywane w pamięci. Aby wypróbować dwa poziomy kierowania, ustaw `AZURE_AI_SMALL_MODEL` i `AZURE_AI_LARGE_MODEL` na rzeczywiste nazwy wdrożeń w tym samym projekcie, na przykład `gpt-6-luna` dla małego poziomu oraz `gpt-5-mini` dla dużego poziomu. Przed wyborem sprawdź [harmonogram wycofywania modeli Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) . Aby opcjonalnie użyć Azure AI Search, podaj obie wartości `AZURE_SEARCH_SERVICE_ENDPOINT` oraz klucz zapytań tylko do odczytu w `AZURE_SEARCH_API_KEY`. Istniejący indeks (`contoso-policies`lub `AZURE_SEARCH_INDEX_NAME`) musi zawierać tekst zasad, który można przeszukiwać, i zwracać go w polu `content` . Notes wykonuje zapytania do indeksu — nie tworzy go ani nie wypełnia.

## Od prototypu do środowiska produkcyjnego: co tak naprawdę się zmienia

Prototypowy agent i agent produkcyjny mają tę samą podstawową pętlę — rozumowanie, wywoływanie narzędzi, odpowiedź. Zmienia się wszystko, co tę pętlę otacza. Model stanowi może 20% agenta produkcyjnego; pozostałe 80% to szkielet operacyjny.

| Obszar | Prototyp | Środowisko produkcyjne |
| --- | --- | --- |
| **Hosting** | Działa w notesie | Działa jako hostowana usługa, jest wersjonowany i stopniowo udostępniany |
| **Tożsamość** | Twój `az login` token | Tożsamość zarządzana z ograniczonym zakresem RBAC |
| **Stan** | Przechowywany w pamięci, tracony po ponownym uruchomieniu | Przechowywany zewnętrznie (magazyn wątków, usługa pamięci) |
| **Błędy** | Widzisz zrzut stosu | Ponowienia prób, rozwiązania zastępcze, kolejka wiadomości niedostarczonych, alerty |
| **Koszt** | „To tylko kilka centów” | Śledzony dla każdego żądania, kierowany, buforowany i objęty budżetem |
| **Jakość** | Oceniasz wynik na oko | Automatycznie oceniana przed każdym wydaniem |
| **Zaufanie** | Zatwierdzasz każde działanie | Zasady i udział człowieka w procesie w przypadku ryzykownych działań |

Pamiętaj o tej tabeli. Każda poniższa sekcja odpowiada jednemu z jej wierszy.

## Wzorce wdrażania agentów

Będziesz korzystać z trzech wzorców, często łącząc je ze sobą.

Zanim wybierzesz środowisko uruchomieniowe dla produkcji, porównaj [typy agentów Microsoft w skrócie w lekcji 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Wybierz agenta promptowego Foundry, gdy wystarczą model, instrukcje i narzędzia, lub agenta hostowanego, gdy potrzebujesz własnego frameworka, stanu, oprogramowania pośredniczącego albo orkiestracji wielu agentów. Agent promptowy z mechanizmem Microsoft Copilot (wersja zapoznawcza) umożliwia zarządzaną, wieloetapową obsługę plików, narzędzi i umiejętności, ale Microsoft nie zaleca używania tej wersji zapoznawczej w obciążeniach produkcyjnych. Mechanizm jest wyborem środowiska uruchomieniowego dla agenta promptowego, a nie odrębnym typem agenta.

### 1. Agenci hostowani po stronie klienta

Obiekt agenta znajduje się w *Twoim* procesie aplikacji. Twój kod wywołuje bezpośrednio dostawcę modelu; pętla rozumowania działa w Twojej usłudze. Tak działały wszystkie poprzednie lekcje.

- **Użyj tego wzorca, gdy** potrzebujesz pełnej kontroli nad pętlą, własnego oprogramowania pośredniczącego albo osadzasz agenta w istniejącym zapleczu.
- **Kompromis**: samodzielnie odpowiadasz za skalowanie, stan i odporność.

### 2. Agenci hostowani (Foundry Agent Service)

Spakuj własny kod agenta i framework do kontenera. Twój kod odpowiada za pętlę rozumowania i orkiestrację; Foundry uruchamia kontener i zapewnia punkt końcowy, tożsamość, skalowanie oraz obserwowalność. To rozwiązanie różni się od agenta promptowego, w przypadku którego Foundry odpowiada również za orkiestrację.

- **Użyj tego wzorca, gdy** potrzebujesz własnego frameworka, stanu, oprogramowania pośredniczącego lub orkiestracji wielu agentów z hostingiem zarządzanym przez Foundry.
- **Kompromis**: nadal utrzymujesz logikę agenta i jego zależności, mimo że hostingiem zarządza Foundry.

### 3. Przepływy pracy agentów

Wielu agentów (i narzędzia) łączy się w graf z jawnym przepływem sterowania — krokami sekwencyjnymi, rozgałęzieniami, węzłami zatwierdzania przez człowieka oraz trwałymi punktami kontrolnymi umożliwiającymi wstrzymanie i wznowienie. To funkcja **Workflows** w Microsoft Agent Framework, zastosowana do wdrażania na dużą skalę.

- **Użyj tego wzorca, gdy** pojedyncze zadanie obejmuje kilka wyspecjalizowanych agentów lub wymaga zatwierdzenia w trakcie realizacji.
- **Kompromis**: więcej elementów do obsługi; potrzebna jest obserwowalność na poziomie orkiestracji.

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

Wdrożenie agenta nie jest jednorazowym `push`. To cykl, bardzo podobny do cyklu wydawania oprogramowania, bo właśnie tym jest.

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

Kluczowa idea, przejęta z [lekcji 10](../10-ai-agents-production/README.md): **to ewaluacja offline jako bramka, a nie coś, o czym pamięta się na końcu.** Nowa wersja agenta nie zostanie wydana, dopóki nie spełni progów ewaluacyjnych. Obserwowalność online przekazuje następnie rzeczywiste błędy z powrotem do zestawu testów offline. Na tym polega cały cykl.

## Strategie skalowania

Skalowanie agenta różni się od skalowania bezstanowego interfejsu API, ponieważ każde żądanie może wywołać wiele kosztownych wywołań modelu i narzędzi. Większość obciążenia obsługują cztery techniki.

**Bezstanowa obsługa żądań.** Nie przechowuj stanu poszczególnych użytkowników w pamięci procesu. Zapisuj wątki konwersacji w magazynie wątków Foundry lub usłudze pamięci, aby dowolna instancja mogła obsłużyć dowolne żądanie. Dzięki temu możesz skalować poziomo — dodawać instancje bez przypinania sesji do konkretnych serwerów.

**Kierowanie do modeli.** Nie każde żądanie wymaga użycia Twojego najbardziej zaawansowanego (i najdroższego) modelu. Kieruj proste żądania — klasyfikację intencji, krótkie odpowiedzi faktograficzne — do małego, szybkiego modelu, a duży model rezerwuj do rzeczywistego rozumowania. Funkcja **Model Router** może zrobić to za Ciebie, możesz też samodzielnie zaimplementować prosty klasyfikator. W laboratorium zbudujesz własną wersję.

**Buforowanie odpowiedzi.** Wiele zapytań dotyczących obsługi klienta jest niemal identycznych („Jak zresetować hasło?”). Buforuj odpowiedzi na częste pytania i udostępniaj je bez wywoływania modelu. Nawet umiarkowany współczynnik trafień w pamięci podręcznej wyraźnie obniża koszty i opóźnienia.

**Współbieżność i kontrola napływu.** Dostawcy modeli nakładają limity szybkości. Ogranicz współbieżność, stosuj ponowienia z wykładniczym opóźnieniem i reaguj na błędy w kontrolowany sposób (zakolejkowana odpowiedź „zajmujemy się tym” jest lepsza niż błąd 500).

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

Nie możesz zarządzać tym, czego nie widzisz. Jak omówiono w lekcji 10, Microsoft Agent Framework natywnie emituje ślady **OpenTelemetry** — każde wywołanie modelu, użycie narzędzia i krok orkiestracji staje się rozpiętością. W środowisku produkcyjnym eksportujesz te rozpiętości do Microsoft Foundry (lub dowolnego zaplecza zgodnego z OTel) aby móc:

- Śledzić pojedynczą skargę klienta od początku do końca, obejmując wszystkie wywołania modeli i narzędzi.
- Monitorować opóźnienia p50/i p95 oraz koszt każdego żądania w czasie.
- Otrzymywać alerty o skokach liczby błędów i anomaliach kosztów, zanim zauważą je użytkownicy (lub zespół finansowy) .

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-6-luna")
    # agent execution is traced automatically inside this span
```

Atrybuty takie jak `customer.tier` i `routed.model` zmieniają ścianę śladów w pytania, na które można znaleźć odpowiedź („czy klienci biznesowi są zbyt często kierowani do małego modelu?”).

## Optymalizacja kosztów

Koszt działania agentów produkcyjnych zależy przede wszystkim od tokenów. Trzy dźwignie, w kolejności od największego wpływu:

1. **Dobierz model do potrzeb.** Mały model, który spełnia wymagania bramki ewaluacyjnej, jest niemal zawsze tańszy niż duży model spełniający te same wymagania. Wykorzystaj ewaluację, aby *udowodnić* że mały model jest wystarczająco dobry, zamiast ostrożnościowo wybierać największy model.
2. **Kieruj żądania według złożoności.** Jak wyżej — płać za duży model tylko w przypadku żądań wymagających rozumowania na jego poziomie.
3. **Intensywnie buforuj.** Najtańsze wywołanie modelu to takie, którego w ogóle nie wykonujesz.

Bramki ewaluacyjne i kontrola kosztów to ta sama praktyka postrzegana z dwóch stron: ewaluacja wyznacza *minimalny poziom jakości*, a kierowanie i buforowanie pozwalają utrzymać się jak najbliżej tego poziomu pod względem *kosztów* .

## Zagadnienia związane z wdrażaniem w przedsiębiorstwach

**Zarządzanie.** Agenci hostowani dziedziczą mechanizmy RBAC, bezpieczeństwo treści i rejestrowanie audytowe Foundry. Każdemu agentowi przypisz tożsamość zarządzaną z minimalnymi wymaganymi uprawnieniami — dostępem tylko do odczytu do bazy wiedzy, ograniczonym dostępem do interfejsu API systemu obsługi zgłoszeń i niczym więcej.

**Udział człowieka w procesie.** Niektóre działania mają zbyt poważne konsekwencje, by całkowicie je zautomatyzować — zwrot pieniędzy, usunięcie konta czy przekazanie sprawy zespołowi prawnemu. Microsoft Agent Framework obsługuje narzędzia wymagające **zatwierdzenia** : agent proponuje działanie, wykonanie zostaje wstrzymane, człowiek je zatwierdza lub odrzuca, a przepływ pracy zostaje wznowiony. Podstawowy mechanizm poznano w [lekcji 6](../06-building-trustworthy-agents/README.md); tutaj wdrażasz go w praktyce.

**MCP w środowisku produkcyjnym.** [MCP](../11-agentic-protocols/README.md) umożliwia agentowi korzystanie z zewnętrznych narzędzi za pośrednictwem standardowego interfejsu. W środowisku produkcyjnym traktuj każdy serwer MCP jako niezaufaną granicę: przypnij wersję serwera, uruchamiaj go z ograniczoną tożsamością, sprawdzaj jego wyniki i nigdy nie udostępniaj mu kluczy tajnych. Serwer MCP jest zależnością, a zależności trzeba aktualizować, audytować i objąć limitami szybkości.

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

Te trzy diagramy — programowanie, wdrażanie i środowisko uruchomieniowe — przedstawiają tego samego agenta na trzech etapach jego życia. W następnej części laboratorium przeprowadzimy Cię przez proces jego tworzenia.

## Laboratorium praktyczne: agent obsługi klienta gotowy do środowiska produkcyjnego

Otwórz [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) i przejdź przez wszystkie etapy. Złożysz **agenta obsługi klienta Contoso** z uwzględnieniem wszystkich zagadnień produkcyjnych:

1. **Wywoływanie narzędzi** — sprawdzanie statusu zamówienia i tworzenie zgłoszeń do pomocy technicznej.
2. **RAG** — odpowiadanie na pytania o zasady na podstawie bazy wiedzy (Azure AI Search, z rozwiązaniem zastępczym korzystającym z pamięci, dzięki któremu notes działa bez zasobu Search).
3. **Pamięć** — zapamiętywanie klienta w kolejnych turach rozmowy.
4. **Kierowanie do modeli** — klasyfikator złożoności kieruje każde żądanie do małego lub dużego modelu.
5. **Buforowanie odpowiedzi** — powtarzające się pytania są obsługiwane z pamięci podręcznej.
6. **Zatwierdzanie przez człowieka** — każdy zwrot pieniędzy wstrzymuje się do czasu podjęcia decyzji, a zwroty przekraczające określony próg wymagają zatwierdzenia przez człowieka.
7. **Potok ewaluacyjny** — niewielki zestaw testów offline ocenia agenta i pełni funkcję bramki wydania.
8. **Obserwowalność** — śledzenie OpenTelemetry wokół każdego żądania.

### Przewodnik

Notes uporządkowano tak, aby każde zagadnienie produkcyjne stanowiło samodzielną, gotową do uruchomienia sekcję. Jego sednem jest moduł obsługi żądań łączący kierowanie i buforowanie:

```python
async def handle_support_request(query: str, customer_id: str) -> str:
    # 1. Serve from cache when we can.
    cached = response_cache.get(normalize(query))
    if cached:
        return cached

    # 2. Route by complexity to control cost.
    model = "gpt-6-luna" if is_simple(query) else "gpt-5-mini"

    # 3. Run the agent inside a trace span for observability.
    with tracer.start_as_current_span("support_request") as span:
        span.set_attribute("routed.model", model)
        span.set_attribute("customer.id", customer_id)
        response = await support_agent.run(query, model=model)

    # 4. Cache and return.
    response_cache.set(normalize(query), response.text)
    return response.text
```

Oto bramka ewaluacyjna chroniąca wydanie:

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

Przeczytaj każdy wiersz — w notesie celowo zachowano prostotę podstawowych mechanizmów, aby nic nie było ukryte za wywołaniem frameworka.

## Weryfikowanie wdrożonego agenta za pomocą testów dymnych

Powyższa bramka ewaluacyjna działa *w trybie offline* na obiekcie agenta. Po wdrożeniu agenta jako Hosted Agent potrzebne jest jeszcze jedno, tańsze sprawdzenie: **czy wdrożony punkt końcowy rzeczywiście odpowiada?**

Pomyślne wdrożenie dowodzi jedynie, że płaszczyzna sterowania zaakceptowała definicję — nie dowodzi, że agent odpowiada. Brakująca zależność, błędne kierowanie do modelu lub wygasłe połączenie mogą sprawić, że wdrożenie będzie oznaczone na zielono, ale nie zwróci żadnych wyników. Test **dymny** wykrywa to w kilka sekund przy każdym wdrożeniu, bez kosztów pełnej ewaluacji.

To repozytorium zawiera gotowy do użycia potok testów dymnych oparty na [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Katalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) zawiera prompty i asercje dla agenta pomocy technicznej Contoso (odpowiedzi dotyczące zasad oparte na źródłach, wyszukiwanie zamówienia, trzymanie się tematu i ciągłość wątków w wielu turach). Katalogi agentów z innych lekcji znajdują się obok — zobacz [`tests/README.md`](../tests/README.md).
- **Przepływ pracy** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) loguje się za pomocą Azure OIDC i wysyła żądanie POST z każdym promptem do punktu końcowego Responses agenta, przerywając zadanie w razie niespełnienia dowolnej asercji.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Uruchom go na karcie **Actions** po wdrożeniu agenta, podając punkt końcowy projektu Foundry i nazwę agenta. Tożsamość federacyjna wywołuje punkt końcowy bez modyfikowania agenta: nadaj jej rolę **Foundry Agent Consumer** dla agenta albo projektu, aby testować wielu agentów. Pomyśl o tych warstwach jak o piramidzie: testy dymne sprawdzają, (czy agent jest osiągalny i odpowiada?) działają przy każdym wdrożeniu, ewaluacja offline sprawdza, (czy jakość wystarczy do wdrożenia?) jest uruchamiana przed promocją, a ewaluacja online odpowiada na pytanie, (jak agent radzi sobie w rzeczywistym użyciu?) i działa nieprzerwanie.

## Sprawdzenie wiedzy

Sprawdź swoją wiedzę przed przejściem do zadania.

**1. Jaki mniej więcej udział w agencie produkcyjnym ma „model” i z czego składa się reszta?**

<details>
<summary>Odpowiedź</summary>

Model stanowi mniejszość systemu — często mówi się, że około 20%. Reszta to szkielet operacyjny: hosting i wersjonowanie, tożsamość i RBAC, stan zewnętrzny, obsługa błędów, śledzenie kosztów, ewaluacja oraz mechanizmy z udziałem człowieka. Przejście do środowiska produkcyjnego polega głównie na zbudowaniu wszystkiego *wokół* pętli wnioskowania.
</details>

**2. Kiedy warto wybrać Hosted Agent zamiast agenta hostowanego po stronie klienta?**

<details>
<summary>Odpowiedź</summary>

Wybierz Hosted Agent, jeśli chcesz zachować własny framework i pętlę wnioskowania, a Foundry ma zarządzać hostingiem kontenerów, punktem końcowym, skalowaniem, tożsamością i obserwowalnością. Nadal odpowiadasz za swój kod i zależności. Wybierz hosting po stronie klienta, gdy kod musi pozostać w procesie własnej aplikacji; wybierz agenta promptowego, gdy chcesz, by Foundry zarządzało również orkiestracją.
</details>

**3. Dlaczego skalowalny agent musi być bezstanowy w pamięci własnego procesu?**

<details>
<summary>Odpowiedź</summary>

Dzięki temu dowolna instancja może obsłużyć dowolne żądanie, co umożliwia skalowanie poziome bez sesji przypiętych do instancji. Stan konwersacji poszczególnych użytkowników jest przechowywany zewnętrznie — w magazynie wątków lub usłudze pamięci. Gdyby stan znajdował się w pamięci procesu, zostałby utracony po ponownym uruchomieniu, a obciążenia nie dałoby się swobodnie rozdzielać.
</details>

**4. Jaki problem rozwiązuje kierowanie do modeli i jaki ma związek z ewaluacją?**

<details>
<summary>Odpowiedź</summary>

Kierowanie przekazuje proste żądania małemu, tanim i szybkim modelom, a duży model rezerwuje do rzeczywistego wnioskowania, kontrolując opóźnienia i koszty. Ma to związek z ewaluacją, ponieważ to ona *potwierdza* że mały model wystarcza dla danej klasy żądań — kierowanie bez ewaluacji to zgadywanie.
</details>

**5. Czym jest „bramka ewaluacyjna” i gdzie znajduje się w cyklu życia?**

<details>
<summary>Odpowiedź</summary>

Bramka ewaluacyjna uruchamia zestaw testów offline dla nowej wersji agenta i blokuje wdrożenie, jeśli odsetek zaliczonych testów nie przekracza ustalonego progu. Znajduje się między etapami „wersjonowanie” i „wdrożenie” w cyklu życia, dzięki czemu jakość jest warunkiem wydania, a nie czymś, co sprawdza się dopiero po wdrożeniu.
</details>

**6. Dlaczego serwer MCP należy traktować w środowisku produkcyjnym jako niezaufaną granicę?**

<details>
<summary>Odpowiedź</summary>

Ponieważ jest zewnętrzną zależnością, z którą komunikuje się agent. Należy przypiąć jej wersję, uruchamiać ją z ograniczoną tożsamością, sprawdzać jej wyniki, ograniczać liczbę żądań i nigdy nie udostępniać jej sekretów — tak samo jak w przypadku każdej zależności zewnętrznej. Jej wyniki trafiają do procesu wnioskowania agenta, więc zaufanie bez weryfikacji stanowi zagrożenie dla bezpieczeństwa.
</details>

**7. Która pojedyncza zmiana zwykle ma największy wpływ na koszt agenta produkcyjnego i dlaczego?**

<details>
<summary>Odpowiedź</summary>

Dobór modelu do potrzeb — używanie najmniejszego modelu, który nadal przechodzi bramkę ewaluacyjną. Koszt zależy głównie od liczby tokenów, a mniejszy model spełniający wymagania jakościowe jest prawie zawsze tańszy od większego. Buforowanie i kierowanie do modeli dodatkowo obniżają koszty, ale wybór właściwego modelu bazowego ma największy bezpośredni wpływ.
</details>

**8. Jaką rolę w obserwowalności odgrywają atrybuty span, takie jak `customer.tier` oraz `routed.model` ??**

<details>
<summary>Odpowiedź</summary>

Pozwalają przekładać surowe ślady na pytania biznesowe, na które można uzyskać odpowiedź. Bez atrybutów masz ścianę spanów; z nimi możesz zapytać: „czy klienci korporacyjni zbyt często trafiają do małego modelu?” albo „który model obsługuje nasze najwolniejsze żądania?”. Atrybuty pozwalają filtrować telemetrię według wymiarów istotnych dla działania systemu.
</details>

## Zadanie

Rozbuduj agenta obsługi klienta z laboratorium i przygotuj go do konkretnego scenariusza: **agenta obsługi klienta dotyczącego rozliczeń subskrypcji w firmie SaaS.**

Twoje rozwiązanie powinno:

1. **Zastąpić narzędzia** narzędziami związanymi z rozliczeniami: `get_subscription_status`, `get_invoice`, oraz `issue_credit` (kredyty powyżej $50 wymagają zatwierdzenia przez człowieka).
2. **Dodać trzy dokumenty RAG** obejmujące zasady zwrotów firmy, cykl rozliczeniowy i zasady anulowania subskrypcji.
3. **Rozszerzyć zestaw ewaluacyjny** do co najmniej ośmiu przypadków, w tym co najmniej dwóch, które *powinny* uruchamiać ścieżkę zatwierdzania przez człowieka, oraz potwierdzić, że bramka ewaluacyjna poprawnie zalicza testy lub je odrzuca.
4. **Dodać jeden raport kosztów**: po przetworzeniu przez agenta dziesięciu mieszanych zapytań wydrukować liczbę zapytań obsłużonych przez mały model, duży model i pamięć podręczną.

Napisać krótki akapit (w komórce Markdown) wyjaśniający wybraną regułę kierowania do modeli oraz sposób jej walidacji na rzeczywistym ruchu. Nie ma jednej poprawnej odpowiedzi — ocenie podlega to, czy zagadnienia produkcyjne zostały ze sobą spójnie powiązane.

## Podsumowanie

W tej lekcji przeniesiono agenta z etapu prototypu do środowiska produkcyjnego za pomocą Microsoft Foundry:

- Przejście do środowiska produkcyjnego polega głównie na zbudowaniu **szkieletu operacyjnego** wokół modelu — hostingu, tożsamości, stanu, obsługi błędów, kosztów, jakości i zaufania.
- Poznałeś trzy **wzorce wdrażania** — hosting po stronie klienta, Hosted Agents i Agent Workflows — oraz sytuacje, w których każdy z nich się sprawdza.
- Omówiłeś **cykl życia agenta**, w którym ewaluacja offline **pełni rolę bramki wydania** a obserwowalność online pozwala uwzględniać błędy w zestawie testowym.
- Zastosowałeś **strategie skalowania** — projektowanie bezstanowe, kierowanie do modeli, buforowanie i ograniczoną współbieżność — oraz powiązałeś je z **optymalizacją kosztów**.
- Wdrożyłeś **mechanizmy kontroli dla przedsiębiorstw**: RBAC, zatwierdzanie z udziałem człowieka oraz bezpieczną produkcyjnie integrację MCP.
- Zbudowałeś **gotowego do wdrożenia agenta obsługi klienta** który łączy wszystkie te zagadnienia w działającym kodzie.

W następnej lekcji przejdziesz w przeciwnym kierunku: zamiast skalować agentów w chmurze, przeniesiesz ich *na dół* na pojedynczą maszynę programisty i uruchomisz całkowicie lokalnie.

## Dodatkowe materiały

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentacja Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Omówienie usługi Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router w Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Gotowy do wdrożenia?

Poznałeś szkielet operacyjny agenta produkcyjnego: wzorce wdrażania, bramki ewaluacyjne, obserwowalność, kontrolę kosztów i zabezpieczenia dla przedsiębiorstw. Lekcje 17 i 18 kontynuują kurs, omawiając agentów lokalnych i bezpieczeństwo agentów. Jeśli chcesz poznać odrębną, kompleksową ścieżkę produkcyjną, która łączy te praktyki w pracy nad jednym agentem, zapoznaj się z materiałem:

**[Tworzenie agentów AI od podstaw do wdrożenia produkcyjnego](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** materiał ten prowadzi krok po kroku przez jeden przykład: agenta **do wdrażania programistów**. i przeprowadza go przez cały cykl życia:

- **Projektowanie**, a następnie **budowanie** za pomocą Microsoft Agent Framework.
- **Ewaluacja** w Microsoft Foundry, z użyciem tej samej koncepcji bramki wydania, którą poznano w tej lekcji.
- **Wdrożenie** jako hostowanego agenta i przygotowanie go do środowiska produkcyjnego: nadzór, pamięć, zestaw narzędzi oparty na MCP oraz A2A.

Kurs łączy omówione tutaj zagadnienia produkcyjne, pokazując pełny cykl życia jednego agenta.

## Poprzednia lekcja

[Tworzenie agentów do obsługi komputera (CUA)](../15-browser-use/README.md)

## Następna lekcja

[Tworzenie lokalnych agentów AI](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->