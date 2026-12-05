# Wdrażanie skalowalnych agentów za pomocą Microsoft Foundry

![Wdrażanie skalowalnych agentów](../../../translated_images/pl/lesson-16-thumbnail.d78cace536bc5d50.webp)

Do tego momentu w kursie budowałeś agentów, którzy działają na twoim laptopie, w notatniku, sterowani przez `az login` i garść zmiennych środowiskowych. To dokładnie właściwy sposób nauki. To nie jest właściwy sposób na uruchomienie agenta, od którego zależą tysiące klientów o 3 nad ranem.

Ta lekcja dotyczy różnicy między „działa na mojej maszynie” a „działa niezawodnie i przystępnie w produkcji.” Zamykamy tę lukę, używając **Microsoft Foundry** i **Microsoft Foundry Agent Service**, budując prawdziwego agenta wsparcia klienta, który ma narzędzia, wyszukiwanie, pamięć, ocenę i monitorowanie.

## Wprowadzenie

Ta lekcja obejmie:

- Różnicę między **agentem prototypowym** a **agentem wdrożonym** oraz dlaczego przejście dotyczy głównie wszystkiego *wokół* modelu.
- **Wzorce wdrożenia** agentów: hostowane po stronie klienta, hostowane jako usługa (Hosted Agents) oraz z orkiestracją przepływu pracy.
- **Cykl życia agenta** w Microsoft Foundry — tworzenie, wersjonowanie, wdrażanie, ocena, obserwacja, wycofanie.
- **Strategie skalowania**: trasowanie modeli, cache’owanie, współbieżność i bezstanowa konstrukcja.
- **Obserwowalność** z OpenTelemetry i śledzeniem Foundry.
- **Optymalizacja kosztów** poprzez dobór modeli, trasowanie i bramki oceny.
- **Kwestie korporacyjne**: nadzór, zatwierdzanie przez człowieka i bezpieczne uruchamianie serwerów MCP w produkcji.

## Cele nauki

Po ukończeniu tej lekcji będziesz potrafił:

- Wybrać odpowiedni wzorzec wdrożenia dla danego obciążenia agenta.
- Wdrożyć agenta do Microsoft Foundry Agent Service, dzięki czemu będzie wersjonowany, zarządzany i obserwowalny.
- Zainstrumentować agenta do śledzenia i powiązać go z potokiem oceny uruchamianym przed każdą wersją.
- Zastosować trasowanie modeli i cache’owanie, aby utrzymać latencję i koszt pod kontrolą w skali.
- Dodać bramkę zatwierdzenia przez człowieka dla działań wysokiego ryzyka i zintegrować serwer MCP w sposób bezpieczny dla produkcji.

## Wymagania wstępne

Ta lekcja zakłada ukończenie wcześniejszych lekcji i znajomość:

- Budowania agentów przy użyciu [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lekcja 14).
- [Użycia narzędzi](../04-tool-use/README.md) (Lekcja 4) i [Agentic RAG](../05-agentic-rag/README.md) (Lekcja 5).
- [Pamięci agenta](../13-agent-memory/README.md) (Lekcja 13) i [Protokół agentic / MCP](../11-agentic-protocols/README.md) (Lekcja 11).
- [Obserwowalności i oceny](../10-ai-agents-production/README.md) (Lekcja 10) — ta lekcja jest jej bezpośrednim rozszerzeniem.

Potrzebujesz także:

- **Subskrypcji Azure** i **projektu Microsoft Foundry** z co najmniej jednym wdrożonym modelem czatu.
- **Azure CLI** z uwierzytelnieniem (`az login`).
- Pythona 3.12+ oraz pakietów z repozytorium [`requirements.txt`](../../../requirements.txt).

## Od prototypu do produkcji: co się faktycznie zmienia

Agent prototypowy i produkcyjny dzielą tę samą podstawową pętlę — rozumowanie, wywoływanie narzędzi, odpowiedź. Zmienia się wszystko wokół tej pętli. Model stanowi może 20% agenta produkcyjnego; pozostałe 80% to operacyjny szkielet.

