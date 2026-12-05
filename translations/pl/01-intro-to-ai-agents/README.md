[![Wprowadzenie do agentów AI](../../../translated_images/pl/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Kliknij obraz powyżej, aby obejrzeć wideo do tej lekcji)_

# Wprowadzenie do agentów AI i zastosowań agentów

Witamy w kursie **Agenci AI dla początkujących**! Ten kurs daje Ci podstawową wiedzę — oraz działający kod — aby zacząć budować agentów AI od podstaw.

Przyjdź przywitać się na <a href="https://discord.gg/kzRShWzttr" target="_blank">Społeczności Azure AI na Discord</a> — jest tam pełno uczących się i twórców AI chętnych do odpowiedzi na pytania.

Zanim zaczniemy budować, upewnijmy się, że faktycznie rozumiemy, czym jest agent AI i kiedy warto go używać.

---

## Wprowadzenie

Ta lekcja obejmuje:

- Czym są agenci AI oraz jakie istnieją ich typy
- Do jakich zadań agenci AI są najlepiej dostosowani
- Podstawowe elementy konstrukcyjne, które wykorzystasz projektując rozwiązanie oparte na agentach

## Cele nauki

Na koniec tej lekcji powinieneś być w stanie:

- Wyjaśnić, czym jest agent AI i czym różni się od zwykłego rozwiązania AI
- Wiedzieć, kiedy sięgnąć po agenta AI (a kiedy nie)
- Nakreślić podstawowy projekt rozwiązania opartego na agentach dla realnego problemu

---

## Definicja agentów AI i typy agentów AI

### Czym są agenci AI?

Oto proste wyjaśnienie:

> **Agenci AI to systemy, które pozwalają dużym modelom językowym (LLM) faktycznie *coś robić* — dając im narzędzia i wiedzę do działania w świecie, a nie tylko reagowania na polecenia.**

Rozwińmy to trochę:

- **System** — Agent AI to nie jest jedna rzecz. To zbiór współpracujących elementów. U podstaw każdego agenta są trzy części:
  - **Środowisko** — Przestrzeń, w której agent działa. Dla agenta rezerwacji podróży to sama platforma rezerwacyjna.
  - **Sensory** — Jak agent odczytuje aktualny stan swojego środowiska. Nasz agent podróży może sprawdzać dostępność hoteli lub ceny biletów.
  - **Aktuatory** — Jak agent podejmuje działania. Agent podróży może zarezerwować pokój, wysłać potwierdzenie albo anulować rezerwację.

![Czym są agenci AI?](../../../translated_images/pl/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Duże modele językowe** — Agenci istnieli przed LLM, ale to LLM uczyniły nowoczesnych agentów tak potężnymi. Potrafią rozumieć język naturalny, rozważać kontekst i zamieniać niejasne żądanie użytkownika w konkretny plan działania.

- **Wykonywanie działań** — Bez systemu agenta, LLM tylko generuje tekst. W systemie agenta LLM może faktycznie *wykonać* kroki — przeszukać bazę danych, wywołać API, wysłać wiadomość.

- **Dostęp do narzędzi** — Zależy od (1) środowiska, w którym działa i (2) co programista mu udostępnił. Agent podróży może wyszukiwać loty, ale nie edytować danych klientów — chodzi o to, co połączysz.

- **Pamięć + Wiedza** — Agenci mogą mieć pamięć krótkoterminową (bieżąca rozmowa) i długoterminową (baza danych klientów, wcześniejsze interakcje). Agent podróży może „pamiętać”, że wolisz miejsca przy oknie.

---

### Różne typy agentów AI

Nie wszyscy agenci są tacy sami. Oto podział głównych typów na przykładzie agenta rezerwacji podróży:

| **Typ agenta** | **Co robi** | **Przykład agenta podróży** |
|---|---|---|
| **Proste agenty reaktywne** | Kierują się twardo zakodowanymi regułami — brak pamięci i planowania. | Widzi skargę w e-mailu → przekazuje do obsługi klienta. Tylko tyle. |
| **Agenty reaktywne z modelem świata** | Posiadają wewnętrzny model świata i aktualizują go wraz ze zmianami. | Śledzi historyczne ceny lotów i sygnalizuje trasy nagle drogie. |
| **Agenty celowe** | Mają cel i krok po kroku dochodzą do jego realizacji. | Rezerwuje pełną podróż (loty, samochód, hotel) rozpoczynając od Twojej obecnej lokalizacji, żeby dotrzeć do miejsca docelowego. |
| **Agenty użytecznościowe** | Nie tylko znajduje *jakieś* rozwiązanie — wybiera *najlepsze* przez ocenę kompromisów. | Równoważy koszt i wygodę, aby znaleźć podróż najlepiej odpowiadającą Twoim preferencjom. |
| **Agenty uczące się** | Poprawiają się z czasem, ucząc się na podstawie opinii. | Dopasowuje przyszłe rekomendacje rezerwacji na podstawie wyników ankiet po podróży. |
| **Agenty hierarchiczne** | Agent wysokiego poziomu dzieli pracę na podzadania i deleguje je agentom niższego poziomu. | Prośba „anuluj podróż” dzieli się na: anuluj lot, anuluj hotel, anuluj wynajem auta — każdy obsługiwany przez pod-agenta. |
| **Systemy wieloagentowe (MAS)** | Wielu niezależnych agentów współpracuje (lub rywalizuje). | Współpraca: oddzielni agenci zajmują się hotelami, lotami i rozrywką. Rywalizacja: wielu agentów walczy o sprzedaż pokoi hotelowych po najlepszej cenie. |

Platformy Microsoft klasyfikują agentów także według tego, kto zarządza orkiestracją — logiką decydującą, który krok nastąpi jako następny. Te wybory platformy są oddzielne od powyższych typów opartych na zachowaniu: Twój asystent podróży może używać orkiestracji Microsoft lub Twojego własnego kodu. Porównaj opcje w [Typy agentów Microsoft na pierwszy rzut oka w Lekcji 02](../02-explore-agentic-frameworks/README.md#typy-agentów-microsoft-na-pierwszy-rzut-oka).

---

## Kiedy używać agentów AI

Fakt, że *możesz* użyć agenta AI, nie oznacza, że zawsze *powinieneś*. Oto sytuacje, w których agenci naprawdę błyszczą:

![Kiedy używać agentów AI?](../../../translated_images/pl/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Problemy otwarte** — Kiedy kroki do rozwiązania problemu nie mogą być zaprogramowane z góry. Potrzebujesz, aby LLM dynamicznie znalazł ścieżkę.
- **Procesy wieloetapowe** — Zadania wymagające użycia narzędzi w wielu turach, a nie tylko pojedynczego wyszukiwania czy generacji.
- **Poprawa w czasie** — Kiedy chcesz, aby system stawał się mądrzejszy na podstawie opinii użytkowników lub sygnałów z otoczenia.

Zagłębimy się bardziej w to, kiedy (a kiedy *nie*) używać agentów AI w lekcji **Budowanie zaufanych agentów AI** później w kursie.

---

## Podstawy rozwiązań agentowych

### Tworzenie agenta

Pierwszą rzeczą, którą robisz podczas budowy agenta, jest zdefiniowanie *co może robić* — jego narzędzi, działań i zachowań.

W tym kursie używamy **Microsoft Foundry Agent Service** jako głównej platformy. Obsługuje ona:

- Modele od dostawców takich jak OpenAI, Mistral i Meta (Llama)
- Licencjonowane dane od dostawców takich jak Tripadvisor
- Standardowe definicje narzędzi OpenAPI 3.0

### Wzorce agentowe

Komunikujesz się z LLM przez prompt-y. W przypadku agentów nie zawsze możesz ręcznie tworzyć każdy prompt — agent musi podejmować działania na wielu etapach. Tu wchodzą **wzorce agentowe**. To powtarzalne strategie promptowania i orkiestracji LLM w bardziej skalowalny i niezawodny sposób.

Ten kurs jest zbudowany wokół najczęstszych i najprzydatniejszych wzorców agentowych.

### Frameworki agentowe

Frameworki agentowe dają programistom gotowe szablony, narzędzia i infrastrukturę do budowy agentów. Ułatwiają:

- Podłączanie narzędzi i funkcji
- Obserwowanie, co agent robi (i debugowanie, gdy coś pójdzie nie tak)
- Współpracę wielu agentów

W tym kursie skupiamy się na **Microsoft Agent Framework (MAF)** do budowy agentów gotowych do produkcji.

---

## Przykłady kodu

Gotowy, aby zobaczyć to w akcji? Oto przykłady kodu dla tej lekcji:

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Masz pytania?

Dołącz do [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D), aby połączyć się z innymi uczniami, uczestniczyć w sesjach biurowych i uzyskać odpowiedzi na pytania dotyczące agentów AI od społeczności.


---

## Testowanie agenta (opcjonalne)

Gdy nauczysz się wdrażać agentów w [Lekcji 16](../16-deploying-scalable-agents/README.md), możesz dodać szybki test zdrowia po wdrożeniu dla tego `TravelAgent` z gotowym katalogiem [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Zobacz [`tests/README.md`](../tests/README.md), jak go uruchomić.

---

## Poprzednia lekcja

[Konfiguracja kursu](../00-course-setup/README.md)

## Następna lekcja

[Eksploracja frameworków agentowych](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->