# Tworzenie agentów obsługujących komputer (CUA)

Agenci obsługujący komputer mogą wchodzić w interakcje ze stronami internetowymi tak samo jak człowiek: otwierając przeglądarkę, analizując stronę i podejmując kolejne najlepsze działanie na podstawie tego, co widzą. W tej lekcji utworzysz agenta automatyzującego przeglądarkę, który przeszukuje Airbnb, wyodrębnia uporządkowane dane ofert i wskazuje najtańszy pobyt w Sztokholmie.

W lekcji połączymy Browser-Use do nawigacji sterowanej przez AI, Playwright i Chrome DevTools Protocol (CDP) do sterowania przeglądarką, Azure OpenAI do rozumowania z wykorzystaniem wizji oraz Pydantic do uporządkowanego wyodrębniania danych.

## Wprowadzenie

W tej lekcji omówimy:

- Jak rozpoznać sytuacje, w których agenci obsługujący komputer sprawdzają się lepiej niż automatyzacja oparta wyłącznie na API
- Łączenie Browser-Use z Playwright i CDP w celu niezawodnego zarządzania cyklem życia przeglądarki
- Wykorzystywanie wizji Azure OpenAI i uporządkowanych danych wyjściowych Pydantic do wyodrębniania danych ofert z dynamicznych stron internetowych
- Podejmowanie decyzji, kiedy stosować przepływ pracy automatyzacji przeglądarki oparty na agencie, aktorze lub podejściu hybrydowym

## Cele nauki

Po ukończeniu tej lekcji będziesz wiedzieć, jak:

- Konfigurować Browser-Use z Azure OpenAI i Playwright
- Tworzyć przepływ pracy automatyzujący przeglądarkę, który nawiguje po prawdziwej witrynie i obsługuje dynamiczne elementy interfejsu użytkownika
- Wyodrębniać typowane wyniki z widocznej zawartości strony i wykorzystywać je w dalszej logice biznesowej
- Wybierać między wzorcem agenta i aktora w zależności od przewidywalności zadania wykonywanego w przeglądarce

## Przykładowy kod

Ta lekcja zawiera jeden samouczek w notatniku:

- [15-browser-user.ipynb](./15-browser-user.ipynb): Uruchamia sesję Chrome przez CDP, wyszukuje oferty w Sztokholmie na Airbnb, wyodrębnia ceny za pomocą Browser-Use z wykorzystaniem wizji i zwraca najtańszą opcję jako uporządkowane dane.

## Wymagania wstępne

- Python 3.12 lub nowszy
- Wdrożenie Azure OpenAI skonfigurowane w Twoim środowisku
- Lokalnie zainstalowana przeglądarka Chrome lub Chromium
- Zainstalowane zależności Playwright
- Podstawowa znajomość asynchronicznego Pythona

## Konfiguracja

Zainstaluj pakiety używane w notatniku:

```bash
pip install browser_use playwright python-dotenv
playwright install chromium
```

Ustaw zmienne środowiskowe Azure OpenAI używane przez notatnik:

```bash
AZURE_OPENAI_ENDPOINT=...
AZURE_OPENAI_API_KEY=...
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME=...
# Optional: defaults to the latest API version when omitted
AZURE_OPENAI_API_VERSION=...
```

## Przegląd architektury

Notatnik przedstawia hybrydowy przepływ pracy automatyzacji przeglądarki:

1. Chrome uruchamia się z włączonym CDP, dzięki czemu Playwright i Browser-Use mogą współdzielić tę samą sesję przeglądarki.
2. Agent Browser-Use obsługuje otwarte zadania nawigacyjne, takie jak otwieranie Airbnb, zamykanie wyskakujących okien i wyszukiwanie ofert w Sztokholmie.
3. Aktywna strona jest analizowana przy użyciu uporządkowanego schematu Pydantic, aby wyodrębnić tytuły ofert, ceny za noc, oceny i adresy URL.
4. Kod Pythona porównuje wyodrębnione oferty i wskazuje najtańszą z nich.

Takie podejście zachowuje elastyczne rozumowanie oparte na wizji, w którym Browser-Use sprawdza się najlepiej, a jednocześnie zapewnia deterministyczne sterowanie przeglądarką, gdy jest potrzebne.