| Obszar | Prototyp | Produkcja |
| --- | --- | --- |
| **Hosting** | Działa w twoim notatniku | Działa jako hostowana usługa, wersjonowana i wdrażana |
| **Tożsamość** | Twój token `az login` | Tożsamość zarządzana z zakresowym RBAC |
| **Stan** | W pamięci, tracony po restarcie | Zewnętrzny (magazyn wątków, usługa pamięci) |
| **Awaria** | Widisz traceback | Ponowne próby, obejścia, dead-letter, alerty |
| **Koszt** | „To kilka centów” | Śledzony na żądanie, trasowany, cache’owany, budżetowany |
| **Jakość** | Oceniasz „na oko” | Ocena automatyczna przed każdą wersją |
| **Zaufanie** | Zatwierdzasz każdą akcję | Polityka + człowiek w pętli dla ryzykownych działań |

Miej tę tabelę na uwadze. Każda sekcja poniżej odpowiada jednemu z tych wierszy.

## Wzorce wdrożenia agenta

Istnieją trzy wzorce, które będziesz często stosować, czasem łącznie.

Przed wyborem środowiska produkcyjnego porównaj [typy agentów Microsoft na pierwszy rzut oka w Lekcji 02](../02-explore-agentic-frameworks/README.md#typy-agentów-microsoft-na-pierwszy-rzut-oka). Wybierz agenta promptowego Foundry, gdy wystarczą model, instrukcje i narzędzia, lub hostowanego agenta, gdy potrzebujesz własnego frameworka, stanu, middleware lub orkiestracji multi-agenta. Agent promptowy z zestawem Microsoft Copilot (preview) dodaje zarządzaną wieloetapową obsługę plików, narzędzi i umiejętności, lecz Microsoft nie zaleca tej wersji podglądowej do obciążeń produkcyjnych. Zestaw to wybór środowiska wykonawczego dla agenta promptowego, a nie oddzielny typ agenta.

### 1. Agenci hostowani po stronie klienta

Obiekt agenta działa wewnątrz *twojego* procesu aplikacji. Twój kod wywołuje dostawcę modelu bezpośrednio; pętla rozumowania działa w twojej usłudze. To właśnie robiły wszystkie wcześniejsze lekcje.

- **Używaj gdy** potrzebujesz pełnej kontroli nad pętlą, własnego middleware lub gdy wbudowujesz agenta w istniejące zaplecze.
- **Kompromis**: sam zarządzasz skalowaniem, stanem i odpornością.

### 2. Agenci hostowani (Foundry Agent Service)

Zapakuj swój własny kod agenta i framework w kontener. Twój kod jest odpowiedzialny za pętlę rozumowania i orkiestrację; Foundry uruchamia kontener i zapewnia punkt końcowy, tożsamość, skalowanie i obserwowalność. To różni się od agenta promptowego, gdzie Foundry zarządza również orkiestracją.

- **Używaj gdy** potrzebujesz własnego frameworka, stanu, middleware lub orkiestracji multi-agenta z hostingiem zarządzanym przez Foundry.
- **Kompromis**: nadal utrzymujesz logikę agenta i zależności, choć Foundry zarządza hostingiem.

### 3. Przepływy pracy agenta

Wiele agentów (i narzędzi) jest składanych w graf z wyraźnym przepływem sterowania — kroki sekwencyjne, rozgałęzienia, węzły zatwierdzania przez człowieka oraz trwałe punkty kontrolne, które mogą wstrzymać i wznowić działanie. To jest funkcjonalność Microsoft Agent Framework **Workflows** stosowana na skalę wdrożeniową.

- **Używaj gdy** jedno zadanie obejmuje kilku wyspecjalizowanych agentów lub wymaga etapu zatwierdzenia w trakcie działania.
- **Kompromis**: więcej ruchomych części; wymaga obserwowalności na poziomie orkiestracji.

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

## Cykl życia agenta na Microsoft Foundry

Wdrożenie agenta to nie jednorazowa operacja `push`. To pętla, która przypomina cykl wydawniczy oprogramowania, ponieważ dokładnie to jest.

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

Kluczowa idea, podtrzymana z [Lekcji 10](../10-ai-agents-production/README.md): **ocena offline jest bramką, nie dodatkiem.** Nowa wersja agenta nie jest wydana, chyba że przejdzie twoje progi oceny. Obserwowalność online z kolei zasilana jest awariami ze świata rzeczywistego wracającymi do twojego zestawu testów offline. To cała pętla.

## Strategie skalowania

Skalowanie agenta różni się od skalowania bezstanowego API sieciowego, ponieważ każde żądanie może wywołać wiele kosztownych wywołań modeli i narzędzi. Cztery techniki dźwigają większość obciążenia.

**Obsługa żądań bez stanu.** Nie przechowuj stanu użytkownika w pamięci procesu. Przechowuj wątki konwersacji w magazynie wątków Foundry lub usłudze pamięci, aby każda instancja mogła obsłużyć każde żądanie. To pozwala skalować poziomo — dodajesz instancje, bez sesji klejących.

**Trasowanie modeli.** Nie każde żądanie wymaga twojego najmocniejszego (i najdroższego) modelu. Kieruj proste żądania — klasyfikację zamiaru, krótkie odpowiedzi faktograficzne — do małego, szybkiego modelu, a duży model rezerwuj do prawdziwego rozumowania. Foundry's **Model Router** może zrobić to za ciebie, albo możesz zaimplementować lekki klasyfikator samodzielnie. Zbudujesz wersję DIY na laboratorium.

**Cache’owanie odpowiedzi.** Wiele zapytań wsparcia to niemal duplikaty („jak zresetować hasło?”). Cache’uj odpowiedzi na często zadawane pytania i serwuj je bez odwołań do modelu. Nawet umiarkowany wskaźnik trafień cache’a znacząco obniża koszty i latencję.

**Współbieżność i backpressure.** Dostawcy modeli mają limity szybkości. Ograniczaj współbieżność, stosuj ponowne próby z wykładniczym opóźnieniem, i reaguj łagodnie na błędy (kolejkowana odpowiedź „pracujemy nad tym” jest lepsza niż błąd 500).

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

## Obserwowalność w produkcji

Nie możesz operować tym, czego nie widzisz. Jak omawiano w Lekcji 10, Microsoft Agent Framework natywnie emituje ślady **OpenTelemetry** — każde wywołanie modelu, narzędzia i krok orkiestracji staje się zakresem. W produkcji eksportujesz te zakresy do Microsoft Foundry (lub dowolnego backendu zgodnego z OTel), co pozwala:

- Śledzić pojedynczą skargę klienta od początku do końca, obejmując każde wywołanie modelu i narzędzia.
- Obserwować latencję p50/p95 i koszt na żądanie w czasie.
- Wykrywać skoki wskaźnika błędów i anomalie kosztów zanim zauważą je użytkownicy (lub dział finansowy).

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Atrybuty takie jak `customer.tier` i `routed.model` przekształcają ścianę śladów w pytania dające się odpowiedzieć („czy klienci korporacyjni są zbyt często kierowani do małego modelu?”).

## Optymalizacja kosztów

Koszt w agentach produkcyjnych dominuje przez tokeny. Trzy dźwignie, w kolejności wpływu:

1. **Dopasuj rozmiar modelu.** Mały model, który przejdzie twoją bramkę oceny, jest prawie zawsze tańszy niż duży, który również ją przechodzi. Użyj oceny, by *udowodnić*, że mały model jest wystarczająco dobry, zamiast z ostrożności wybierać największy.
2. **Trasuj według złożoności.** Jak wyżej — płać cenę modelu dużego tylko za żądania potrzebujące takiego rozumowania.
3. **Cache’uj agresywnie.** Najtańsze wywołanie modelu to takie, którego nigdy nie wykonasz.

Bramki oceny i kontrola kosztów to ta sama dyscyplina widziana pod dwoma kątami: ocena mówi ci *minimum jakości*, trasowanie i cache utrzymują koszt możliwe blisko tego minimum.

## Wymogi korporacyjne wdrożenia

**Nadzór.** Agenci hostowani dziedziczą RBAC Foundry, bezpieczeństwo treści i audyt logów. Przydziel każdemu agentowi zarządzaną tożsamość z minimalnym niezbędnym uprawnieniem — dostęp tylko do odczytu bazy wiedzy, ograniczony dostęp do API ticketów, nic więcej.

**Człowiek w pętli.** Niektóre działania są zbyt ważne, by je automatyzować bezpośrednio — wydanie zwrotu, usunięcie konta, eskalacja do zespołu prawnego. Microsoft Agent Framework wspiera narzędzia wymagające **zatwierdzenia**: agent proponuje działanie, wykonanie jest wstrzymane, człowiek zatwierdza lub odrzuca, a przepływ pracy jest wznawiany. Poznałeś tę prymitywę w [Lekcji 6](../06-building-trustworthy-agents/README.md); tutaj ją wdrażasz.

**MCP w produkcji.** [MCP](../11-agentic-protocols/README.md) pozwala twojemu agentowi korzystać z zewnętrznych narzędzi przez standardowy interfejs. W produkcji traktuj każdy serwer MCP jako granicę niepewną: przypnij wersję serwera, uruchamiaj z zakresową tożsamością, waliduj jego wyniki i nigdy nie ujawniaj mu sekretów. Serwer MCP to zależność, a zależności są łatane, audytowane i mają limity.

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

Te trzy diagramy — rozwój, wdrożenie, wykonanie — to ten sam agent na trzech etapach życia. Następujące laboratorium przeprowadzi cię przez jego budowę.

## Laboratorium praktyczne: agent wsparcia klienta gotowy do produkcji

Otwórz [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) i przejdź przez cały materiał. Złożysz **agenta wsparcia klienta Contoso** z uwzględnieniem wszystkich wymagań produkcyjnych:

1. **Wywoływanie narzędzi** — sprawdzanie statusu zamówienia i otwieranie zgłoszeń serwisowych.
2. **RAG** — odpowiadanie na pytania dotyczące polityki z bazy wiedzy (Azure AI Search, z awaryjnym fallbackiem w pamięci, żeby notatnik działał bez zasobu Search).
3. **Pamięć** — pamiętanie klienta w kolejnych turach rozmowy.
4. **Trasowanie modeli** — klasyfikator złożoności kieruje każde żądanie do małego lub dużego modelu.
5. **Cache’owanie odpowiedzi** — powtarzające się pytania serwowane z cache’a.
6. **Zatwierdzenie człowieka** — zwroty powyżej progu zatrzymują się na zatwierdzenie człowieka.
7. **Potok oceny** — mały zestaw testów offline ocenia agenta i działa jako bramka wydawnicza.
8. **Obserwowalność** — śledzenie OpenTelemetry dla każdego żądania.

### Przewodnik krok po kroku

Notatnik jest zorganizowany tak, aby każdy aspekt produkcyjny był samodzielną, uruchamialną sekcją. Jego sercem jest obsługa żądań z trasowaniem i cache’owaniem:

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

Bramką oceny blokującą wydanie wygląda tak:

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

Czytaj każdą linijkę — notatnik celowo utrzymuje prymitywy małe, więc nic nie jest ukryte za wywołaniem frameworka.

## Walidacja wdrożonego agenta za pomocą testów dymnych

Bramka oceny powyżej działa *offline* na obiekcie twojego agenta. Po wdrożeniu jako Hosted Agent potrzebujesz jeszcze jednej, jeszcze tańszej kontroli: **czy wdrożony punkt końcowy faktycznie odpowiada?**

„Pomyślne” wdrożenie tylko dowodzi, że płaszczyzna kontrolna zaakceptowała definicję — nie dowodzi, że agent odpowiada. Brak zależności, błędne trasowanie modeli lub wygasłe połączenie mogą pozostawić zielone wdrożenie, które nie zwraca nic. **Test dymny** wychwytuje to w kilka sekund, przy każdym wdrożeniu, bez kosztu pełnej oceny.

To repozytorium dostarcza gotowy potok testów dymnych oparty na GitHub Action [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test):

- **Katalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) zawiera prompti i asercje dla agenta wsparcia Contoso (odpowiedzi oparte na polityce, wyszukiwanie zamówień, trzymanie się tematu oraz ciągłość wątków wieloturnowych). Katalogi agentów z innych lekcji znajdują się obok — zobacz [`tests/README.md`](../tests/README.md).
- **Workflow** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) loguje się przez Azure OIDC i przesyła POST-em każdy prompt do endpointu Responses agenta, przerywając zadanie w przypadku niespełnienia asercji.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Uruchom to z zakładki **Actions** po wdrożeniu agenta, podając endpoint projektu Foundry i nazwę agenta. Tożsamość federowana wymaga roli **Azure AI User** w zakresie projektu Foundry. Warstwy możesz sobie wyobrazić jako piramidę: testy dymne (czy jest dostępny i odpowiada?) uruchamiane przy każdym wdrożeniu, ocena offline (czy jest wystarczająco dobra do wysłania?) uruchamiana przed promocją oraz ocena online (jak sobie radzi w środowisku produkcyjnym?) uruchamiana ciągle.

