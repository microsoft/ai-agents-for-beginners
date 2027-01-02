[![Jak projektować dobrych agentów AI](../../../translated_images/pl/lesson-3-thumbnail.1092dd7a8f1074a5.webp)](https://youtu.be/m9lM8qqoOEA?si=4KimounNKvArQQ0K)

> _(Kliknij powyższy obraz, aby obejrzeć film z tej lekcji)_
# Zasady projektowania systemów agentowych AI

## Wprowadzenie

Istnieje wiele sposobów myślenia o tworzeniu systemów agentowych AI. Ponieważ w projektowaniu generatywnej AI niejednoznaczność jest cechą, a nie błędem, inżynierom czasami trudno nawet zdecydować, od czego zacząć. Stworzyliśmy zestaw skoncentrowanych na człowieku zasad projektowania UX, które pomagają programistom budować systemy agentowe stawiające klienta w centrum i odpowiadające na potrzeby biznesowe. Te zasady projektowania nie narzucają konkretnej architektury, lecz stanowią punkt wyjścia dla zespołów definiujących i tworzących doświadczenia z agentami.

Ogólnie rzecz biorąc, agenci powinni:

- Poszerzać ludzkie możliwości i zwiększać ich skalę (burza mózgów, rozwiązywanie problemów, automatyzacja itp.)
- Uzupełniać braki w wiedzy (pomagać mi szybko zdobyć wiedzę z różnych dziedzin, tłumaczyć itp.)
- Ułatwiać współpracę i wspierać ją w sposób zgodny z naszymi indywidualnymi preferencjami dotyczącymi współdziałania z innymi
- Pomagać nam stawać się lepszą wersją samych siebie (np. coach życiowy/mistrz zadań, pomagający rozwijać umiejętności regulacji emocji i uważności, budować odporność psychiczną itp.)

## W tej lekcji omówimy

- Czym są zasady projektowania systemów agentowych
- Jakich wytycznych przestrzegać podczas wdrażania tych zasad projektowania
- Przykłady zastosowania zasad projektowania

## Cele nauki

Po ukończeniu tej lekcji będziesz umieć:

1. Wyjaśnić, czym są zasady projektowania systemów agentowych
2. Wyjaśnić wytyczne dotyczące stosowania zasad projektowania systemów agentowych
3. Zrozumieć, jak tworzyć agenta zgodnie z zasadami projektowania systemów agentowych

## Zasady projektowania systemów agentowych

![Zasady projektowania systemów agentowych](../../../translated_images/pl/agentic-design-principles.1cfdf8b6d3cc73c2.webp)

### Przestrzeń (agenta)

To środowisko, w którym działa agent. Te zasady wskazują, jak projektować agentów działających w świecie fizycznym i cyfrowym.

- **Łączenie, a nie zastępowanie** – pomagają łączyć ludzi z innymi osobami, wydarzeniami i praktyczną wiedzą, aby umożliwiać współpracę i budowanie więzi.
- Agenci pomagają łączyć wydarzenia, wiedzę i ludzi.
- Agenci zbliżają ludzi do siebie. Nie są projektowani po to, by zastępować ludzi ani umniejszać ich znaczenie.
- **Łatwo dostępny, lecz czasami niewidoczny** – agent działa głównie w tle i sygnalizuje swoją obecność tylko wtedy, gdy jest to istotne i stosowne.
  - Agent jest łatwy do znalezienia i dostępny dla upoważnionych użytkowników na dowolnym urządzeniu lub platformie.
  - Agent obsługuje wielomodalne dane wejściowe i wyjściowe (dźwięk, głos, tekst itp.).
  - Agent może płynnie przełączać się między pierwszym planem a tłem oraz działaniem proaktywnym i reaktywnym, zależnie od rozpoznanych potrzeb użytkownika.
  - Agent może działać w sposób niewidoczny, ale ścieżka jego procesów działających w tle oraz współpraca z innymi agentami są dla użytkownika przejrzyste i podlegają jego kontroli.

### Agent (Czas)

Tak agent działa w czasie. Te zasady wskazują, jak projektować agentów współdziałających z przeszłością, teraźniejszością i przyszłością.

- **Przeszłość**: Uwzględnianie historii obejmującej zarówno stan, jak i kontekst.
  - Agent dostarcza trafniejsze wyniki na podstawie analizy bogatszych danych historycznych, wykraczającej poza samo wydarzenie, osoby lub stany.
  - Agent tworzy powiązania między przeszłymi wydarzeniami i aktywnie odwołuje się do pamięci, aby reagować na bieżące sytuacje.
- **Teraźniejszość**: Podpowiadanie zamiast powiadamiania.
  - Agent stosuje całościowe podejście do interakcji z ludźmi. Gdy coś się wydarzy, wykracza poza statyczne powiadomienia i inne sztywne formy komunikacji. Może uprościć procesy lub dynamicznie generować wskazówki, które we właściwym momencie kierują uwagę użytkownika.
  - Agent dostarcza informacje z uwzględnieniem kontekstu, zmian społecznych i kulturowych oraz intencji użytkownika.
  - Interakcja z agentem może być stopniowa i ewoluować/oraz z czasem zyskiwać na złożoności, aby wspierać użytkowników w dłuższej perspektywie.
- **Przyszłość**: Dostosowywanie się i ewolucja.
  - Agent dostosowuje się do różnych urządzeń, platform i form komunikacji.
  - Agent dostosowuje się do zachowań użytkownika i jego potrzeb związanych z dostępnością, a także można go swobodnie personalizować.
  - Agent jest kształtowany przez ciągłe interakcje z użytkownikiem i ewoluuje dzięki nim.

### Agent (Rdzeń)

To kluczowe elementy leżące u podstaw projektu agenta.

- **Akceptuj niepewność, ale buduj zaufanie**.
  - Należy oczekiwać pewnego stopnia niepewności działania agenta. Niepewność jest kluczowym elementem projektowania agentów.
  - Zaufanie i przejrzystość stanowią fundament projektowania agentów.
  - Ludzie kontrolują, kiedy agent jest włączony,/a jego stan włączenia jest zawsze wyraźnie widoczny.

## Wytyczne dotyczące wdrażania tych zasad

Stosując powyższe zasady projektowania, kieruj się następującymi wytycznymi:

1. **Przejrzystość**: Informuj użytkownika, że wykorzystywana jest AI i jak ona działa (w tym o wcześniejszych działaniach)oraz o tym, jak przekazywać opinię i modyfikować system.
2. **Kontrola**: Pozwól użytkownikowi dostosowywać system, określać preferencje i personalizować go, a także kontrolować system i jego atrybuty (w tym decydować o zapominaniu informacji).
3. **Spójność**: Dąż do spójnych, wielomodalnych doświadczeń na różnych urządzeniach i w różnych punktach dostępu. W miarę możliwości używaj znanych elementów interfejsu/i doświadczenia użytkownika (np. ikony mikrofonu do interakcji głosowej) oraz w jak największym stopniu ograniczaj obciążenie poznawcze klienta (np. stawiaj na zwięzłe odpowiedzi, pomoce wizualne i treści „Dowiedz się więcej”).

## Jak zaprojektować agenta podróży zgodnie z tymi zasadami i wytycznymi

Wyobraź sobie, że projektujesz agenta podróży. Oto jak możesz podejść do stosowania zasad i wytycznych projektowania:

1. **Przejrzystość** – Poinformuj użytkownika, że agent podróży korzysta z AI. Podaj podstawowe wskazówki dotyczące rozpoczęcia pracy (np. wiadomość „Cześć” i przykładowe polecenia). Zamieść te informacje na stronie produktu. Pokaż listę poleceń użytych wcześniej przez użytkownika. Wyjaśnij, jak przekazywać opinię (np. za pomocą przycisków kciuka w górę i w dół lub przycisku „Prześlij opinię”). Jasno określ, czy agent podlega ograniczeniom dotyczącym użycia lub tematów.
2. **Kontrola** – Dopilnuj, aby użytkownik wiedział, jak może modyfikować agenta po jego utworzeniu, na przykład za pomocą instrukcji systemowej. Pozwól użytkownikowi wybrać szczegółowość odpowiedzi agenta, styl pisania oraz tematy, których agent powinien unikać. Umożliw użytkownikowi przeglądanie i usuwanie powiązanych plików lub danych, poleceń oraz wcześniejszych rozmów.
3. **Spójność** – Zadbaj o to, by ikony udostępniania polecenia, dodawania pliku lub zdjęcia oraz oznaczania osoby lub elementu były standardowe i rozpoznawalne. Używaj ikony spinacza, aby oznaczyć przesyłanie pliku/i udostępnianie go agentowi, a ikony obrazu — przesyłanie grafiki.

## Przykładowy kod

Użyj tego samego logowania CLI, projektu Foundry i wdrożenia modelu co w lekcjach 01 i 02. Jeśli wystąpi błąd poświadczeń, sprawdź [dzierżawcę, subskrypcję i rolę w projekcie](../00-course-setup/README.md#verify-your-setup) przed zmianą konta.

- Python: [Agent Framework](./code_samples/03-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/03-dotnet-agent-framework.md)


## Masz więcej pytań o wzorce projektowe systemów agentowych AI?

Dołącz do [serwera Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) aby poznać innych uczących się, wziąć udział w konsultacjach i uzyskać odpowiedzi na pytania dotyczące agentów AI.

## Dodatkowe zasoby

- <a href="https://openai.com" target="_blank">Praktyki zarządzania systemami agentowej AI | OpenAI</a>
- <a href="https://microsoft.com" target="_blank">Projekt HAX Toolkit — Microsoft Research</a>
- <a href="https://responsibleaitoolbox.ai" target="_blank">Responsible AI Toolbox</a>

## Poprzednia lekcja

[Poznajemy platformy agentowe](../02-explore-agentic-frameworks/README.md)

## Następna lekcja

[Wzorzec projektowy użycia narzędzi](../04-tool-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->