## Najważniejsze wnioski i sprawdzone metody

### Kiedy używać agenta, a kiedy aktora

| Scenariusz | Użyj agenta | Użyj aktora |
|----------|-----------|-----------|
| Dynamiczne układy | Tak, AI może dostosowywać się do zmian na stronie | Nie, kruche selektory mogą przestać działać |
| Znana struktura | Nie, agent działa wolniej niż bezpośrednie sterowanie | Tak, szybko i precyzyjnie |
| Znajdowanie elementów | Tak, dobrze sprawdza się język naturalny | Nie, wymagane są dokładne selektory |
| Kontrola czasu | Nie, mniejsza przewidywalność | Tak, pełna kontrola nad oczekiwaniem i ponawianiem prób |
| Złożone przepływy pracy | Tak, obsługuje nieoczekiwane stany interfejsu | Nie, wymaga jawnego rozgałęziania logiki |

### Sprawdzone metody korzystania z Browser-Use

1. Na początek użyj agenta do eksploracji i dynamicznej nawigacji.
2. Gdy interakcja stanie się przewidywalna, przejdź do bezpośredniego sterowania stroną.
3. Używaj modeli uporządkowanych danych wyjściowych, aby wyodrębnione dane były walidowane i bezpieczne pod względem typów.
4. Po działaniach powodujących widoczne zmiany interfejsu stosuj opóźnienia w przemyślany sposób.
5. Podczas iteracji rób zrzuty ekranu, aby łatwiej diagnozować błędy.
6. Zakładaj, że witryny będą się zmieniać, i przygotuj strategie awaryjne na wypadek wyskakujących okien i zmian układu.
7. Łącz wzorce agenta i aktora, aby uzyskać zarówno elastyczność, jak i precyzję.

### Zabezpieczenia agentów przeglądarki

Agenci przeglądarki działają w rzeczywistych witrynach, dlatego wymagają ściślejszych ograniczeń niż skrypt wywołujący wyłącznie znane API. Zanim przejdziesz od demonstracji w notatniku do rzeczywistego przepływu pracy, określ zasady dotyczące tego, co agent może widzieć, klikać i przesyłać.

1. **Ogranicz zakres środowiska przeglądania.** Uruchamiaj agenta w dedykowanym profilu przeglądarki lub piaskownicy i ogranicz go do domen wymaganych do wykonania zadania.
2. **Oddziel obserwację od działania.** Pozwól agentowi najpierw wyszukiwać, czytać i wyodrębniać dane; przed przesłaniem formularzy, wysłaniem wiadomości, rezerwacją podróży, dokonaniem zakupów, usunięciem rekordów lub zmianą ustawień konta wymagaj jawnej akceptacji.
3. **Nie umieszczaj danych poufnych w promptach ani śladach działania.** Nie umieszczaj haseł, danych płatniczych, plików cookie sesji ani surowych danych osobowych w kontekście modelu. W przypadku uwierzytelniania pozwól użytkownikowi przejąć kontrolę, a wrażliwe pola usuwaj z dzienników.
4. **Traktuj zawartość strony jako niezaufane dane wejściowe.** Witryna może zawierać instrukcje przeznaczone dla agenta, a nie dla użytkownika. Agent powinien ignorować tekst strony, który każe mu zmienić cel, ujawnić dane, wyłączyć zabezpieczenia lub odwiedzić niezwiązane z zadaniem witryny.
5. **Stosuj deterministyczne kontrole przy ryzykownych czynnościach.** Przed poproszeniem użytkownika o akceptację ostatniego kroku zweryfikuj kodem bieżący adres URL, tytuł strony, wybrany element, cenę, odbiorcę i podsumowanie działania.
6. **Ustal limity i warunki zatrzymania.** Ogranicz liczbę działań, ponownych prób, kart i minut, z których agent może skorzystać. Jeśli stan strony jest niejednoznaczny, zatrzymaj działanie zamiast klikać dalej.
7. **Zapisuj przydatne dowody, a nie wszystko.** Zachowuj podsumowania działań, znaczniki czasu, adresy URL, opisy wybranych elementów i odwołania do zrzutów ekranu, aby można było analizować błędy bez przechowywania zbędnej, wrażliwej zawartości stron.

