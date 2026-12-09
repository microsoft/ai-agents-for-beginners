[![Wprowadzenie do agentów AI](../../../translated_images/pl/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Kliknij powyższy obraz, aby obejrzeć nagranie tej lekcji)_

# Wprowadzenie do agentów AI i przypadki ich użycia

Witamy na kursie **Agenci AI dla początkujących**! Ten kurs zapewnia podstawową wiedzę — i działający kod — potrzebne do rozpoczęcia budowania agentów AI od podstaw.

Przywitaj się na <a href="https://discord.gg/kzRShWzttr" target="_blank">społeczności Azure AI na Discordzie</a> — znajdziesz tam wielu uczących się i twórców AI, którzy chętnie odpowiedzą na pytania.

Zanim przejdziemy do budowania, upewnijmy się, że naprawdę rozumiemy, czym *jest* agent AI i kiedy warto go użyć.

---

## Wprowadzenie

Ta lekcja obejmuje:

- Czym są agenci AI i jakie istnieją ich rodzaje
- Do jakich zadań najlepiej nadają się agenci AI
- Podstawowe elementy, których użyjesz podczas projektowania rozwiązania agentowego

## Cele nauki

Po ukończeniu tej lekcji będziesz umieć:

- Wyjaśnić, czym jest agent AI i czym różni się od standardowego rozwiązania AI
- Wiedzieć, kiedy sięgnąć po agenta AI (a kiedy nie)
- Naszkicować podstawowy projekt rozwiązania agentowego dla rzeczywistego problemu

---

## Definicja agentów AI i ich rodzaje

### Czym są agenci AI?

Oto prosty sposób, by o tym pomyśleć:

> **Agenci AI to systemy, które pozwalają dużym modelom językowym (LLM) faktycznie *coś robić* — poprzez wyposażenie ich w narzędzia i wiedzę, dzięki którym mogą działać w świecie, a nie tylko odpowiadać na polecenia.**

Przyjrzyjmy się temu bliżej:

- **System** — agent AI to nie pojedynczy element. To zbiór współpracujących ze sobą części. U podstaw każdego agenta leżą trzy elementy:
  - **Środowisko** — przestrzeń, w której działa agent. W przypadku agenta rezerwującego podróże będzie to sama platforma rezerwacyjna.
  - **Czujniki** — sposób, w jaki agent odczytuje bieżący stan swojego środowiska. Nasz agent podróży może sprawdzać dostępność hoteli lub ceny lotów.
  - **Elementy wykonawcze** — sposób, w jaki agent podejmuje działania. Agent podróży może zarezerwować pokój, wysłać potwierdzenie lub anulować rezerwację.

![Czym są agenci AI?](../../../translated_images/pl/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Duże modele językowe** — agenci istnieli jeszcze przed pojawieniem się LLM, ale to właśnie LLM sprawiają, że współcześni agenci są tak potężni. Potrafią rozumieć język naturalny, analizować kontekst i przekształcać nieprecyzyjne prośby użytkowników w konkretne plany działania.

- **Wykonywanie działań** — bez systemu agentowego LLM jedynie generuje tekst. W systemie agentowym LLM może faktycznie *wykonywać* kolejne kroki — przeszukiwać bazę danych, wywoływać interfejs API, wysyłać wiadomość.

- **Dostęp do narzędzi** — narzędzia, z których agent może korzystać, zależą od (1) środowiska, w którym działa, oraz (2) tego, jakie narzędzia udostępnił mu programista. Agent podróży może mieć możliwość wyszukiwania lotów, ale nie edytowania danych klientów — wszystko zależy od tego, co mu podłączysz.

- **Pamięć + wiedza** — agenci mogą mieć pamięć krótkotrwałą (bieżąca rozmowa) i długotrwałą (baza danych klientów, wcześniejsze interakcje). Agent podróży może „pamiętać”, że wolisz miejsca przy oknie.

---

### Różne rodzaje agentów AI

Nie wszyscy agenci są zbudowani tak samo. Oto omówienie głównych rodzajów na przykładzie agenta rezerwującego podróże:

| **Rodzaj agenta** | **Co robi** | **Przykład agenta podróży** |
|---|---|---|
| **Proste agenty reaktywne** | Działają według zakodowanych na sztywno reguł — bez pamięci i planowania. | Otrzymują e-mail ze skargą → przekazują go do obsługi klienta. I tyle. |
| **Agenty reaktywne oparte na modelu** | Utrzymują wewnętrzny model świata i aktualizują go wraz ze zmianami. | Śledzą historyczne ceny lotów i oznaczają trasy, które nagle stały się drogie. |
| **Agenty zorientowane na cel** | Mają określony cel i ustalają, jak go osiągnąć, krok po kroku. | Rezerwują całą podróż (loty, samochód, hotel), rozpoczynając od Twojej obecnej lokalizacji, aby dotrzeć do celu. |
| **Agenty oparte na użyteczności** | Nie tylko znajdują *jakieś* rozwiązanie — znajdują *najlepsze*, oceniając kompromisy. | Równoważą koszt i wygodę, aby znaleźć podróż, która najlepiej odpowiada Twoim preferencjom. |
| **Agenty uczące się** | Z czasem stają się lepsze dzięki uczeniu się na podstawie informacji zwrotnych. | Dostosowują przyszłe rekomendacje rezerwacji na podstawie wyników ankiet po podróży. |
| **Agenty hierarchiczne** | Agent wysokiego poziomu dzieli pracę na podzadania i deleguje je agentom niższego poziomu. | Prośba o „anulowanie podróży” zostaje podzielona na: anulowanie lotu, anulowanie hotelu, anulowanie wynajmu samochodu — każde zadanie obsługuje podagent. |
| **Systemy wieloagentowe (MAS)** | Współpracuje ze sobą (lub konkuruje ze sobą) wiele niezależnych agentów. | Współpraca: oddzielne agenty obsługują hotele, loty i rozrywkę. Konkurencja: wiele agentów rywalizuje o zapełnienie pokoi hotelowych w najlepszej cenie. |

Platformy Microsoft klasyfikują również agentów według tego, kto zarządza orkiestracją — logiką decydującą o tym, który krok nastąpi dalej. Wybór platformy jest niezależny od opisanych wyżej rodzajów opartych na zachowaniu: Twój asystent podróży może korzystać z orkiestracji Microsoftu albo z własnego kodu. Porównaj dostępne opcje w artykule [Rodzaje agentów Microsoft — przegląd w lekcji 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Kiedy używać agentów AI

To, że *możesz* użyć agenta AI, nie oznacza, że zawsze *powinieneś*. Oto sytuacje, w których agenci naprawdę się sprawdzają:

![Kiedy używać agentów AI?](../../../translated_images/pl/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Problemy otwarte** — gdy kroków potrzebnych do rozwiązania problemu nie da się zaprogramować z góry. LLM musi dynamicznie ustalić sposób działania.
- **Procesy wieloetapowe** — zadania wymagające korzystania z narzędzi przez kilka tur, a nie tylko pojedynczego wyszukania lub wygenerowania treści.
- **Ulepszanie z czasem** — gdy chcesz, aby system stawał się inteligentniejszy na podstawie opinii użytkowników lub sygnałów ze środowiska.

Temat tego, kiedy używać agentów AI (a kiedy *nie*), omówimy dokładniej w późniejszej lekcji **Budowanie godnych zaufania agentów AI**.

---

## Podstawy rozwiązań agentowych

### Tworzenie agentów

Pierwszą rzeczą, którą należy zrobić podczas budowania agenta, jest określenie, *co potrafi* — jego narzędzi, działań i zachowań.

W tym kursie korzystamy z **Microsoft Foundry Agent Service** jako naszej głównej platformy. Obsługuje ona:

- Modele od dostawców takich jak OpenAI, Mistral i Meta (Llama)
- Licencjonowane dane od dostawców takich jak Tripadvisor
- Ustandaryzowane definicje narzędzi OpenAPI 3.0

### Wzorce agentowe

Komunikujesz się z LLM za pomocą promptów. W przypadku agentów nie zawsze możesz ręcznie przygotować każdy prompt — agent musi podejmować działania w wielu krokach. Właśnie w tym pomagają **wzorce agentowe**. To wielokrotnego użytku strategie tworzenia promptów i orkiestracji LLM w sposób bardziej skalowalny i niezawodny.

Ten kurs opiera się na najczęściej stosowanych i najbardziej użytecznych wzorcach agentowych.

### Frameworki agentowe

Frameworki agentowe zapewniają programistom gotowe szablony, narzędzia i infrastrukturę do budowania agentów. Ułatwiają:

- Podłączanie narzędzi i możliwości
- Obserwowanie działań agenta (i debugowanie, gdy coś pójdzie nie tak)
- Współpracę wielu agentów

W tym kursie skupiamy się na **Microsoft Agent Framework (MAF)** do tworzenia agentów gotowych do wdrożenia produkcyjnego.

---

## Przykłady kodu

Przed uruchomieniem notesu Python wykonaj [konfigurację kursu i sprawdź logowanie](../00-course-setup/README.md#verify-your-setup). Wystarczy osobiste konto Microsoft z dostępem do projektu Foundry.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Masz pytania?

Dołącz do [Microsoft Foundry na Discordzie](https://discord.com/invite/ATgtXmAS5D), aby poznać innych uczestników kursu, wziąć udział w konsultacjach i uzyskać odpowiedzi społeczności na pytania dotyczące agentów AI.


---

## Test dymny tego agenta (opcjonalnie)

Gdy nauczysz się wdrażać agentów w [lekcji 16](../16-deploying-scalable-agents/README.md), możesz dodać szybki test poprawności działania po wdrożeniu dla elementu `TravelAgent` z tej lekcji, korzystając z gotowego katalogu [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Informacje o tym, jak go uruchomić, znajdziesz w sekcji [`tests/README.md`](../tests/README.md).

---

## Poprzednia lekcja

[Konfiguracja kursu](../00-course-setup/README.md)

## Następna lekcja

[Poznajemy frameworki agentowe](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->