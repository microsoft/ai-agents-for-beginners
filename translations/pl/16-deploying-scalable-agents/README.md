# Wdrażanie skalowalnych agentów za pomocą Microsoft Foundry

![Wdrażanie skalowalnych agentów](../../../translated_images/pl/lesson-16-thumbnail.d78cace536bc5d50.webp)

Do tej pory w kursie tworzyłeś agentów działających na Twoim laptopie, w notatniku, sterowanych przez `az login` i kilka zmiennych środowiskowych. To dokładnie właściwy sposób nauki. Nie jest to jednak właściwy sposób uruchamiania agenta, od którego tysiące klientów zależą o 3 nad ranem.

Ta lekcja dotyczy różnicy między „działa na moim komputerze” a „działa niezawodnie i przystępnie cenowo na produkcji”. Zniwelujemy tę różnicę, korzystając z **Microsoft Foundry** i **Microsoft Foundry Agent Service**, a zrobimy to, tworząc rzeczywistego agenta obsługi klienta wyposażonego w narzędzia, wyszukiwanie, pamięć, ewaluację i monitorowanie.

## Wprowadzenie

W tej lekcji omówimy:

- Różnicę między **agentem prototypowym** a **wdrożonym agentem**, oraz to, dlaczego przejście polega głównie na wszystkim, co znajduje się *poza* modelem.
- **Wzorce wdrażania** agentów: hostowani po stronie klienta, hostowani jako usługa (agenci hostowani), a także orkiestracja przepływów pracy.
- Cykl życia **agenta** w Microsoft Foundry — tworzenie, wersjonowanie, wdrażanie, ewaluacja, obserwacja, wycofywanie.
- **Strategie skalowania**: kierowanie do modeli, buforowanie, współbieżność i projektowanie bezstanowe.
- **Obserwowalność** za pomocą OpenTelemetry i śledzenia w Foundry.
- **Optymalizacja kosztów** dzięki doborowi modeli, kierowaniu i bramkom ewaluacyjnym.
- **Kwestie dotyczące przedsiębiorstw**: zarządzanie, zatwierdzanie przez człowieka i bezpieczne uruchamianie serwerów MCP na produkcji.

## Cele edukacyjne

Po ukończeniu tej lekcji będziesz wiedzieć, jak:

- Wybrać odpowiedni wzorzec wdrażania dla danego obciążenia agenta.
- Wdrożyć agenta do Microsoft Foundry Agent Service, aby był wersjonowany, zarządzany i obserwowalny.
- Dodać agentowi instrumentację śledzenia i skonfigurować potok ewaluacyjny uruchamiany przed każdym wydaniem.
- Zastosować kierowanie do modeli i buforowanie, aby kontrolować opóźnienia i koszty przy dużej skali.
- Dodać bramkę zatwierdzania przez człowieka dla działań wysokiego ryzyka i bezpiecznie zintegrować serwer MCP w środowisku produkcyjnym.

## Wymagania wstępne

Ta lekcja zakłada, że ukończyłeś wcześniejsze lekcje i swobodnie posługujesz się:

