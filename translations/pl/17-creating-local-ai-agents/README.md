# Tworzenie lokalnych agentów AI przy użyciu Microsoft Foundry Local i Qwen

![Tworzenie lokalnych agentów AI](../../../translated_images/pl/lesson-17-thumbnail.f86434c595a408fc.webp)

W poprzedniej lekcji skalowaliśmy agentów *w górę* do chmury. W tej przenosimy ich *w dół* na pojedynczą maszynę. Po jej ukończeniu będziesz mieć działającego asystenta inżynierskiego, który rozumuje, wywołuje narzędzia, odczytuje Twoje pliki i przeszukuje dokumentację — **bez ani jednego wywołania wnioskowania w chmurze.**

Po co? Z powodów, które stale pojawiają się w rzeczywistej pracy inżynierskiej:

- **Prywatność.** Kod i dokumenty nigdy nie opuszczają maszyny. Żadne polecenie, fragment kodu ani dane klienta nie przekraczają granicy sieci.
- **Koszt.** Lokalne wnioskowanie nie wiąże się z opłatą za tokeny. Możesz pracować przez cały dzień, płacąc tylko za prąd.
- **Praca offline.** W samolocie, w zabezpieczonym obiekcie lub podczas awarii agent nadal działa.

Kompromis polega na tym, że zamiast chmurowego modelu najnowszej generacji używasz **małego modelu językowego (SLM)** działającego na CPU, GPU lub NPU. Ta lekcja dotyczy tworzenia agentów, które są *skuteczne* w ramach tych ograniczeń, zamiast udawać, że ich nie ma.

## Wprowadzenie

W tej lekcji omówimy:

- **małe modele językowe (SLM-y)** — czym są, w czym sprawdzają się najlepiej, a z czym sobie nie radzą.
- **Microsoft Foundry Local** — środowisko uruchomieniowe, które pobiera i udostępnia modele na urządzeniu za pośrednictwem **interfejsu API zgodnego z OpenAI**.
- **modele Qwen obsługujące wywoływanie funkcji** — SLM-y, które niezawodnie generują wywołania narzędzi, dzięki czemu lokalni *agenci* (nie są tylko lokalnym czatem) stają się możliwi.
- **lokalne narzędzia, lokalne RAG i lokalny MCP** — wyposażanie agenta w możliwości bez użycia chmury.
- **wzorce hybrydowe** — kiedy pozostać przy rozwiązaniu lokalnym, a kiedy skorzystać z chmury.

## Cele nauczania

Po ukończeniu tej lekcji będziesz wiedzieć, jak:

- wyjaśnić kompromisy związane z SLM-ami i wybrać odpowiednie zastosowania lokalnych agentów.
- uruchomić lokalnie model Qwen za pomocą Foundry Local i połączyć się z nim przez punkt końcowy zgodny z OpenAI.
- zbudować agenta wywołującego narzędzia, który działa w całości na Twojej stacji roboczej.
- dodać lokalne RAG oparte na własnych dokumentach, korzystając z lokalnej wektorowej bazy danych (Chroma).
- połączyć agenta z lokalnym serwerem MCP i rozważyć hybrydowe projekty lokalno-/chmurowe.

## Wymagania wstępne

Zakładamy, że ukończyłeś wcześniejsze lekcje i swobodnie posługujesz się:

- [korzystaniem z narzędzi](../04-tool-use/README.md) (Lekcja 4) oraz [agentowym RAG](../05-agentic-rag/README.md) (Lekcja 5).
- [protokołami agentowymi / MCP](../11-agentic-protocols/README.md) (Lekcja 11).
- platformą [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lekcja 14).

Potrzebne będą również:

- stacja robocza dla programisty. **8 GB RAM to realistyczne minimum**; 16 GB lub więcej zapewnia komfortową pracę. GPU lub NPU pomaga, ale nie jest wymagane.
- **Microsoft Foundry Local** zainstalowane (zobacz sekcję konfiguracji poniżej).
- Python 3.12+ i pakiety z repozytorium [`requirements.txt`](../../../requirements.txt), a także `foundry-local-sdk` (2.x), `openai`oraz `chromadb` na potrzeby tej lekcji.

## Małe modele językowe: właściwe narzędzie do pracy lokalnej

