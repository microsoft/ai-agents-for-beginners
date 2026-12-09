[![Jak projektować dobrych agentów AI](../../../translated_images/pl/lesson-3-thumbnail.1092dd7a8f1074a5.webp)](https://youtu.be/m9lM8qqoOEA?si=4KimounNKvArQQ0K)

> _(Kliknij powyższy obraz, aby obejrzeć film z tej lekcji)_
# Zasady projektowania systemów agentowych AI

## Wprowadzenie

Istnieje wiele sposobów myślenia o tworzeniu systemów agentowych AI. Biorąc pod uwagę, że w projektowaniu generatywnej AI niejednoznaczność jest cechą, a nie błędem, inżynierom czasami trudno jest ustalić, od czego w ogóle zacząć. Stworzyliśmy zestaw skoncentrowanych na człowieku zasad projektowania UX, które umożliwiają programistom tworzenie skoncentrowanych na kliencie systemów agentowych, zaspokajających potrzeby biznesowe. Te zasady projektowania nie są narzuconą architekturą, lecz punktem wyjścia dla zespołów definiujących i rozwijających doświadczenia agentowe.

Ogólnie rzecz biorąc, agenci powinni:

- Poszerzać i zwiększać ludzkie możliwości (burza mózgów, rozwiązywanie problemów, automatyzacja itp.)
- Uzupełniać luki w wiedzy (pomagać mi zdobyć podstawową wiedzę w różnych dziedzinach, tłumaczyć itp.)
- Ułatwiać i wspierać współpracę w sposób zgodny z preferowanym przez nas sposobem pracy z innymi
- Pomagać nam stawać się lepszymi wersjami samych siebie (np. pełnić rolę trenera życiowego lub nadzorcy zadań, pomagać nam rozwijać umiejętności regulacji emocji i uważności, budować odporność itp.)

## Tematy poruszane w tej lekcji

- Czym są zasady projektowania systemów agentowych
- Jakich wskazówek należy przestrzegać podczas wdrażania tych zasad projektowania
- Przykłady zastosowania zasad projektowania

## Cele nauki

Po ukończeniu tej lekcji będziesz umieć:

1. Wyjaśnić, czym są zasady projektowania systemów agentowych
2. Wyjaśnić wskazówki dotyczące stosowania zasad projektowania systemów agentowych
3. Zrozumieć, jak tworzyć agenta zgodnie z zasadami projektowania systemów agentowych

## Zasady projektowania systemów agentowych

![Zasady projektowania systemów agentowych](../../../translated_images/pl/agentic-design-principles.1cfdf8b6d3cc73c2.webp)

### Agent (przestrzeń)

To środowisko, w którym działa agent. Te zasady określają, jak projektować agentów do działania w świecie fizycznym i cyfrowym.

- **Łączenie, a nie izolowanie** – pomagaj łączyć ludzi z innymi ludźmi, wydarzeniami i praktyczną wiedzą, aby umożliwiać współpracę i budowanie więzi.
- Agenci pomagają łączyć wydarzenia, wiedzę i ludzi.
- Agenci zbliżają ludzi do siebie. Nie są projektowani po to, by zastępować ludzi ani umniejszać ich znaczenie.
- **Łatwy dostęp, choć czasami niewidoczny** – agent działa w dużej mierze w tle i sygnalizuje swoją obecność tylko wtedy, gdy jest to istotne i odpowiednie.
  - Agent jest łatwy do znalezienia i dostępny dla upoważnionych użytkowników na dowolnym urządzeniu lub platformie.
  - Agent obsługuje wielomodalne dane wejściowe i wyjściowe (dźwięk, głos, tekst itp.).
  - Agent może płynnie przechodzić między pierwszym planem a tłem oraz między działaniem proaktywnym a reaktywnym, w zależności od tego, jakie potrzeby użytkownika wykryje.
  - Agent może działać w sposób niewidoczny, ale ścieżka jego procesów działających w tle oraz współpraca z innymi agentami są przejrzyste dla użytkownika i podlegają jego kontroli.

### Agent (czas)

Chodzi o to, jak agent działa w czasie. Te zasady określają, jak projektować agentów wchodzących w interakcję z przeszłością, teraźniejszością i przyszłością.

- **Przeszłość**: uwzględnianie historii obejmującej zarówno stan, jak i kontekst.
  - Agent dostarcza bardziej trafne wyniki na podstawie analizy bogatszych danych historycznych, a nie tylko wydarzenia, osób lub stanów.
  - Agent tworzy powiązania między przeszłymi wydarzeniami i aktywnie odwołuje się do pamięci, aby reagować na bieżące sytuacje.
- **Teraźniejszość**: podpowiadanie zamiast samego powiadamiania.
  - Agent stosuje kompleksowe podejście do interakcji z ludźmi. Gdy coś się wydarzy, agent nie ogranicza się do statycznego powiadomienia ani innej formalnej komunikacji. Może uprościć przebieg działań lub dynamicznie generować wskazówki, które w odpowiednim momencie skierują uwagę użytkownika.
  - Agent dostarcza informacje uwzględniające kontekst otoczenia oraz zmiany społeczne i kulturowe, a także dopasowane do intencji użytkownika.
  - Interakcja z agentem może przebiegać stopniowo, ewoluując i zwiększając swoją złożoność, aby wspierać użytkowników w dłuższej perspektywie.
- **Przyszłość**: dostosowywanie się i ewolucja.
  - Agent dostosowuje się do różnych urządzeń, platform i trybów interakcji.
  - Agent dostosowuje się do zachowań użytkownika i jego potrzeb w zakresie dostępności oraz pozwala na dowolne dostosowywanie.
  - Agent jest kształtowany i rozwija się dzięki ciągłej interakcji z użytkownikiem.

### Agent (rdzeń)

Są to kluczowe elementy stanowiące rdzeń projektu agenta.

- **Akceptuj niepewność, ale buduj zaufanie**.
  - Należy oczekiwać pewnego poziomu niepewności agenta. Niepewność jest kluczowym elementem projektowania agentów.
  - Zaufanie i przejrzystość stanowią podstawy projektowania agentów.
  - Ludzie kontrolują, kiedy agent jest włączony lub wyłączony, a jego stan jest zawsze wyraźnie widoczny.

## Wskazówki dotyczące wdrażania tych zasad

Stosując opisane wcześniej zasady projektowania, skorzystaj z następujących wskazówek:

1. **Przejrzystość**: Poinformuj użytkownika o zaangażowaniu AI, sposobie jej działania (w tym o wcześniejszych działaniach) oraz o tym, jak przekazywać opinie i modyfikować system.
2. **Kontrola**: Umożliw użytkownikowi dostosowywanie systemu, określanie preferencji i personalizację, a także kontrolowanie systemu i jego atrybutów (w tym możliwość zapominania).
3. **Spójność**: Dąż do zapewnienia spójnych, wielomodalnych doświadczeń na różnych urządzeniach i punktach końcowych. W miarę możliwości używaj znanych elementów UI/UX (np. ikony mikrofonu do interakcji głosowej) i maksymalnie ograniczaj obciążenie poznawcze klienta (np. staraj się udzielać zwięzłych odpowiedzi, używać pomocy wizualnych i treści „Dowiedz się więcej”).

## Jak zaprojektować agenta podróży zgodnie z tymi zasadami i wskazówkami

Wyobraź sobie, że projektujesz agenta podróży. Oto jak możesz podejść do stosowania zasad i wskazówek projektowych:

1. **Przejrzystość** – Poinformuj użytkownika, że agent podróży to agent oparty na AI. Podaj podstawowe instrukcje dotyczące rozpoczęcia pracy (np. wiadomość „Cześć” i przykładowe polecenia). Zamieść wyraźny opis na stronie produktu. Pokaż listę poleceń, które użytkownik wpisywał wcześniej. Wyjaśnij, jak przekazywać opinie (kciuk w górę i w dół, przycisk „Wyślij opinię” itp.). Jasno określ, czy agent podlega ograniczeniom dotyczącym użytkowania lub tematów.
2. **Kontrola** – Upewnij się, że wiadomo, jak użytkownik może modyfikować agenta po jego utworzeniu, na przykład za pomocą monitu systemowego. Umożliw użytkownikowi wybór długości odpowiedzi agenta, jego stylu pisania oraz zastrzeżeń dotyczących tematów, których agent nie powinien poruszać. Pozwól użytkownikowi wyświetlać i usuwać powiązane pliki lub dane, polecenia i wcześniejsze rozmowy.
3. **Spójność** – Upewnij się, że ikony udostępniania polecenia, dodawania pliku lub zdjęcia oraz oznaczania osoby lub elementu są standardowe i rozpoznawalne. Używaj ikony spinacza do oznaczania przesyłania lub udostępniania agentowi plików, a ikony obrazu do oznaczania przesyłania grafiki.

## Przykładowy kod

Użyj tego samego logowania CLI, projektu Foundry i wdrożenia modelu co w lekcjach 01 i 02. Jeśli wystąpi błąd poświadczeń, przed zmianą kont sprawdź [dzierżawę, subskrypcję i rolę projektu](../00-course-setup/README.md#verify-your-setup).

- Python: [Agent Framework](./code_samples/03-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/03-dotnet-agent-framework.md)


## Masz więcej pytań dotyczących wzorców projektowania systemów agentowych AI?

Dołącz do [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D), aby poznać innych uczestników, wziąć udział w dyżurach konsultacyjnych i uzyskać odpowiedzi na pytania dotyczące agentów AI.

## Dodatkowe materiały

- <a href="https://openai.com" target="_blank">Praktyki zarządzania systemami agentowej AI | OpenAI</a>
- <a href="https://microsoft.com" target="_blank">Projekt HAX Toolkit — Microsoft Research</a>
- <a href="https://responsibleaitoolbox.ai" target="_blank">Zestaw narzędzi odpowiedzialnej AI</a>

## Poprzednia lekcja

[Poznajemy struktury agentowe](../02-explore-agentic-frameworks/README.md)

## Następna lekcja

[Wzorzec projektowy użycia narzędzi](../04-tool-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->