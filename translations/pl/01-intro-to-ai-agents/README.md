[![Wprowadzenie do agentów AI](../../../translated_images/pl/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Kliknij powyższy obraz, aby obejrzeć film do tej lekcji)_

# Wprowadzenie do agentów AI i ich zastosowań

Witamy na **kursie Agentów AI dla początkujących** !! Ten kurs zapewni Ci podstawową wiedzę — i działający kod — potrzebne do rozpoczęcia tworzenia agentów AI od podstaw.

Wpadnij się przywitać w <a href="https://discord.gg/kzRShWzttr" target="_blank">społeczności Azure AI na Discordzie</a> — znajdziesz tam wielu uczących się i twórców rozwiązań AI, którzy chętnie odpowiedzą na pytania.

Zanim przejdziemy do tworzenia, upewnijmy się, że rozumiemy, czym właściwie *jest* agent AI i kiedy warto go użyć.

---

## Wprowadzenie

W tej lekcji omówimy:

- Czym są agenci AI i jakie są ich rodzaje
- Do jakich zadań najlepiej nadają się agenci AI
- Podstawowe elementy składowe, których użyjesz podczas projektowania rozwiązania agentowego

## Cele nauki

Po zakończeniu tej lekcji będziesz umieć:

- Wyjaśnić, czym jest agent AI i czym różni się od standardowego rozwiązania AI
- Określić, kiedy warto użyć agenta AI (a kiedy nie)
- Naszkicować podstawowy projekt rozwiązania agentowego dla rzeczywistego problemu

---

## Definiowanie agentów AI i ich rodzaje

### Czym są agenci AI?

Można to ująć w prosty sposób:

> **Agenci AI to systemy, które pozwalają dużym modelom językowym (LLM-om) naprawdę *działać* — udostępniając im narzędzia i wiedzę, dzięki którym mogą wpływać na otoczenie, a nie tylko odpowiadać na polecenia.**

Rozłóżmy to na czynniki pierwsze:

- **System** — Agent AI to nie pojedynczy element. To zbiór współpracujących ze sobą części. Każdy agent składa się z trzech podstawowych elementów:
  - **Środowisko** — Przestrzeń, w której działa agent. W przypadku agenta rezerwującego podróże byłaby to sama platforma rezerwacyjna.
  - **Czujniki** — Sposób, w jaki agent odczytuje bieżący stan środowiska. Nasz agent podróżniczy mógłby sprawdzać dostępność hoteli lub ceny lotów.
  - **Elementy wykonawcze** — Sposób, w jaki agent podejmuje działania. Agent podróżniczy mógłby zarezerwować pokój, wysłać potwierdzenie lub anulować rezerwację.

![Czym są agenci AI?](../../../translated_images/pl/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Duże modele językowe** — Agenci istnieli już przed LLM-ami, ale to właśnie LLM-y sprawiają, że współcześni agenci są tak potężni. Potrafią rozumieć język naturalny, rozumować na podstawie kontekstu i przekształcać nieprecyzyjne żądanie użytkownika w konkretny plan działania.

- **Wykonywanie działań** — Bez systemu agentowego LLM jedynie generuje tekst. W systemie agentowym LLM może naprawdę *wykonywać* kolejne kroki — przeszukiwać bazę danych, wywoływać API, wysyłać wiadomości.

- **Dostęp do narzędzi** — To, z jakich narzędzi może korzystać agent, zależy od (1) środowiska, w którym działa, oraz od tego, (2) co udostępnił mu programista. Agent podróżniczy może wyszukiwać loty, ale nie mieć możliwości edytowania danych klientów — wszystko zależy od tego, co mu skonfigurujesz.

- **Pamięć i wiedza** — Agenci mogą mieć pamięć krótkotrwałą (bieżącą rozmowę) i pamięć długotrwałą (bazę klientów, wcześniejsze interakcje). Agent podróżniczy może „pamiętać”, że wolisz miejsca przy oknie.

---

### Różne rodzaje agentów AI

Nie wszyscy agenci są zbudowani tak samo. Oto przegląd głównych rodzajów na przykładzie agenta rezerwującego podróże:

| **Rodzaj agenta** | **Działanie** | **Przykład agenta podróżniczego** |
|---|---|---|
| **Agenci odruchowi prości** | Kierują się zakodowanymi na stałe regułami — bez pamięci i planowania. | Otrzymuje e-mail ze skargą → przekazuje go do obsługi klienta. I tyle. |
| **Agenci odruchowi oparci na modelu** | Utrzymują wewnętrzny model świata i aktualizują go wraz ze zmianami. | Śledzi historyczne ceny lotów i oznacza trasy, na których ceny nagle wzrosły. |
| **Agenci zorientowani na cel** | Mają określony cel i ustalają, jak go osiągnąć krok po kroku. | Rezerwuje całą podróż (loty, samochód, hotel) z obecnej lokalizacji do miejsca docelowego. |
| **Agenci oparci na użyteczności** | Nie znajdują po prostu *jakiegoś* rozwiązania — znajdują *najlepsze* z nich, uwzględniając różne kompromisy. | Równoważy koszt i wygodę, aby znaleźć podróż najlepiej dopasowaną do Twoich preferencji. |
| **Agenci uczący się** | Z czasem stają się lepsi, ucząc się na podstawie informacji zwrotnych. | Dostosowuje przyszłe rekomendacje rezerwacji na podstawie wyników ankiet po podróży. |
| **Agenci hierarchiczni** | Agent wysokiego poziomu dzieli zadanie na podzadania i deleguje je agentom niższego poziomu. | Żądanie „anuluj podróż” zostaje podzielone na: anulowanie lotu, hotelu i wynajmu samochodu — każde z nich obsługuje podagent. |
| **Systemy wieloagentowe (MAS)** | Współpracuje ze sobą wiele niezależnych agentów (lub rywalizuje ze sobą). | Współpraca: osobni agenci obsługują hotele, loty i rozrywkę. Rywalizacja: wielu agentów konkuruje o rezerwację pokoi hotelowych w najlepszej cenie. |

Platformy Microsoft klasyfikują agentów również według tego, kto zarządza orkiestracją — logiką decydującą o tym, który krok wykonać jako następny. Wybór platformy jest niezależny od opisanych wyżej typów opartych na zachowaniu: Twój asystent podróżniczy może korzystać z orkiestracji Microsoft lub z własnego kodu. Porównanie znajdziesz w [Przeglądzie typów agentów Microsoft w lekcji 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Kiedy używać agentów AI

To, że *możesz* użyć agenta AI, nie oznacza, że zawsze *warto*. Oto sytuacje, w których agenci naprawdę się sprawdzają:

![Kiedy używać agentów AI?](../../../translated_images/pl/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Problemy otwarte** — Gdy nie da się z góry zaprogramować kroków prowadzących do rozwiązania problemu. LLM musi dynamicznie wyznaczyć drogę do rozwiązania.
- **Procesy wieloetapowe** — Zadania wymagające użycia narzędzi w kilku turach, a nie tylko pojedynczego wyszukiwania lub wygenerowania treści.
- **Udoskonalanie z czasem** — Gdy chcesz, aby system stawał się coraz lepszy dzięki opiniom użytkowników lub sygnałom ze środowiska.

Dokładniej omówimy, kiedy (i kiedy *nie*) używać agentów AI w lekcji **Tworzenie godnych zaufania agentów AI** w dalszej części kursu.

---

## Podstawy rozwiązań agentowych

### Tworzenie agentów

Pierwszym krokiem podczas tworzenia agenta jest zdefiniowanie *jego możliwości* — narzędzi, działań i zachowań.

W tym kursie korzystamy z usługi **Microsoft Foundry Agent Service** jako naszej głównej platformy. Obsługuje ona:

- Modele dostawców takich jak OpenAI, Mistral i Meta (Llama)
- Licencjonowane dane od dostawców takich jak Tripadvisor
- Ustandaryzowane definicje narzędzi OpenAPI 3.0

### Wzorce agentowe

Komunikujesz się z LLM-ami za pomocą promptów. W przypadku agentów nie zawsze można ręcznie przygotować każdy prompt — agent musi podejmować działania na wielu etapach. Właśnie tu przydają się **wzorce agentowe** . To wielokrotnego użytku strategie tworzenia promptów i orkiestracji LLM-ów w sposób bardziej skalowalny i niezawodny.

Ten kurs koncentruje się na najpopularniejszych i najbardziej przydatnych wzorcach agentowych.

### Frameworki agentowe

Frameworki agentowe zapewniają programistom gotowe szablony, narzędzia i infrastrukturę do tworzenia agentów. Ułatwiają:

- Konfigurowanie narzędzi i możliwości
- Obserwowanie działań agenta (i debugowanie go, gdy coś pójdzie nie tak)
- Współpracę wielu agentów

W tym kursie skupiamy się na **Microsoft Agent Framework (MAF)** do tworzenia agentów gotowych do wdrożenia produkcyjnego.

---

## Przykłady kodu

Przed uruchomieniem notesu Python wykonaj [konfigurację kursu i sprawdź logowanie](../00-course-setup/README.md#verify-your-setup). Wystarczy osobiste konto Microsoft z dostępem do projektu Foundry.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Masz pytania?

Dołącz do [społeczności Microsoft Foundry na Discordzie](https://discord.com/invite/ATgtXmAS5D) , aby poznać innych uczestników kursu, wziąć udział w dyżurach konsultacyjnych i uzyskać odpowiedzi społeczności na pytania dotyczące agentów AI.


---

## Testowanie agenta (Opcjonalnie)

Gdy nauczysz się wdrażać agentów w [lekcji 16](../16-deploying-scalable-agents/README.md), możesz dodać szybki test poprawności działania po wdrożeniu dla agenta z tej lekcji, `TravelAgent` korzystając z gotowego katalogu [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Zobacz [`tests/README.md`](../tests/README.md) , jak go uruchomić.

---

## Poprzednia lekcja

[Konfiguracja kursu](../00-course-setup/README.md)

## Następna lekcja

[Poznaj frameworki agentowe](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->