## Sprawdzenie wiedzy

Przetestuj swoją wiedzę przed przejściem do zadania.

**1. Około jaką część produkcyjnego agenta stanowi "model", a co to jest reszta?**

<details>
<summary>Odpowiedź</summary>

Model jest mniejszością systemu — często podaje się około 20%. Reszta to operacyjny szkielet: hosting i wersjonowanie, tożsamość i RBAC, wyodrębniony stan, obsługa błędów, śledzenie kosztów, ocena oraz kontrola z udziałem człowieka. Przejście do produkcji to w dużej mierze budowanie wszystkiego *wokół* pętli rozumowania.
</details>

**2. Kiedy wybierzesz Hosted Agenta zamiast klienta-hostowanego?**

<details>
<summary>Odpowiedź</summary>

Wybierz hostowanego agenta, gdy chcesz zachować własny framework i pętlę rozumowania, a Foundry zarządza hostingiem kontenerów, endpointem, skalowaniem, tożsamością i obserwowalnością. Nadal zarządzasz kodem i zależnościami. Wybierz klienta-hostowanego, gdy kod musi pozostać w twoim własnym procesie aplikacyjnym; wybierz agenta promptowego, gdy chcesz, aby Foundry zarządzało także orkiestracją.
</details>

**3. Dlaczego skalowalny agent musi być bezstanowy w pamięci własnego procesu?**