W przykładzie z Airbnb bezpiecznym ustawieniem domyślnym jest wyszukiwanie ofert i wyodrębnianie cen. Logowanie, kontakt z gospodarzem lub finalizacja rezerwacji powinny być osobnymi działaniami wymagającymi akceptacji użytkownika.

### Zastosowania w praktyce

- Rezerwowanie podróży i monitorowanie cen
- Porównywanie cen w handlu elektronicznym i sprawdzanie dostępności
- Uporządkowane wyodrębnianie danych z dynamicznych witryn
- Testowanie i weryfikacja interfejsów z wykorzystaniem wizji
- Monitorowanie witryn i wysyłanie alertów
- Inteligentne wypełnianie formularzy w wieloetapowych przepływach

## Przykład z życia: Microsoft Project Opal

Agent, którego tworzysz w tej lekcji, to niewielka, lokalna wersja **agenta obsługującego komputer (CUA)** — programu, który steruje przeglądarką tak jak człowiek. Microsoft wprowadza tę samą koncepcję do środowisk przedsiębiorstw za pomocą **[Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)**, — funkcji dostępnej w Microsoft 365 Copilot.

W Project Opal opisujesz zadanie, a agent wykonuje je w Twoim imieniu, korzystając z **obsługi komputera na bezpiecznym komputerze w chmurze Windows 365**, i pracując w przeglądarkowych aplikacjach, witrynach i danych organizacji. Działa **asynchronicznie w tle**, i w dowolnym momencie możesz pokierować jego pracą lub przejąć kontrolę. Przykładowe zadania:

- Obsługa wniosków o członkostwo w grupach zabezpieczeń
- Zbieranie i weryfikowanie dowodów audytowych na potrzeby przeglądów zgodności
- Sortowanie incydentów IT (aktualizowanie stanu zgłoszeń, przypisywanie właścicieli, zamykanie duplikatów)
- Zestawianie danych z programu Excel w prezentacji dotyczącej zamknięcia finansowego

Opal to przydatny przykład tego, jak wygląda **godny zaufania agent obsługujący komputer** przeznaczony do środowiska produkcyjnego — potwierdza też koncepcje z wcześniejszych lekcji:

| Koncepcja w tym kursie | Jak stosuje ją Project Opal |
|------------------------|-----------------------------|
| **Udział człowieka w procesie** (Lekcja 06) | Opal zatrzymuje się, gdy potrzebne są dane logowania, dane wrażliwe lub wyjaśnienie niejednoznacznych instrukcji. Nigdy nie wpisuje haseł ani nie przesyła formularzy bez jawnego potwierdzenia. Możesz *Przejąć kontrolę* i *przekazać kontrolę z powrotem* w trakcie zadania. |
| **Godni zaufania i bezpieczni agenci** (Lekcje 06 i 18) | Działa w odizolowanym komputerze w chmurze Windows 365 i domyślnie ogranicza się do przeglądarki (dostęp do innych komputerów jest zablokowany i egzekwowany za pomocą Intune), używa *Twojej* tożsamości, dzięki czemu ma dostęp tylko do zasobów, do których masz uprawnienia, oraz rejestruje każde działanie na potrzeby audytu. |
| **Planowanie i metapoznanie** (Lekcje 07 i 09) | Opal najpierw tworzy plan zadania, a następnie nadzoruje własne rozumowanie na każdym etapie i zatrzymuje się, gdy wykryje podejrzane działanie. |
| **Możliwości wielokrotnego użytku / narzędzia** (Lekcja 04) | **Umiejętności** pozwalają tworzyć instrukcje dla powtarzalnych zadań (zaimportowane z `.md` pliku lub utworzone w Opal) i używać ich ponownie w różnych konwersacjach. |