- Tworzeniem agentów za pomocą [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (lekcja 14).
- [Korzystanie z narzędzi](../04-tool-use/README.md) (lekcja 4) i [agentic RAG](../05-agentic-rag/README.md) (lekcja 5).
- [Pamięć agenta](../13-agent-memory/README.md) (lekcja 13) oraz [Protokoły agentowe / MCP](../11-agentic-protocols/README.md) (lekcja 11).
- [Obserwowalność i ewaluacja](../10-ai-agents-production/README.md) (lekcja 10) — ta lekcja bezpośrednio na niej bazuje.

Potrzebne będą również:

- Subskrypcja **Azure** oraz projekt **Microsoft Foundry** z co najmniej jednym wdrożonym modelem czatu.
- Interfejs **Azure CLI** zalogowany w katalogu projektu, z rolą **Foundry User** w projekcie. Skorzystaj z instrukcji [konfiguracji kursu i sprawdzania logowania](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ i pakiety z repozytorium [`requirements.txt`](../../../requirements.txt).

Do wykonania całego notatnika wystarczy jedno wdrożenie i dane zasad przechowywane w pamięci. Aby wypróbować dwa poziomy kierowania, ustaw `AZURE_AI_SMALL_MODEL` i `AZURE_AI_LARGE_MODEL` na rzeczywiste nazwy wdrożeń w tym samym projekcie. Jeśli chcesz opcjonalnie użyć Azure AI Search, podaj oba `AZURE_SEARCH_SERVICE_ENDPOINT` oraz klucz zapytań tylko do odczytu w `AZURE_SEARCH_API_KEY`Istniejący indeks (`contoso-policies`lub `AZURE_SEARCH_INDEX_NAME`) musi zawierać przeszukiwalny tekst zasad i zwracać go w polu możliwym do pobrania `content` Pole. Notatnik odpytuje indeks, ale go nie tworzy ani nie wypełnia.

## Od prototypu do produkcji: co tak naprawdę się zmienia

Prototypowy agent i agent produkcyjny mają tę samą podstawową pętlę — rozumowanie, wywoływanie narzędzi, odpowiadanie. Zmienia się wszystko, co ją otacza. Model stanowi może 20% agenta produkcyjnego; pozostałe 80% to szkielet operacyjny.

| Obszar | Prototyp | Produkcja |
| --- | --- | --- |
| **Hosting** | Działa w notatniku | Działa jako hostowana usługa, z wersjonowaniem i wdrażaniem aktualizacji |
| **Tożsamość** | Twój `az login` token | Tożsamość zarządzana z ograniczonym zakresem RBAC |
| **Stan** | Przechowywany w pamięci, tracony po ponownym uruchomieniu | Przeniesiony na zewnątrz (magazyn wątków, usługa pamięci) |
| **Błędy** | Widzisz ślad stosu | Ponowienia, mechanizmy awaryjne, kolejka komunikatów niedostarczonych, alerty |
| **Koszty** | „To tylko kilka centów” | Śledzone dla każdego żądania, kierowane, buforowane, objęte budżetem |
| **Jakość** | Oceniasz wynik na oko | Automatycznie oceniana przed każdym wydaniem |
| **Zaufanie** | Zatwierdzasz każde działanie | Zasady + udział człowieka w przypadku ryzykownych działań |

Pamiętaj o tej tabeli. Każda z poniższych sekcji odpowiada jednemu z jej wierszy.

## Wzorce wdrażania agentów

Będziesz używać trzech wzorców, często łącząc je ze sobą.

Przed wyborem środowiska uruchomieniowego dla produkcji porównaj [typy agentów Microsoft w skrócie w lekcji 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Wybierz agenta promptowego Foundry, gdy wystarczą model, instrukcje i narzędzia, albo agenta hostowanego, gdy potrzebujesz własnego frameworka, stanu, oprogramowania pośredniczącego lub orkiestracji wielu agentów. Agent promptowy z mechanizmem Copilot firmy Microsoft (wersja zapoznawcza) dodaje zarządzaną, wieloetapową obsługę plików, narzędzi i umiejętności, ale Microsoft nie zaleca tej wersji zapoznawczej do obciążeń produkcyjnych. Mechanizm to wybór środowiska uruchomieniowego dla agenta promptowego, a nie osobny typ agenta.

### 1. Agenci hostowani po stronie klienta

Obiekt agenta znajduje się wewnątrz *Twojego* procesu aplikacji. Twój kod bezpośrednio wywołuje dostawcę modelu; pętla rozumowania działa w Twojej usłudze. Tak działały wszystkie dotychczasowe lekcje.

- **Użyj tego rozwiązania, gdy** potrzebujesz pełnej kontroli nad pętlą, własnego oprogramowania pośredniczącego albo osadzasz agenta w istniejącym zapleczu.
- **Kompromis**: samodzielnie odpowiadasz za skalowanie, stan i odporność.

### 2. Agenci hostowani (Foundry Agent Service)

Spakuj własny kod agenta i framework w kontenerze. Twój kod odpowiada za pętlę rozumowania i orkiestrację; Foundry uruchamia kontener i udostępnia punkt końcowy, tożsamość, skalowanie oraz obserwowalność. Różni się to od agenta promptowego, w przypadku którego Foundry odpowiada również za orkiestrację.

- **Użyj tego rozwiązania, gdy** potrzebujesz własnego frameworka, stanu, oprogramowania pośredniczącego lub orkiestracji wielu agentów przy hostingu zarządzanym przez Foundry.
- **Kompromis**: nadal utrzymujesz logikę agenta i jego zależności, mimo że hostingiem zarządza Foundry.

### 3. Przepływy pracy agentów

Wielu agentów (i narzędzia) łączy się w graf z jawnym przepływem sterowania — krokami sekwencyjnymi, rozgałęzieniami, węzłami zatwierdzania przez człowieka oraz trwałymi punktami kontrolnymi umożliwiającymi wstrzymanie i wznowienie. To funkcja Microsoft Agent Framework **Workflows** zastosowana przy wdrażaniu na dużą skalę.

- **Użyj tego rozwiązania, gdy** pojedyncze zadanie obejmuje kilku wyspecjalizowanych agentów lub wymaga etapu zatwierdzania w trakcie.
- **Kompromis**: więcej elementów do obsługi; wymaga obserwowalności na poziomie orkiestracji.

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

Wdrożenie agenta nie jest jednorazowym `push`. To cykl, który przypomina cykl wydania oprogramowania, bo dokładnie tym jest.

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

Kluczowa idea, przeniesiona z [lekcji 10](../10-ai-agents-production/README.md): **— ewaluacja offline jest bramką, a nie dodatkiem na później.** Nowa wersja agenta nie zostanie wydana, jeśli nie spełni progów ewaluacyjnych. Obserwowalność online przekazuje następnie rzeczywiste błędy z powrotem do zestawu testów offline. Na tym polega cały cykl.

## Strategie skalowania

Skalowanie agenta różni się od skalowania bezstanowego internetowego interfejsu API, ponieważ każde żądanie może wywołać wiele kosztownych wywołań modeli i narzędzi. Większość obciążenia obsługują cztery techniki.

**Bezstanowa obsługa żądań.** Nie przechowuj w pamięci procesu stanu przypisanego do użytkownika. Utrwalaj wątki konwersacji w magazynie wątków Foundry lub usłudze pamięci, aby każda instancja mogła obsłużyć dowolne żądanie. Umożliwia to skalowanie poziome — dodawanie instancji bez sesji przypiętych do konkretnej instancji.

**Kierowanie do modeli.** Nie każde żądanie wymaga użycia najbardziej zaawansowanego (i najdroższego) modelu. Kieruj proste żądania — klasyfikację intencji, krótkie odpowiedzi faktograficzne — do małego, szybkiego modelu, a duży model zostaw do zadań wymagających rzeczywistego rozumowania. Funkcja Foundry **Model Router** może zrobić to za Ciebie, możesz też samodzielnie zaimplementować prosty klasyfikator. W laboratorium stworzysz własną wersję.

**Buforowanie odpowiedzi.** Wiele zapytań dotyczących pomocy technicznej jest niemal identycznych („jak zresetować hasło?”). Buforuj odpowiedzi na częste pytania i udostępniaj je bez wywoływania modelu. Nawet umiarkowany współczynnik trafień w pamięci podręcznej znacząco obniża koszty i opóźnienia.

**Współbieżność i kontrola przeciążenia.** Dostawcy modeli mają limity szybkości. Ogranicz współbieżność, stosuj ponowienia z wykładniczym opóźnieniem i obsługuj błędy w kontrolowany sposób (zakolejkowana odpowiedź „zajmujemy się tym” jest lepsza niż błąd 500).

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

Nie możesz zarządzać tym, czego nie widzisz. Jak omówiono w lekcji 10, Microsoft Agent Framework natywnie emituje ślady **OpenTelemetry** — każde wywołanie modelu, narzędzia i krok orkiestracji staje się spanem. W środowisku produkcyjnym eksportujesz te spany do Microsoft Foundry (lub dowolnego systemu zgodnego z OTel) dzięki czemu możesz:

- Śledzić pojedynczą skargę klienta od początku do końca, obejmując każde wywołanie modelu i narzędzia.
- Monitorować p50/opóźnienia p95 i koszt żądania w czasie.
- Otrzymywać alerty o skokach liczby błędów i anomaliach kosztów, zanim zauważą je (użytkownicy) lub zespół finansowy.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Atrybuty, takie jak `customer.tier` i `routed.model` pozwalają przekształcić ścianę śladów w odpowiedzi na konkretne pytania („czy klienci korporacyjni są zbyt często kierowani do małego modelu?”).

## Optymalizacja kosztów

Koszty agentów produkcyjnych zależą głównie od tokenów. Trzy dźwignie, uporządkowane według wpływu:

1. **Dobierz model do potrzeb.** Mały model, który przechodzi Twoją bramkę ewaluacyjną, jest prawie zawsze tańszy od dużego modelu, który również ją przechodzi. Korzystaj z ewaluacji, aby *udowodnić* że mały model jest wystarczająco dobry, zamiast z ostrożności domyślnie wybierać największy model.
2. **Kieruj według złożoności.** Jak wyżej — płać za duży model tylko w przypadku żądań wymagających rozumowania na jego poziomie.
3. **Intensywnie buforuj.** Najtańsze wywołanie modelu to takie, którego w ogóle nie wykonujesz.

Bramki ewaluacyjne i kontrola kosztów to ta sama praktyka widziana z dwóch stron: ewaluacja określa *minimalny poziom jakości*, a kierowanie i buforowanie pomagają utrzymać koszty możliwie blisko *tego poziomu* .

## Kwestie związane z wdrażaniem w przedsiębiorstwie

**Zarządzanie.** Agenci hostowani dziedziczą z Foundry kontrolę dostępu RBAC, bezpieczeństwo treści i rejestrowanie audytowe. Nadaj każdemu agentowi tożsamość zarządzaną z minimalnymi niezbędnymi uprawnieniami — dostęp tylko do odczytu do bazy wiedzy, ograniczony dostęp do interfejsu API systemu obsługi zgłoszeń i nic więcej.

**Udział człowieka w procesie.** Niektóre działania mają zbyt poważne konsekwencje, by je w pełni automatyzować — zwrot pieniędzy, usunięcie konta, eskalacja do zespołu prawnego. Microsoft Agent Framework obsługuje narzędzia **wymagające zatwierdzenia** : agent proponuje działanie, wykonanie zostaje wstrzymane, człowiek je zatwierdza lub odrzuca, a przepływ pracy jest wznawiany. Poznałeś tę podstawową funkcję w [lekcji 6](../06-building-trustworthy-agents/README.md); tutaj ją wdrażasz.

**MCP w środowisku produkcyjnym.** [MCP](../11-agentic-protocols/README.md) pozwala agentowi korzystać z zewnętrznych narzędzi za pośrednictwem standardowego interfejsu. W środowisku produkcyjnym traktuj każdy serwer MCP jako niezaufaną granicę: przypnij wersję serwera, uruchamiaj go z ograniczoną tożsamością, weryfikuj jego wyniki i nigdy nie udostępniaj mu sekretów. Serwer MCP jest zależnością, a zależności należy aktualizować, audytować i ograniczać im limity szybkości.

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

Te trzy diagramy — tworzenie, wdrażanie, środowisko uruchomieniowe — przedstawiają tego samego agenta na trzech etapach jego życia. W kolejnym laboratorium krok po kroku go zbudujesz.

## Laboratorium praktyczne: produkcyjny agent obsługi klienta

Otwórz [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) i przejdź przez cały proces. Zbudujesz **agenta obsługi klienta Contoso** z uwzględnieniem wszystkich aspektów produkcyjnych:

1. **Wywoływanie narzędzi** — sprawdzanie statusu zamówienia i otwieranie zgłoszeń do pomocy technicznej.
2. **RAG** — odpowiadanie na pytania dotyczące zasad na podstawie bazy wiedzy (Azure AI Search, z rezerwowym rozwiązaniem wykorzystującym pamięć, dzięki któremu notatnik działa bez zasobu Search).
3. **Pamięć** — zapamiętywanie klienta między kolejnymi wypowiedziami w rozmowie.
4. **Kierowanie do modeli** — klasyfikator złożoności kieruje każde żądanie do małego lub dużego modelu.
5. **Buforowanie odpowiedzi** — powtarzające się pytania są obsługiwane z pamięci podręcznej.
6. **Zatwierdzanie przez człowieka** — zwroty powyżej określonego progu są wstrzymywane do zatwierdzenia przez człowieka.
7. **Potok ewaluacyjny** — niewielki zestaw testów offline ocenia agenta i służy jako bramka wydania.
8. **Obserwowalność** — śledzenie za pomocą OpenTelemetry wokół każdego żądania.

### Przewodnik

Notatnik jest zorganizowany tak, aby każda kwestia produkcyjna stanowiła samodzielną sekcję, którą można uruchomić. Jego sednem jest obsługa żądań łącząca kierowanie i buforowanie:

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

Tak wygląda bramka ewaluacyjna zabezpieczająca wydanie:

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

Przeczytaj każdą linię — celowo ograniczono złożoność podstawowych elementów notatnika, aby nic nie było ukryte za wywołaniem frameworka.

## Weryfikowanie wdrożonego agenta za pomocą testów dymnych

Opisana wyżej bramka ewaluacyjna działa *offline* na obiekcie agenta. Po wdrożeniu agenta jako agenta hostowanego potrzebny jest jeszcze jeden, jeszcze tańszy test: **czy wdrożony punkt końcowy rzeczywiście odpowiada?**

„Pomyślne” wdrożenie dowodzi jedynie, że płaszczyzna sterowania zaakceptowała definicję — nie potwierdza, że agent odpowiada. Brak zależności, błędne kierowanie do modelu lub wygasłe połączenie mogą sprawić, że wdrożenie będzie oznaczone jako udane, ale niczego nie zwróci. **Test dymny** wykrywa takie problemy w kilka sekund przy każdym wdrożeniu, bez kosztów pełnej ewaluacji.

To repozytorium zawiera gotowy potok testów dymnych oparty na akcji GitHub [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) :

- **Katalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) zawiera prompty i asercje dla agenta wsparcia Contoso (odpowiedzi oparte na zasadach, wyszukiwanie zamówienia, trzymanie się tematu i ciągłość wieloturowego wątku). Obok znajdują się katalogi dla agentów z innych lekcji — zobacz [`tests/README.md`](../tests/README.md).
- **Przepływ pracy** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) loguje się za pomocą Azure OIDC i wysyła każdy prompt metodą POST do punktu końcowego Responses agenta, oznaczając zadanie jako nieudane, jeśli którakolwiek asercja nie zostanie spełniona.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Po wdrożeniu agenta uruchom go z karty **Actions** , podając punkt końcowy projektu Foundry i nazwę agenta. Tożsamość federacyjna wywołuje punkt końcowy bez modyfikowania agenta: nadaj jej rolę **Foundry Agent Consumer** dla agenta lub dla projektu, aby testować wielu agentów. Wyobraź sobie te warstwy jako piramidę: testy dymne (czy agent jest dostępny i odpowiada?) są uruchamiane przy każdym wdrożeniu, ewaluacja offline (czy jest wystarczająco dobry do udostępnienia?) odbywa się przed promowaniem wersji, a ewaluacja online (jak radzi sobie w rzeczywistym użyciu?) trwa nieprzerwanie.

## Sprawdzenie wiedzy

Sprawdź swoją wiedzę, zanim przejdziesz do zadania.

**1. Jaką część agenta produkcyjnego stanowi w przybliżeniu „model” i czym jest reszta?**

<details>
<summary>Odpowiedź</summary>

Model stanowi mniejszość systemu — często podaje się około 20%. Reszta to szkielet operacyjny: hosting i wersjonowanie, tożsamość i RBAC, stan przechowywany zewnętrznie, obsługa awarii, śledzenie kosztów, ewaluacja i mechanizmy kontroli z udziałem człowieka. Przejście do produkcji polega głównie na zbudowaniu wszystkiego *wokół* pętli rozumowania.
</details>

**2. Kiedy wybrać Hosted Agent zamiast agenta hostowanego po stronie klienta?**

<details>
<summary>Odpowiedź</summary>

Wybierz Hosted Agent, gdy chcesz zachować własny framework i pętlę rozumowania, a Foundry ma zarządzać hostingiem kontenera, punktem końcowym, skalowaniem, tożsamością i obserwowalnością. Nadal odpowiadasz za swój kod i zależności. Wybierz agenta hostowanego po stronie klienta, gdy kod musi pozostać w procesie Twojej aplikacji; wybierz agenta opartego na promptach, gdy chcesz, aby Foundry zarządzał również orkiestracją.
</details>

**3. Dlaczego skalowalny agent musi być bezstanowy w pamięci własnego procesu?**

<details>
<summary>Odpowiedź</summary>

Aby każda instancja mogła obsłużyć dowolne żądanie, co umożliwia skalowanie poziome bez sesji przypisanych do konkretnej instancji. Stan konwersacji poszczególnych użytkowników jest przechowywany zewnętrznie w magazynie wątków lub usłudze pamięci. Gdyby stan znajdował się w pamięci procesu, zostałby utracony po ponownym uruchomieniu i nie można byłoby swobodnie rozdzielać obciążenia.
</details>

**4. Jaki problem rozwiązuje kierowanie do modeli i jaki ma związek z ewaluacją?**

<details>
<summary>Odpowiedź</summary>

Kierowanie wysyła proste żądania do małego, taniego i szybkiego modelu, a duży model rezerwuje dla zadań wymagających rzeczywistego rozumowania, ograniczając zarówno opóźnienia, jak i koszty. Wiąże się z ewaluacją, ponieważ to ona *potwierdza* że mały model jest wystarczająco dobry dla danej klasy żądań — kierowanie bez ewaluacji jest zgadywaniem.
</details>

**5. Czym jest „bramka ewaluacyjna” i gdzie znajduje się w cyklu życia?**

<details>
<summary>Odpowiedź</summary>

Bramka ewaluacyjna uruchamia zestaw testów offline dla nowej wersji agenta i blokuje wdrożenie, jeśli odsetek zaliczonych testów nie osiągnie ustalonego progu. Znajduje się między etapami „wersja” i „wdrożenie”, dzięki czemu jakość jest warunkiem wydania, a nie czymś sprawdzanym po udostępnieniu.
</details>

**6. Dlaczego serwer MCP należy traktować w produkcji jako niezaufaną granicę?**

<details>
<summary>Odpowiedź</summary>

Ponieważ jest to zewnętrzna zależność, którą wywołuje agent. Należy przypiąć jej wersję, uruchamiać ją z tożsamością o ograniczonych uprawnieniach, weryfikować jej wyniki, ograniczać częstotliwość wywołań i nigdy nie ujawniać jej sekretów — tak samo jak w przypadku każdej zależności zewnętrznej. Jej wyniki trafiają do procesu rozumowania agenta, więc zaufanie do nich bez weryfikacji stanowi zagrożenie dla bezpieczeństwa.
</details>

**7. Która pojedyncza zmiana ma zwykle największy wpływ na koszt agenta produkcyjnego i dlaczego?**

<details>
<summary>Odpowiedź</summary>

Dobór odpowiedniej wielkości modelu — użycie najmniejszego modelu, który nadal przechodzi przez bramkę ewaluacyjną. Koszt zależy przede wszystkim od tokenów, a mniejszy model spełniający wymagania jakościowe jest niemal zawsze tańszy od większego. Buforowanie i kierowanie dodatkowo obniżają koszty, ale wybór właściwego modelu bazowego ma największy bezpośredni wpływ.
</details>

**8. Jaką rolę odgrywają atrybuty spanów, takie jak `customer.tier` i `routed.model` w obserwowalności?**

<details>
<summary>Odpowiedź</summary>

Pozwalają wykorzystać surowe ślady do odpowiadania na pytania biznesowe. Bez atrybutów masz jedynie ścianę spanów; dzięki nim możesz zapytać: „czy żądania klientów korporacyjnych są zbyt często kierowane do małego modelu?” albo „który model obsługuje nasze najwolniejsze żądania?”. Atrybuty umożliwiają analizowanie telemetrii według wymiarów istotnych dla Twojej działalności.
</details>

## Zadanie

Weź agenta obsługi klienta z ćwiczenia i przygotuj go do działania produkcyjnego w konkretnym scenariuszu: **agent obsługi rozliczeń subskrypcji dla firmy SaaS.**

Twoja praca powinna obejmować następujące kroki:

1. **Zastąp narzędzia** narzędziami związanymi z rozliczeniami: `get_subscription_status`, `get_invoice`oraz `issue_credit` (uznania powyżej $50 wymagają zatwierdzenia przez człowieka).
2. **Dodaj trzy dokumenty RAG** dotyczące zasad zwrotów, cyklu rozliczeniowego i zasad anulowania w firmie.
3. **Rozszerz zestaw ewaluacyjny** do co najmniej ośmiu przypadków, w tym co najmniej dwóch, które *powinny* uruchomić ścieżkę zatwierdzania przez człowieka, i potwierdź, że bramka ewaluacyjna prawidłowo przepuszcza lub blokuje wersję.
4. **Dodaj raport kosztów**: po wysłaniu do agenta dziesięciu zróżnicowanych zapytań wypisz, ile trafiło do małego modelu, ile do dużego, a ile obsłużono z pamięci podręcznej.

Napisz krótki akapit (w komórce Markdown) wyjaśniający, którą regułę kierowania do modeli wybrano i jak można ją zweryfikować na rzeczywistym ruchu. Nie ma jednej poprawnej odpowiedzi — ocenie podlega spójne połączenie zagadnień produkcyjnych.

## Podsumowanie

W tej lekcji przeniesiono agenta od prototypu do produkcji za pomocą Microsoft Foundry:

- Przejście do produkcji dotyczy głównie **szkieletu operacyjnego** wokół modelu — hostingu, tożsamości, stanu, obsługi awarii, kosztów, jakości i zaufania.
- Poznano trzy **wzorce wdrażania** — hostowanie po stronie klienta, Hosted Agents i Agent Workflows — oraz sytuacje, w których każdy z nich się sprawdza.
- Omówiono **cykl życia agenta**, w którym **ewaluacja offline pełni funkcję bramki wydania** a obserwowalność online pozwala dodawać wykryte błędy do zestawu testowego.
- Zastosowano **strategie skalowania** — projektowanie bezstanowe, kierowanie do modeli, buforowanie i ograniczoną współbieżność — oraz powiązano je z **optymalizacją kosztów**.
- Włączono **mechanizmy kontroli korporacyjnej**: RBAC, zatwierdzanie przez człowieka i bezpieczną produkcyjnie integrację MCP.
- Zbudowano **gotowego do produkcji agenta obsługi klienta** który łączy wszystkie te zagadnienia w kodzie gotowym do uruchomienia.

Następna lekcja prowadzi w przeciwnym kierunku: zamiast skalować agentów do chmury, sprowadzisz ich *z powrotem* na pojedynczy komputer deweloperski i uruchomisz całkowicie lokalnie.

## Dodatkowe zasoby

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentacja Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Omówienie Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router w Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">Akcja GitHub AI Smoke Test</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Poprzednia lekcja

[Tworzenie agentów korzystających z komputera (CUA)](../15-browser-use/README.md)

## Następna lekcja

[Tworzenie lokalnych agentów AI](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->