<details>
<summary>Odpowiedź</summary>

Aby dowolna instancja mogła obsłużyć dowolne zapytanie, co umożliwia skalowanie poziome bez sesji stałych. Stan konwersacji na użytkownika zewnętrznie przechowywany jest w magazynie wątków lub usłudze pamięciowej. Gdyby stan był w pamięci procesu, zostałby utracony przy restarcie i nie można byłoby swobodnie rozdzielać obciążenia.
</details>

**4. Jaki problem rozwiązuje kierowanie modeli i jak się to ma do oceny?**

<details>
<summary>Odpowiedź</summary>

Kierowanie wysyła proste żądania do małego, taniego i szybkiego modelu, a duży model rezerwuje się do rzeczywistego rozumowania, kontrolując zarówno opóźnienia, jak i koszty. Odnosi się to do oceny, ponieważ to ocena *udowadnia*, że mały model jest wystarczająco dobry dla danej klasy zapytań — kierowanie bez oceny to zgadywanie.
</details>

**5. Czym jest "brama oceny" i gdzie występuje w cyklu życia?**

<details>
<summary>Odpowiedź</summary>

Brama oceny uruchamia zbiór testów offline na nowej wersji agenta i blokuje wdrożenie, jeśli współczynnik zaliczeń nie przekracza progu. Znajduje się między "wersją" a "wdrożeniem" w cyklu życia, czyniąc jakość warunkiem wstępnym do wydania zamiast czymś, co sprawdza się po wysłaniu.
</details>