Model chmurowy najnowszej generacji ma setki miliardów parametrów i zaplecze centrum danych. SLM ma kilka miliardów parametrów i musi zmieścić się w pamięci RAM laptopa. Ta różnica pozwala określić realistyczne oczekiwania.

**SLM-y dobrze radzą sobie z:**

- ustrukturyzowanymi, ograniczonymi zadaniami — klasyfikacją, ekstrakcją i podsumowywaniem znanego dokumentu.
- **wywoływaniem narzędzi** — wybieraniem funkcji do wywołania i przekazywaniem jej odpowiednich argumentów.
- szybką, tanią i prywatną pracą na własnych danych.

**SLM-y gorzej radzą sobie z:**

- otwartym rozumowaniem wieloetapowym w obszernym kontekście.
- szeroką wiedzą o świecie (widziały mniej i więcej zapominają).

Dlatego najlepsza strategia dla lokalnych agentów to: **powierzyć SLM-owi koordynację, a ciężką pracę narzędziom.** Model nie musi *znać* Twojej bazy kodu — musi wiedzieć, kiedy wywołać `read_file` oraz `search_docs`. To bezpośrednio wykorzystuje mocne strony SLM-a.

```mermaid
flowchart LR
    U[Developer] --> A[Local SLM Agent]
    A -->|decides which tool| T1[read_file]
    A -->|decides which tool| T2[search_docs RAG]
    A -->|decides which tool| T3[analyze_code]
    T1 --> A
    T2 --> A
    T3 --> A
    A --> R[Answer, fully on-device]
```

## Microsoft Foundry Local

**Microsoft Foundry Local** to lekkie środowisko uruchomieniowe, które pobiera, zarządza i udostępnia modele w całości na Twojej maszynie. Najważniejszą dla nas funkcją jest udostępnianie **punktu końcowego HTTP zgodnego z OpenAI** — dzięki czemu zestaw SDK OpenAI i klient OpenAI z Microsoft Agent Framework współpracują z nim po zmianie tylko `base_url`. Wszystko, czego nauczysz się o tworzeniu agentów, można bezpośrednio przenieść; zmienia się jedynie punkt końcowy, który zamiast wskazywać chmurę, wskazuje `localhost`.

Foundry Local automatycznie wybiera także najlepszą kompilację modelu dla danego sprzętu — kompilację CPU, CUDA/dla GPU albo kompilację NPU — więc nie musisz ręcznie optymalizować konfiguracji dla każdej maszyny.

### Konfiguracja