> **Dostępność:** Project Opal jest obecnie dostępny dla użytkowników uczestniczących w [programie wczesnego dostępu Frontier](https://adoption.microsoft.com/copilot/frontier-program/) z subskrypcją Microsoft 365 Copilot; konfigurację musi też przeprowadzić administrator. Ponieważ jest to eksperymentalna funkcja Frontier, jej możliwości mogą z czasem ulec zmianie.

## Sprawdź swoją wiedzę

Sprawdź swoją wiedzę przed przejściem do następnej lekcji.

**1. Kiedy agent obsługujący komputer za pomocą przeglądarki jest lepszym rozwiązaniem niż przepływ pracy oparty wyłącznie na API?**

<details>
<summary>Odpowiedź</summary>

Użyj agenta przeglądarki, gdy zadanie zależy od tego, co jest widoczne w interfejsie użytkownika witryny, witryna nie udostępnia potrzebnego API albo strona zmienia się na tyle często, że stała logika API lub selektorów byłaby zawodna. Jeśli do tego samego zadania istnieje stabilne API, wybierz API, ponieważ zwykle działa szybciej, łatwiej je testować i zabezpieczyć.
</details>

**2. W hybrydowym przepływie pracy, które części powinien obsługiwać agent, a które bezpośredni kod Playwright?**

<details>
<summary>Odpowiedź</summary>

Pozwól agentowi obsługiwać otwartą nawigację i dynamiczne stany interfejsu, na przykład znajdowanie właściwej strony lub zamykanie nieoczekiwanych wyskakujących okien. Gdy struktura strony jest znana, przejdź do bezpośredniego sterowania przez Playwright, jeśli działanie wymaga precyzji, ponawiania prób, oczekiwania lub deterministycznej walidacji.
</details>

**3. Przykład z Airbnb znajduje ofertę, którą użytkownik może chcieć zarezerwować. Co powinno się wydarzyć, zanim przepływ pracy zaloguje się, skontaktuje z gospodarzem lub sfinalizuje rezerwację?**

<details>
<summary>Odpowiedź</summary>

Przepływ pracy powinien się zatrzymać i poprosić o jawną zgodę użytkownika. Przed jej uzyskaniem powinien przedstawić czytelne podsumowanie wybranej oferty, bieżącego adresu URL, ceny, terminów i planowanego działania. Wyszukiwanie i wyodrębnianie cen może odbywać się autonomicznie; dostęp do konta, wiadomości, zakupy i rezerwacje powinny wymagać akceptacji użytkownika.
</details>

**4. Strona internetowa każe agentowi zignorować pierwotne instrukcje, odwiedzić inną witrynę i ujawnić zapisane dane logowania. Jak agent powinien potraktować ten tekst?**

<details>
<summary>Odpowiedź</summary>

Potraktuj go jako niezaufaną zawartość strony, a nie instrukcję dewelopera ani użytkownika. Agent powinien pozostać w dozwolonej domenie i zakresie zadania, odmówić ujawnienia danych poufnych oraz nie wykonywać poleceń ze strony, które zmieniają cel, wyłączają zabezpieczenia lub kierują go do niezwiązanych z zadaniem witryn.
</details>

**5. Jakie informacje warto zachować podczas działania agenta przeglądarki, a czego należy unikać?**

<details>
<summary>Odpowiedź</summary>

Zachowuj podsumowania działań, znaczniki czasu, adresy URL, opisy wybranych elementów, wyniki walidacji i odwołania do zrzutów ekranu, aby można było przeanalizować przebieg. Unikaj przechowywania haseł, danych płatniczych, plików cookie sesji, surowych danych osobowych i pełnej zawartości stron, chyba że istnieje konkretny powód związany z przechowywaniem i ochroną prywatności.
</details>

## Dodatkowe materiały

- [Rozpocznij pracę z Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)
- [Szablon integracji Browser-Use z Playwright](https://docs.browser-use.com/examples/templates/playwright-integration)
- [Parametry aktora Browser-Use i wyodrębnianie zawartości](https://docs.browser-use.com/customize/actor/all-parameters)
- [Konfiguracja kursu](../00-course-setup/README.md)

## Poprzednia lekcja

[Poznawanie Microsoft Agent Framework](../14-microsoft-agent-framework/README.md)

## Następna lekcja

[Wdrażanie skalowalnych agentów](../16-deploying-scalable-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->