**6. Dlaczego serwer MCP powinien być traktowany jako nieufna granica w produkcji?**

<details>
<summary>Odpowiedź</summary>

Ponieważ jest to zewnętrzne zależne wywołanie twojego agenta. Powinieneś przypiąć jego wersję, uruchamiać z ograniczoną tożsamością, walidować jego wyniki, ograniczać liczbę wywołań i nigdy nie udostępniać mu sekretów — tę samą dyscyplinę stosujesz wobec każdego zależnego systemu trzeciej strony. Jego rezultaty wpływają na rozumowanie twojego agenta, więc niezwalidowane zaufanie to ryzyko bezpieczeństwa.
</details>

**7. Która pojedyncza zmiana zwykle ma największy wpływ na koszt agenta produkcyjnego i dlaczego?**

<details>
<summary>Odpowiedź</summary>

Dobór właściwego rozmiaru modelu — użycie najmniejszego modelu, który nadal przechodzi bramę oceny. Koszty w dużej mierze zależą od tokenów, a mniejszy model spełniający wymogi jakości zwykle jest tańszy niż większy. Pamięć podręczna i kierowanie obniżają koszty dalej, ale wybór właściwego bazowego modelu ma największy podstawowy efekt.
</details>

**8. Jaką rolę odgrywają atrybuty span takie jak `customer.tier` i `routed.model` w obserwowalności?**