Zainstaluj Foundry Local (zobacz [dokumentację](https://learn.microsoft.com/azure/foundry-local/get-started) dla swojego systemu operacyjnego), a następnie sprawdź, czy działa:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Po uruchomieniu usługi dostępny będzie lokalny punkt końcowy zgodny z OpenAI (zwykle `http://localhost:PORT/v1`). Notatnik używa `foundry-local-sdk` do pobrania i załadowania modelu oraz uruchomienia samego punktu końcowego, a następnie odczytuje adres URL z zestawu SDK, więc nie musisz wpisywać portu na stałe.

## Wywoływanie funkcji w Qwen: dlaczego ma znaczenie

Agent jest agentem tylko wtedy, gdy potrafi wywoływać narzędzia. Wiele SLM-ów potrafi prowadzić rozmowę, ale generuje zawodne lub niepoprawnie sformatowane wywołania narzędzi. **Modele Qwen** są trenowane pod kątem wywoływania funkcji i konsekwentnie generują poprawnie sformatowane struktury wywołań narzędzi — dzięki temu lokalny model konwersacyjny staje się lokalnym *agentem*.

Przepływ pracy to standardowa, znana już pętla wywoływania narzędzi, działająca po prostu na urządzeniu:

```mermaid
sequenceDiagram
    participant U as User
    participant A as Qwen Agent (local)
    participant T as Local Tool
    U->>A: "What does auth.py do?"
    A->>A: Decide: call read_file
    A->>T: read_file("auth.py")
    T-->>A: file contents
    A->>A: Reason over contents
    A-->>U: Explanation
```

## Lokalne RAG

Wyszukiwanie dokumentacji to obszar, w którym lokalni agenci naprawdę się przydają. Zamiast liczyć na to, że SLM zapamiętał dokumentację Twojego frameworka, zapisujesz ją w postaci wektorów w **lokalnej wektorowej bazie danych** i pozwalasz agentowi pobierać odpowiednie fragmenty na żądanie.

Korzystamy z **Chroma**, osadzonej wektorowej bazy danych, która działa w procesie aplikacji i nie wymaga zarządzania serwerem. Cały potok działa lokalnie: lokalny model osadzający → lokalne wektory → lokalne pobieranie → lokalny SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

To ten sam wzorzec agentowego RAG z Lekcji 5 — zmienia się tylko to, że każdy komponent działa na Twojej maszynie.

## Lokalne serwery MCP

[MCP](../11-agentic-protocols/README.md) to protokół transportowy, a nie usługa chmurowa. Serwer MCP może działać jako lokalny proces na `stdio`, udostępniając agentowi narzędzia za pośrednictwem standardowego protokołu. Dzięki temu możesz całkowicie offline korzystać z rozwijającego się ekosystemu serwerów MCP — dostępu do systemu plików, operacji git czy zapytań do baz danych.

Zasady bezpieczeństwa różnią się od tych w chmurze, ale nadal mają znaczenie: lokalny serwer MCP działa z uprawnieniami użytkownika, dlatego ogranicz zakres jego dostępu do (katalogu projektu, a nie całego katalogu domowego) i traktuj jego wyniki jako dane wejściowe wymagające weryfikacji.

## Wzorce hybrydowe: chmura i rozwiązania lokalne

Podejście lokalne w pierwszej kolejności nie oznacza wyłącznie rozwiązań lokalnych. Dojrzałe systemy wybierają miejsce przetwarzania na podstawie poufności i trudności zadania:

| Sytuacja | Miejsce działania |
| --- | --- |
| Wrażliwy kod / dane lub praca offline | **Lokalny SLM** |
| Proste, ograniczone zadanie | **Lokalny SLM** (tani i szybki) |
| Trudne rozumowanie wieloetapowe na danych niepoufnych | **Model chmurowy** |
| Wszystkie zadania podczas awarii | **Lokalny SLM** (kontrolowane obniżenie jakości działania) |

To odzwierciedla ideę **wyboru modelu** z Lekcji 16 — z tą różnicą, że jednym z „modeli” jest teraz Twoja własna maszyna. Solidny projekt przełącza się na rozwiązanie lokalne, gdy chmura jest niedostępna, dzięki czemu jakość działania agenta spada, zamiast całkowicie zawodzić.

```mermaid
flowchart LR
    Q[Request] --> S{Sensitive or offline?}
    S -->|yes| L[Local SLM]
    S -->|no| C{Needs deep reasoning?}
    C -->|no| L
    C -->|yes| Cloud[Cloud model]
    L --> Out[Response]
    Cloud --> Out
```

## Ćwiczenia praktyczne: lokalny asystent inżynierski

Otwórz [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) i wykonaj ćwiczenia. Zbudujesz **lokalnego asystenta inżynierskiego** działającego w całości na Twojej stacji roboczej, który potrafi:

1. **wywoływać narzędzia** — za pomocą wywoływania funkcji Qwen przez Foundry Local.
2. **wykonywać lokalne operacje na plikach** — wyświetlać listę plików w katalogu projektu i odczytywać je.
3. **analizować kod** — podawać podstawowe statystyki dotyczące pliku źródłowego.
4. **przeszukiwać dokumentację** — korzystać z lokalnego RAG na folderze z dokumentacją i Chroma.
5. **korzystać z MCP** — łączyć się z lokalnym serwerem MCP (z eleganckim pominięciem, jeśli nie skonfigurowano żadnego serwera).

Na żadnym etapie nie jest używane wnioskowanie w chmurze.

### Omówienie

Asystent łączy się z Foundry Local za pośrednictwem punktu końcowego zgodnego z OpenAI, więc kod agenta wygląda niemal identycznie jak w lekcjach poświęconych chmurze — zmienia się tylko klient:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialise the SDK, then download (first run only) and load the model from the catalog.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen2.5-7b")
if not model.is_cached:
    model.download()
model.load()

# Start the built-in OpenAI-compatible web service and point the OpenAI SDK at it.
manager.start_web_service()
client = OpenAI(base_url=manager.urls[0].rstrip("/") + "/v1", api_key="not-required")  # api_key is a local placeholder
```

Narzędzia to zwykłe funkcje Pythona, których zakres ograniczono do katalogu projektu:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Zwróć uwagę na kontrolę piaskownicy — nawet lokalnie narzędzie odczytujące dowolne ścieżki stanowi zagrożenie. W notatniku zakres każdego narzędzia ograniczono do jednego katalogu głównego projektu.

## Sprawdzenie wiedzy

Sprawdź, czy rozumiesz materiał, zanim przejdziesz do zadania.

**1. Podaj dwa konkretne powody, dla których warto uruchamiać agenta lokalnie zamiast w chmurze.**

<details>
<summary>Odpowiedź</summary>

Dowolne dwa z poniższych: **prywatność** (kod i dane nigdy nie opuszczają maszyny), **koszt** (brak opłat za wnioskowanie naliczanych za tokeny)oraz **możliwość pracy offline** (działa bez sieci — w samolocie, w zabezpieczonym obiekcie lub podczas awarii). Wymogi zgodności z przepisami/zabraniające przesyłania danych poza urządzenie są częstym powodem, dla którego liczy się prywatność.
</details>

**2. Jaki podział pracy między SLM-em a jego narzędziami zaleca się w lokalnym agencie i dlaczego?**

<details>
<summary>Odpowiedź</summary>

Pozwól SLM-owi **koordynować pracę** (wybierać narzędzie do wywołania i jego argumenty) a **ciężką pracę wykonywać narzędziom** (odczytywać pliki, pobierać dokumentację i obliczać wyniki). SLM-y dobrze radzą sobie z ograniczonymi decyzjami, takimi jak wybór narzędzia, ale gorzej z szeroką wiedzą i długim rozumowaniem wieloetapowym, więc poleganie na narzędziach wykorzystuje ich mocne strony.
</details>

**3. Co umożliwia ponowne użycie kodu agentów chmurowych z Foundry Local?**

<details>
<summary>Odpowiedź</summary>

Foundry Local udostępnia **punkt końcowy HTTP zgodny z OpenAI**. Zestaw SDK OpenAI i klient OpenAI z Agent Framework współpracują z nim po zmianie jedynie `base_url` (i użyciu lokalnego zastępczego klucza API). Cała pozostała część kodu agenta pozostaje bez zmian.
</details>

**4. Dlaczego używamy konkretnie modelu Qwen obsługującego wywoływanie funkcji, a nie dowolnego SLM-a?**

<details>
<summary>Odpowiedź</summary>

Ponieważ agent musi generować niezawodne, poprawnie sformatowane **wywołania narzędzi**. Wiele SLM-ów potrafi prowadzić rozmowę, ale generuje niepoprawnie sformatowane lub niespójne struktury wywołań narzędzi. Modele Qwen są trenowane pod kątem wywoływania funkcji i generują spójne wywołania narzędzi, dzięki czemu lokalny model konwersacyjny staje się działającym lokalnym agentem.
</details>

**5. Które komponenty lokalnego potoku RAG działają na tej samej maszynie?**

<details>
<summary>Odpowiedź</summary>

Wszystkie: model osadzający, wektorowa baza danych (Chroma, na dysku), etap pobierania oraz SLM. Dokumenty są lokalnie przekształcane w wektory, przechowywane i pobierane, a następnie analizowane przez lokalny model — żaden komponent nie korzysta z chmury.
</details>

**6. Lokalny serwer MCP działa na Twojej maszynie. Czy to automatycznie oznacza, że jest bezpieczny? Jakie środki ostrożności należy nadal podjąć?**

<details>
<summary>Odpowiedź</summary>

Nie. Lokalny serwer MCP działa z uprawnieniami użytkownika, więc może uzyskać dostęp do wszystkiego, do czego Ty masz dostęp. Ogranicz go do niezbędnego zakresu (na przykład do jednego katalogu projektu zamiast całego katalogu domowego) i traktuj jego wyniki jako dane wejściowe, które należy zweryfikować przed podjęciem działania.
</details>

**7. Opisz rozsądną regułę routingu hybrydowego uwzględniającą model lokalny.**

<details>
<summary>Odpowiedź</summary>

Kieruj poufne żądania lub żądania obsługiwane offline do lokalnego SLM-a; proste, ograniczone zadania kieruj do lokalnego SLM-a ze względu na szybkość i koszt; trudne zadania wymagające wieloetapowego rozumowania na danych niepoufnych kieruj do modelu chmurowego; a jeśli chmura jest niedostępna, przełączaj się na lokalny SLM, aby agent działał z obniżoną jakością zamiast całkowicie zawodzić. To wybór modelu (Lekcja 16) z lokalną maszyną jako jednym z modeli.
</details>

**8. Jaka ilość pamięci RAM to realistyczne minimum do uruchomienia lokalnego agenta z tej lekcji i co zyskasz dzięki większej ilości RAM?**

<details>
<summary>Odpowiedź</summary>

Około **8 GB** to realistyczne minimum; 16 GB lub więcej zapewnia komfortową pracę. Większa ilość RAM pozwala uruchamiać większe i bardziej zaawansowane modele oraz przechowywać w pamięci więcej kontekstu. GPU lub NPU przyspiesza wnioskowanie, ale nie jest wymagane — jeśli akcelerator nie jest dostępny, Foundry Local wybiera kompilację CPU.
</details>

## Zadanie

Rozbuduj lokalnego asystenta inżynierskiego, tworząc **lokalnego recenzenta dokumentacji** dla wybranego niewielkiego projektu (możesz użyć folderu z lekcją z tego repozytorium).

Twoje rozwiązanie powinno:

1. **zindeksować rzeczywisty folder z/kodem i dokumentacją** w Chroma (co najmniej pięć plików).
2. **Dodaj `find_todos` narzędzie** które przeszukuje projekt w poszukiwaniu `TODO`/`FIXME` komentarzy i zwraca je wraz z nazwą pliku i numerem wiersza — zachowując tę samą kontrolę piaskownicy co `read_file`.
3. **Zadaj agentowi trzy pytania** które zmuszą go do łączenia narzędzi: jedno czysto RAG-owe, jedno wymagające odczytania konkretnego pliku i jedno wymagające znalezienia TODO.
4. **Zmierz wydajność**: zmierz czas każdej z trzech odpowiedzi i zanotuj go w komórce Markdown. Skomentuj, czy opóźnienie jest akceptowalne w planowanym przez Ciebie przepływie pracy.

Następnie napisz krótki akapit o tym, **co przeniósłbyś do chmury, a co pozostawił lokalnie** w przypadku tego recenzenta i dlaczego. Ocenie podlega to, czy lokalne komponenty są poprawnie połączone oraz czy Twoje rozumowanie dotyczące podejścia hybrydowego jest trafne — nie jakość modelu.

## Podsumowanie

W tej lekcji utworzono agenta działającego w całości na własnym komputerze:

- **SLM-y** oferują mniejszy zakres możliwości w zamian za prywatność, niższe koszty i działanie offline — najlepiej sprawdzają się, gdy **koordynują użycie narzędzi** zamiast samodzielnie dysponować całą wiedzą.
- **Foundry Local** udostępnia modele na urządzeniu za pośrednictwem **punktu końcowego zgodnego z OpenAI**, dzięki czemu kod agenta chmurowego można przenieść za pomocą jednej zmiany w wierszu.
- **Modele Qwen obsługujące wywoływanie funkcji** umożliwiają niezawodne lokalne wywoływanie narzędzi, a tym samym tworzenie lokalnych *agentów* .
- **Lokalne RAG** (Chroma) i **lokalne MCP** zapewniają agentowi nowe możliwości bez opuszczania komputera.
- **Wzorce hybrydowe** pozwalają kierować zadania według wrażliwości danych i stopnia trudności, a rozwiązanie lokalne stanowi niezawodną opcję awaryjną.

To zamyka etap wdrażania: w lekcji 16 skalowano agentów, przenosząc ich do Microsoft Foundry, a w tej lekcji — zmniejszono ich skalę, uruchamiając na pojedynczej stacji roboczej. Następna lekcja dotyczy zabezpieczania wdrożonych agentów.

## Dodatkowe zasoby

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Dokumentacja Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentacja Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Dokumentacja wywoływania funkcji w Qwen</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Baza danych wektorowych Chroma</a>

## Poprzednia lekcja

[Wdrażanie skalowalnych agentów](../16-deploying-scalable-agents/README.md)

## Następna lekcja

[Zabezpieczanie agentów AI](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->