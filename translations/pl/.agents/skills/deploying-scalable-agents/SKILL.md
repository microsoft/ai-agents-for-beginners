---
name: deploying-scalable-agents
license: MIT
---
# Wdrażanie skalowalnych agentów za pomocą Microsoft Foundry

> Umiejętność uzupełniająca do [Lekcja 16 – Wdrażanie skalowalnych agentów](../../../16-deploying-scalable-agents/README.md).
> Pomóż uczącemu się przenieść agenta z prototypu do skalowalnego, obserwowalnego
> wdrożenia produkcyjnego. Każde zalecenie opieraj na treści lekcji i
> uruchamialnym notatniku; nie wymyślaj interfejsów API Foundry.

## Wyzwalacze

Aktywuj tę umiejętność, gdy osoba ucząca się chce:
- Wdrożyć agenta w Microsoft Foundry jako **hostowanego agenta** i zapewnić mu wersjonowanie oraz/obserwowalność.
- Wybrać między wzorcami wdrażania **agentów hostowanych przez klienta, hostowanych agentów i przepływów pracy agentów** .
- Dodać **routing modeli**, **buforowanie odpowiedzi**, lub **ograniczoną współbieżność** w celu kontrolowania opóźnień i kosztów.
- Dodać **bramkę ewaluacyjną** zapobiegającą wdrożeniu złej wersji agenta.
- Dodać **etap zatwierdzania przez człowieka** dla działań wysokiego ryzyka.
- Oprzyrządować agenta za pomocą **śledzenia OpenTelemetry** na potrzeby obserwowalności w środowisku produkcyjnym.
- **Przeprowadzić test dymny** wdrożonego agenta jako szybką kontrolę po wdrożeniu.

## Podstawowy model myślowy

Agent produkcyjny to głównie szkielet operacyjny *otaczający* model (~80%),
a nie sam model. Przyporządkuj każde zalecenie do jednego z tych zagadnień:

| Zagadnienie | Prototyp → produkcja |
|---------|------------------------|
| Hosting | notatnik → wersjonowana usługa hostowana |
| Tożsamość | twoja `az login` → tożsamość zarządzana + ograniczony zakres RBAC |
| Stan | pamięć w pamięci → zewnętrzny magazyn/pamięci wątków |
| Błędy | ślad stosu → ponowienia, rozwiązania zastępcze, alerty |
| Koszt | „kilka centów” → śledzony, kierowany, buforowany i objęty budżetem |
| Jakość | ocena na oko → automatyczna bramka ewaluacyjna |
| Zaufanie | zatwierdzasz Ty → zasady + udział człowieka |

## Wzorce wdrażania (wybierz jeden lub połącz kilka)

1. **Agent hostowany przez klienta** — pętla rozumowania działa w Twoim procesie. Maksymalna kontrola; odpowiadasz za skalowanie/i stan.
2. **Agent hostowany (Foundry Agent Service)** — Foundry hostuje pętlę, przechowuje wątki, wymusza RBAC i/bezpieczeństwo treści oraz wyświetla agenta w portalu. Mniejsza kontrola, znacznie mniej zadań operacyjnych.
3. **Przepływ pracy agenta** — wielu agentów/i narzędzi połączonych w graf z rozgałęzieniami, węzłami zatwierdzania i trwałymi punktami kontrolnymi.

## Cykl życia (pętla wdrażania agenta)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Ewaluacja offline to bramka, a nie dodatek na później** — wersja nie zostaje wdrożona,
dopóki nie przekroczy progu. Obserwowalność online przekazuje rzeczywiste błędy z powrotem
do zestawu testów offline.

## Sposoby skalowania i ograniczania kosztów (w kolejności priorytetów)

1. **Dobierz odpowiedni rozmiar modelu** — używaj najmniejszego modelu, który przechodzi przez bramkę ewaluacyjną.
2. **Kieruj według złożoności** — mały,/szybki model do prostych żądań, duży model do rzeczywistego rozumowania (własny klasyfikator lub Foundry Model Router).
3. **Buforuj** — obsługuj niemal identyczne żądania bez wywoływania modelu.
4. **Projekt bezstanowy + ograniczona współbieżność** — przenieś stan na zewnątrz; ponawiaj próby z opóźnieniem.

## Kluczowe wzorce do odtworzenia

Wskaż uczącemu się te elementy w notatniku
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Obsługa żądania**: buforowanie → routing według złożoności → zakres śledzenia → uruchomienie → buforowanie.
- **Bramka ewaluacyjna**: oceń offline zestaw testowy; zwróć `pass_rate >= threshold` i wdrażaj tylko wtedy, gdy ma wartość true.
- **Zatwierdzanie przez człowieka**: `@tool(approval_mode="always_require")` w przypadku działań takich jak duże zwroty pieniędzy.
- **Śledzenie**: obejmij każde żądanie `tracer.start_as_current_span(...)` i ustaw atrybuty, takie jak `routed.model`, `customer.id`.

## Testowanie dymne wdrożonego agenta

Po wdrożeniu sprawdź, czy punkt końcowy rzeczywiście odpowiada (zielone wdrożenie nadal może być
nieme). Użyj akcji [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
za pomocą [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
z katalogiem w [`tests/`](../../../tests/README.md). Narzędzie wykonujące test wysyła POST dla każdego
promptu do `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
i sprawdza tekst odpowiedzi. Użyj **Foundry Agent Consumer** dla agenta lub
dla projektu obsługującego wielu agentów. Poproś o token dla odbiorcy Foundry.

Zastosuj kolejne bramki: **test dymny** (osiągalny/odpowiadający; przy każdym wdrożeniu) → **ewaluacja
offline** (wystarczająco dobry do wdrożenia przed awansem) → **ewaluacja online** (jak
sprawdza się w rzeczywistym użyciu — ciągłe).

## Kontrole dla przedsiębiorstw

- **RBAC**: przypisz każdemu hostowanemu agentowi tożsamość zarządzaną z minimalnymi wymaganymi uprawnieniami.
- **MCP w środowisku produkcyjnym**: traktuj każdy serwer MCP jako niezaufaną granicę — przypnij wersję, ogranicz zakres jego tożsamości, weryfikuj dane wyjściowe, ograniczaj liczbę żądań i nigdy nie ujawniaj wpisów tajnych.

## Zabezpieczenia dla asystenta

- Preferuj kanoniczny wzorzec `FoundryChatClient(...)` + `provider.as_agent(...)` stosowany w całym kursie.
- Nie obiecuj wyników na żywo z Azure, których nie zweryfikowano; zalecaj przepływ pracy testu dymnego, aby potwierdzić wdrożenie.
- Łącz zalecenia dotyczące ewaluacji i kosztów: zestawy ewaluacyjne wyznaczają dolny próg jakości, a routing/i buforowanie utrzymują koszty blisko tego progu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->