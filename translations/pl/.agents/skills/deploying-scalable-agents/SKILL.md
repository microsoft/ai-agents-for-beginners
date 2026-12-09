---
name: deploying-scalable-agents
license: MIT
---
# Wdrażanie skalowalnych agentów za pomocą Microsoft Foundry

> Umiejętność uzupełniająca do [Lekcja 16 – Wdrażanie skalowalnych agentów](../../../16-deploying-scalable-agents/README.md).
> Pomóż uczniowi przenieść agenta z prototypu do skalowalnego, monitorowalnego
> wdrożenia produkcyjnego. Oprzyj każde zalecenie na treści lekcji i
> uruchamialnym notesie; nie wymyślaj interfejsów API Foundry.

## Wyzwalacze

Aktywuj tę umiejętność, gdy uczeń chce:
- Wdrożyć agenta w Microsoft Foundry jako **agenta hostowanego** oraz zapewnić mu wersjonowanie i możliwość monitorowania.
- Wybrać między wzorcami wdrażania **hostowanego po stronie klienta, agenta hostowanego i przepływu pracy agenta**.
- Dodać **routing modeli**, **buforowanie odpowiedzi** lub **ograniczoną współbieżność**, aby kontrolować opóźnienia i koszty.
- Dodać **bramkę ewaluacyjną**, aby nie dopuścić do wdrożenia nieudanej wersji agenta.
- Dodać etap **zatwierdzania przez człowieka w pętli** dla działań wysokiego ryzyka.
- Oprzyrządować agenta za pomocą śledzenia **OpenTelemetry**, aby zapewnić obserwowalność na produkcji.
- **Przeprowadzić test dymny** wdrożonego agenta jako szybką kontrolę po wdrożeniu.

## Podstawowy model mentalny

Agent produkcyjny to w większości szkielet operacyjny *otaczający* model (~80%),
a nie sam model. Przyporządkuj każde zalecenie do jednego z tych obszarów:

| Obszar | Prototyp → Produkcja |
|---------|------------------------|
| Hosting | notes → wersjonowana usługa hostowana |
| Tożsamość | twoje `az login` → tożsamość zarządzana + ograniczone RBAC |
| Stan | w pamięci → zewnętrzny magazyn wątków/pamięci |
| Błędy | ślad stosu → ponowne próby, rozwiązania awaryjne, alerty |
| Koszt | „kilka centów” → śledzony, kierowany, buforowany, budżetowany |
| Jakość | ocena wzrokowa → zautomatyzowana bramka ewaluacyjna |
| Zaufanie | zatwierdzasz samodzielnie → zasady + człowiek w pętli |

## Wzorce wdrażania (wybierz jeden lub połącz kilka)

1. **Hostowany po stronie klienta** — pętla rozumowania działa w Twoim procesie. Maksymalna kontrola; odpowiadasz za skalowanie i stan.
2. **Agent hostowany (Foundry Agent Service)** — Foundry hostuje pętlę, przechowuje wątki, wymusza RBAC i bezpieczeństwo treści oraz wyświetla agenta w portalu. Mniejsza kontrola, znacznie mniejszy zakres operacyjny.
3. **Przepływ pracy agenta** — wielu agentów/narzędzi połączonych w graf z rozgałęzieniami, węzłami zatwierdzania i trwałymi punktami kontrolnymi.

## Cykl życia (pętla wdrażania agenta)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Ewaluacja offline to bramka, a nie dodatek na później** — wersja nie zostaje wdrożona,
dopóki nie przekroczy progu. Obserwowalność online przekazuje rzeczywiste błędy z powrotem
do zestawu testów offline.

## Dźwignie skalowania i kontroli kosztów (w kolejności priorytetów)

1. **Dobierz odpowiedni rozmiar modelu** — użyj najmniejszego modelu, który przechodzi bramkę ewaluacyjną.
2. **Kieruj według złożoności** — mały/szybki model do prostych żądań, duży model do rzeczywistego rozumowania (własny klasyfikator lub Foundry Model Router).
3. **Buforuj** — obsługuj niemal identyczne żądania bez wywoływania modelu.
4. **Projekt bezstanowy + ograniczona współbieżność** — przenieś stan na zewnątrz; ponawiaj próby z rosnącym opóźnieniem.

## Kluczowe wzorce do odtworzenia

Wskaż uczniowi te elementy z notesu
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Obsługa żądań**: buforowanie → kierowanie według złożoności → zakres śledzenia → uruchomienie → buforowanie.
- **Bramka ewaluacyjna**: oceń offline zestaw testowy; zwróć `pass_rate >= threshold` i wdrażaj tylko wtedy, gdy ma wartość true.
- **Zatwierdzanie przez człowieka**: `@tool(approval_mode="always_require")` w przypadku działań takich jak wysokie zwroty pieniędzy.
- **Śledzenie**: opakuj każde żądanie w `tracer.start_as_current_span(...)` i ustaw atrybuty takie jak `routed.model`, `customer.id`.

## Testowanie dymne wdrożonego agenta

Po wdrożeniu sprawdź, czy punkt końcowy faktycznie odpowiada (wdrożenie może zakończyć się pomyślnie, a mimo to
agent może milczeć). Użyj akcji [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
za pośrednictwem [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
z katalogiem w [`tests/`](../../../tests/README.md). Narzędzie wykonujące testy wysyła metodą POST każde
polecenie do `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
i sprawdza tekst odpowiedzi. Użyj **Foundry Agent Consumer** dla agenta albo
dla projektu obsługującego wielu agentów. Zażądaj tokenu dla odbiorców Foundry.

Zastosuj warstwowe bramki: **test dymny** (osiągalność/odpowiadanie, przy każdym wdrożeniu) → **ewaluacja
offline** (czy jakość jest wystarczająca do wdrożenia, przed promocją) → **ewaluacja
online** (jak agent radzi sobie w rzeczywistych warunkach, w sposób ciągły).

## Kontrole korporacyjne

- **RBAC**: nadaj każdemu hostowanemu agentowi tożsamość zarządzaną z minimalnymi uprawnieniami.
- **MCP na produkcji**: traktuj każdy serwer MCP jako niezaufaną granicę — przypnij wersję, ogranicz zakres jego tożsamości, weryfikuj dane wyjściowe, ograniczaj częstotliwość żądań, nigdy nie ujawniaj sekretów.

## Zabezpieczenia dla asystenta

- Preferuj kanoniczny wzorzec `FoundryChatClient(...)` + `provider.as_agent(...)` stosowany w całym kursie.
- Nie obiecuj wyników na żywo z platformy Azure, których nie zweryfikowano; zalecaj przepływ pracy testu dymnego, aby potwierdzić wdrożenie.
- Łącz zalecenia dotyczące ewaluacji i kosztów: ewaluacja wyznacza minimalny poziom jakości, a routing/buforowanie pomagają utrzymać koszty na poziomie zbliżonym do tego minimum.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->