<details>
<summary>Odpowiedź</summary>

Przekształcają surowe ślady w pytania biznesowe, na które można odpowiedzieć. Bez atrybutów masz ścianę spanów; z nimi możesz zapytać "czy klienci klasy enterprise są zbyt często kierowani do małego modelu?" albo "który model obsługuje nasze najwolniejsze żądania?" Atrybuty to sposób, w jaki dzielisz telemetrię według wymiarów ważnych dla twojej operacji.
</details>

## Zadanie

Weź agenta wsparcia klienta z laboratorium i zabezpiecz go pod kątem konkretnego scenariusza: **agenta wsparcia rozliczeń subskrypcji dla firmy SaaS.**

Twoje zgłoszenie powinno:

1. **Zamień narzędzia** na te związane z rozliczeniami: `get_subscription_status`, `get_invoice` i `issue_credit` (kredyty powyżej 50$ wymagają zatwierdzenia przez człowieka).
2. **Dodaj trzy dokumenty RAG** dotyczące polityki zwrotów firmy, cyklu rozliczeniowego i polityki anulowania.
3. **Rozszerz zestaw oceny** do co najmniej ośmiu przypadków, w tym co najmniej dwóch, które *powinny* wywołać ścieżkę zatwierdzenia przez człowieka, i potwierdź, że brama oceny poprawnie przepuszcza lub odrzuca.
4. **Dodaj jeden raport kosztów**: po uruchomieniu dziesięciu mieszanych zapytań przez agenta, wydrukuj, ile z nich trafiło do małego modelu, ile do dużego modelu i ile zostało obsłużonych z pamięci podręcznej.

Napisz krótki akapit (w komórce markdown) wyjaśniający, którą regułę kierowania modelem wybrałeś i jak zweryfikowałbyś ją na rzeczywistym ruchu. Nie ma jednej poprawnej odpowiedzi — oceniana jest spójność powiązania kwestii produkcyjnych.

## Podsumowanie

W tej lekcji przeniosłeś agenta z prototypu do produkcji z Microsoft Foundry:

- Skok do produkcji to w głównej mierze **szkielet operacyjny** wokół modelu — hosting, tożsamość, stan, obsługa błędów, koszty, jakość i zaufanie.
- Poznałeś trzy **wzorce wdrożeń** — hostowane przez klienta, Hosted Agents oraz Agent Workflows — i kiedy każdy z nich pasuje.
- Przeszedłeś przez **cykl życia agenta**, gdzie ocena offline **pełni rolę bramy wydania**, a obserwowalność online przekazuje błędy z powrotem do zestawu testowego.
- Zastosowałeś **strategie skalowania** — projekt bezstanowy, kierowanie modelem, buforowanie i ograniczoną współbieżność — i połączyłeś je z **optymalizacją kosztów**.
- Podłączyłeś **kontrole korporacyjne**: RBAC, zatwierdzenie z udziałem człowieka oraz bezpieczną integrację MCP do produkcji.
- Zbudowałeś **agent obsługi klienta gotowy do produkcji**, który łączy wszystkie te aspekty w działający kod.

Następna lekcja to podróż w przeciwnym kierunku: zamiast skalować agentów w chmurze, sprowadzisz ich *na dół* na pojedynczą maszynę deweloperską i uruchomisz całkowicie lokalnie.

## Dodatkowe materiały

- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Dokumentacja Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/agents/overview" target="_blank">Przegląd usługi Microsoft Foundry Agent</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/ai-foundry/openai/concepts/model-router" target="_blank">Model Router w Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Poprzednia lekcja

[Budowanie agentów komputerowego użytku (CUA)](../15-browser-use/README.md)

## Następna lekcja

[Tworzenie lokalnych agentów AI](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->