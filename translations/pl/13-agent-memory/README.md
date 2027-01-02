# Pamięć agentów AI 
[![Pamięć agenta](../../../translated_images/pl/lesson-13-thumbnail.959e3bc52d210c64.webp)](https://youtu.be/QrYbHesIxpw?si=qNYW6PL3fb3lTPMk)

Omawiając wyjątkowe korzyści płynące z tworzenia agentów AI, najczęściej wspomina się o dwóch możliwościach: korzystaniu z narzędzi do wykonywania zadań oraz doskonaleniu się z upływem czasu. Pamięć stanowi podstawę tworzenia samodoskonalących się agentów, które mogą zapewniać użytkownikom lepsze doświadczenia.

W tej lekcji przyjrzymy się temu, czym jest pamięć agentów AI, jak nią zarządzać i jak wykorzystywać ją z korzyścią dla naszych aplikacji.

## Wprowadzenie

W tej lekcji omówimy:

• **Zrozumienie pamięci agentów AI**: Czym jest pamięć i dlaczego ma kluczowe znaczenie dla agentów.

• **Implementowanie i przechowywanie pamięci**: Praktyczne metody dodawania pamięci do agentów AI, ze szczególnym uwzględnieniem pamięci krótkotrwałej i długotrwałej.

• **Samodoskonalenie agentów AI**: Jak pamięć pozwala agentom uczyć się na podstawie wcześniejszych interakcji i doskonalić się z upływem czasu.

## Dostępne implementacje

Ta lekcja zawiera dwa obszerne samouczki w formie notesów:

• **[13-agent-memory.ipynb](./13-agent-memory.ipynb)**: Implementuje pamięć za pomocą Mem0 i Azure AI Search z użyciem Microsoft Agent Framework

• **[13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)**: Implementuje pamięć strukturalną za pomocą Cognee, automatycznie tworząc graf wiedzy oparty na wektorach osadzeń, wizualizując go i umożliwiając inteligentne wyszukiwanie

## Cele nauki

Po ukończeniu tej lekcji będziesz wiedzieć, jak:

• **Rozróżniać różne rodzaje pamięci agentów AI**, w tym pamięć roboczą, krótkotrwałą i długotrwałą, a także wyspecjalizowane formy, takie jak pamięć osobowości i epizodyczna.

• **Implementować pamięć krótkotrwałą i długotrwałą agentów AI oraz zarządzać nią** z użyciem Microsoft Agent Framework, wykorzystując narzędzia takie jak Mem0, Cognee, pamięć Whiteboard oraz integrując je z Azure AI Search.

• **Rozumieć zasady działania samodoskonalących się agentów AI** oraz to, jak solidne systemy zarządzania pamięcią przyczyniają się do ciągłego uczenia się i adaptacji.

## Zrozumienie pamięci agentów AI

Zasadniczo **pamięć agentów AI to mechanizmy umożliwiające im zapamiętywanie i przywoływanie informacji**. Informacje te mogą obejmować szczegóły rozmowy, preferencje użytkownika, wcześniejsze działania, a nawet wyuczone wzorce.

Bez pamięci aplikacje AI są często bezstanowe, co oznacza, że każda interakcja zaczyna się od zera. Prowadzi to do powtarzalnych i frustrujących doświadczeń użytkownika, w których agent „zapomina” wcześniejszy kontekst lub preferencje.

### Dlaczego pamięć jest ważna?

inteligencja agenta jest ściśle związana z jego zdolnością do przywoływania i wykorzystywania wcześniejszych informacji. Pamięć pozwala agentom być:

• **Refleksyjnymi**: Uczyć się na podstawie wcześniejszych działań i ich rezultatów.

• **Interaktywnymi**: Utrzymywać kontekst podczas trwającej rozmowy.

• **Proaktywnymi i reaktywnymi**: Przewidywać potrzeby lub odpowiednio reagować na podstawie danych historycznych.

• **Autonomicznymi**: Działać bardziej samodzielnie dzięki wykorzystaniu przechowywanej wiedzy.

Celem implementacji pamięci jest zwiększenie **niezawodności i możliwości agentów**.

### Rodzaje pamięci

#### Pamięć robocza

Można ją porównać do kartki, na której agent zapisuje informacje podczas pojedynczego, trwającego zadania lub procesu myślowego. Przechowuje bieżące informacje potrzebne do obliczenia kolejnego kroku.

W przypadku agentów AI pamięć robocza często obejmuje najistotniejsze informacje z rozmowy, nawet jeśli pełna historia czatu jest długa lub została skrócona. Skupia się na wyodrębnianiu kluczowych elementów, takich jak wymagania, propozycje, decyzje i działania.

**Przykład pamięci roboczej**

W przypadku agenta do rezerwacji podróży pamięć robocza może obejmować bieżącą prośbę użytkownika, na przykład: „Chcę zarezerwować wyjazd do Paryża”. To konkretne wymaganie jest przechowywane w bieżącym kontekście agenta i ukierunkowuje trwającą interakcję.

#### Pamięć krótkotrwała

Ten rodzaj pamięci przechowuje informacje przez czas trwania pojedynczej rozmowy lub sesji. Jest to kontekst bieżącego czatu, dzięki któremu agent może odwoływać się do wcześniejszych wypowiedzi w dialogu.

W przykładach [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) dla zestawu SDK języka Python odpowiada to `AgentSession`, utworzonej za pomocą `agent.create_session()`. Sesja to wbudowana w platformę pamięć krótkotrwała: przechowuje kontekst rozmowy, gdy ponownie używana jest ta sama sesja, ale kontekst ten nie jest zachowywany po zakończeniu sesji ani ponownym uruchomieniu aplikacji. W przypadku informacji i preferencji, które mają być dostępne również w kolejnych sesjach, używaj pamięci długotrwałej — zwykle za pośrednictwem bazy danych, indeksu wektorowego lub innego trwałego magazynu.

**Przykład pamięci krótkotrwałej**

Jeśli użytkownik zapyta: „Ile kosztowałby lot do Paryża?”, a następnie dopyta: „A co z noclegiem na miejscu?”, pamięć krótkotrwała pozwoli agentowi zrozumieć, że „na miejscu” odnosi się do „Paryża” w ramach tej samej rozmowy.

#### Pamięć długotrwała

Są to informacje zachowywane przez wiele rozmów lub sesji. Pozwalają agentom pamiętać preferencje użytkownika, historię interakcji lub wiedzę ogólną przez dłuższy czas. Jest to ważne dla personalizacji.

**Przykład pamięci długotrwałej**

Pamięć długotrwała może przechowywać informację, że „Ben lubi narciarstwo i aktywność na świeżym powietrzu, lubi pić kawę z widokiem na góry i chce unikać trudnych tras narciarskich z powodu wcześniejszego urazu”. Informacje te, poznane podczas wcześniejszych interakcji, wpływają na rekomendacje w kolejnych sesjach planowania podróży, dzięki czemu są one wysoce spersonalizowane.

#### Pamięć osobowości

Ten wyspecjalizowany rodzaj pamięci pomaga agentowi wypracować spójną „osobowość” lub „rolę”. Umożliwia agentowi zapamiętywanie informacji o sobie lub swojej zamierzonej roli, dzięki czemu interakcje są płynniejsze i bardziej ukierunkowane.

**Przykład pamięci osobowości**
Jeśli agent podróżniczy został zaprojektowany jako „ekspert od planowania wyjazdów narciarskich”, pamięć osobowości może wzmacniać tę rolę i wpływać na odpowiedzi, tak aby odpowiadały tonowi i wiedzy eksperta.

#### Przepływ pracy/Pamięć epizodyczna

Ta pamięć przechowuje sekwencję kroków wykonywanych przez agenta podczas złożonego zadania, w tym sukcesy i porażki. To jak zapamiętywanie konkretnych „epizodów” lub wcześniejszych doświadczeń, aby można było się z nich uczyć.

**Przykład pamięci epizodycznej**

Jeśli agent próbował zarezerwować konkretny lot, ale nie udało się to z powodu braku miejsc, pamięć epizodyczna może zapisać tę porażkę. Dzięki temu przy kolejnej próbie agent może poszukać alternatywnych lotów lub lepiej poinformować użytkownika o problemie.

#### Pamięć encji

Polega ona na wyodrębnianiu i zapamiętywaniu konkretnych encji (takich jak osoby, miejsca lub rzeczy) oraz zdarzeń z rozmów. Pozwala agentowi tworzyć ustrukturyzowane rozumienie omawianych kluczowych elementów.

**Przykład pamięci encji**

Z rozmowy o minionej podróży agent może wyodrębnić encje „Paryż”, „Wieża Eiffla” i „kolacja w restauracji Le Chat Noir”. Podczas przyszłej interakcji agent może przypomnieć sobie „Le Chat Noir” i zaproponować dokonanie nowej rezerwacji w tym miejscu.

#### Ustrukturyzowane RAG (generowanie wspomagane wyszukiwaniem)

Choć RAG jest szerszą techniką, „ustrukturyzowane RAG” wyróżnia się jako zaawansowana technologia pamięci. Wyodrębnia obszerne, ustrukturyzowane informacje z różnych źródeł (takich jak rozmowy, wiadomości e-mail czy obrazy) i wykorzystuje je do zwiększenia precyzji, trafności wyszukiwania i szybkości odpowiedzi. W przeciwieństwie do klasycznego RAG, które opiera się wyłącznie na podobieństwie semantycznym, ustrukturyzowane RAG uwzględnia wbudowaną strukturę informacji.

**Przykład ustrukturyzowanego RAG**

Zamiast dopasowywać tylko słowa kluczowe, ustrukturyzowane RAG może analizować szczegóły lotu (takie jak miejsce docelowe, data, godzina i linia lotnicza) na podstawie wiadomości e-mail i zapisywać je w ustrukturyzowany sposób. Umożliwia to precyzyjne zapytania, takie jak: „Jaki lot do Paryża zarezerwowałem na wtorek?”

## Implementowanie i przechowywanie pamięci

Implementowanie pamięci agentów AI obejmuje systematyczny proces **zarządzania pamięcią**, który uwzględnia tworzenie, przechowywanie, pobieranie, integrowanie, aktualizowanie, a nawet „zapominanie” (lub usuwanie) informacji. Szczególnie ważnym elementem jest ich pobieranie.

### Wyspecjalizowane narzędzia pamięci

#### Mem0

Jednym ze sposobów przechowywania pamięci agenta i zarządzania nią jest użycie wyspecjalizowanych narzędzi, takich jak Mem0. Mem0 działa jako trwała warstwa pamięci, dzięki której agenci mogą przywoływać istotne interakcje, przechowywać preferencje użytkowników i kontekst faktograficzny oraz uczyć się na podstawie sukcesów i porażek. Chodzi o to, by agenci bezstanowi stali się agentami stanowym.

Działa ona w oparciu o **dwuetapowy potok pamięci: ekstrakcję i aktualizację**. Najpierw wiadomości dodane do wątku agenta są wysyłane do usługi Mem0, która wykorzystuje duży model językowy (LLM) do podsumowania historii rozmowy i wyodrębnienia nowych wspomnień. Następnie etap aktualizacji oparty na LLM decyduje, czy dodać, zmodyfikować czy usunąć te wspomnienia, zapisując je w hybrydowym magazynie danych, który może obejmować bazy danych wektorowe, grafowe i klucz-wartość. System obsługuje również różne typy pamięci i może wykorzystywać pamięć grafową do zarządzania relacjami między encjami.

#### Cognee

Innym zaawansowanym podejściem jest użycie **Cognee**, — open source’owej pamięci semantycznej dla agentów AI, która przekształca dane ustrukturyzowane i nieustrukturyzowane w przeszukiwalne grafy wiedzy oparte na wektorach osadzeń. Cognee zapewnia **architekturę z dwoma magazynami danych** łączącą wyszukiwanie według podobieństwa wektorowego z relacjami grafowymi. Dzięki temu agenci mogą rozumieć nie tylko, które informacje są podobne, ale też jak poszczególne pojęcia są ze sobą powiązane.

Szczególnie dobrze sprawdza się w **wyszukiwaniu hybrydowym** łączącym podobieństwo wektorowe, strukturę grafu i rozumowanie LLM — od wyszukiwania surowych fragmentów po odpowiadanie na pytania z uwzględnieniem grafu. System utrzymuje **żywą pamięć** która ewoluuje i rozrasta się, a jednocześnie pozostaje przeszukiwalna jako jeden połączony graf, obsługując zarówno krótkotrwały kontekst sesji, jak i trwałą pamięć długotrwałą.

Samouczek w notesie Cognee ([13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)) pokazuje, jak zbudować tę ujednoliconą warstwę pamięci, i zawiera praktyczne przykłady wczytywania różnych źródeł danych, wizualizacji grafu wiedzy oraz wyszukiwania przy użyciu różnych strategii dostosowanych do konkretnych potrzeb agenta.

### Przechowywanie pamięci z użyciem RAG

Oprócz wyspecjalizowanych narzędzi pamięci, takich jak Mem0, możesz korzystać z zaawansowanych usług wyszukiwania, takich jak **Azure AI Search jako zaplecze do przechowywania i pobierania wspomnień**, zwłaszcza w przypadku ustrukturyzowanego RAG.

Dzięki temu możesz ugruntować odpowiedzi agenta we własnych danych, zapewniając większą trafność i dokładność odpowiedzi. Azure AI Search może służyć do przechowywania wspomnień o podróżach związanych z konkretnymi użytkownikami, katalogów produktów lub dowolnej innej wiedzy dotyczącej określonej dziedziny.

Azure AI Search obsługuje funkcje takie jak **ustrukturyzowane RAG**, które doskonale sprawdza się w wyodrębnianiu i pobieraniu obszernych, ustrukturyzowanych informacji z dużych zbiorów danych, takich jak historie rozmów, wiadomości e-mail, a nawet obrazy. Zapewnia to „nadludzką precyzję i skuteczność wyszukiwania” w porównaniu z tradycyjnymi metodami dzielenia tekstu na fragmenty i tworzenia wektorów osadzeń.

## Samodoskonalenie agentów AI

Typowy wzorzec samodoskonalących się agentów polega na wprowadzeniu **"agenta wiedzy"**. Ten odrębny agent obserwuje główną rozmowę między użytkownikiem a agentem nadrzędnym. Jego zadaniem jest:

1. **Wskazywanie wartościowych informacji**: Ustalanie, czy jakąś część rozmowy warto zapisać jako wiedzę ogólną lub konkretną preferencję użytkownika.

2. **Wyodrębnianie i podsumowywanie**: Wyciąganie z rozmowy najważniejszych wniosków lub preferencji.

3. **Zapisywanie w bazie wiedzy**: Trwałe przechowywanie wyodrębnionych informacji, często w bazie danych wektorowych, aby można je było później pobrać.

4. **Wzbogacanie przyszłych zapytań**: Gdy użytkownik przesyła nowe zapytanie, agent wiedzy pobiera istotne zapisane informacje i dołącza je do promptu użytkownika, dostarczając agentowi nadrzędnemu ważny kontekst (podobnie jak w RAG).

### Optymalizacja pamięci

• **Zarządzanie opóźnieniami**: Aby nie spowalniać interakcji z użytkownikiem, można najpierw użyć tańszego i szybszego modelu do szybkiego sprawdzenia, czy daną informację warto zapisać lub pobrać, a bardziej złożony proces ekstrakcji/lub pobierania uruchamiać tylko w razie potrzeby.

• **Utrzymanie bazy wiedzy**: W przypadku rozrastającej się bazy wiedzy rzadziej używane informacje można przenieść do „magazynu zimnego”, aby ograniczyć koszty.

## Masz więcej pytań o pamięć agentów?

Dołącz do [serwera Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) aby poznać innych uczących się, wziąć udział w dyżurach i uzyskać odpowiedzi na pytania dotyczące agentów AI.
## Poprzednia lekcja

[Inżynieria kontekstu dla agentów AI](../12-context-engineering/README.md)

## Następna lekcja

[Poznaj Microsoft Agent Framework](../14-microsoft-agent-framework/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->