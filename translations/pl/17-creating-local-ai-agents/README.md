# Tworzenie lokalnych agentów AI przy użyciu Microsoft Foundry Local i Qwen

![Tworzenie lokalnych agentów AI](../../../translated_images/pl/lesson-17-thumbnail.f86434c595a408fc.webp)

Poprzednia lekcja przeniosła agentów *w górę* — do chmury. Ta sprowadza ich *na dół* — na pojedynczą maszynę. Po jej ukończeniu będziesz mieć działającego asystenta inżynierskiego, który rozumuje, wywołuje narzędzia, odczytuje pliki i przeszukuje dokumentację — **bez ani jednego wywołania inferencji w chmurze.**

Po co miałoby ci na tym zależeć? W rzeczywistej pracy inżynierskiej stale pojawiają się trzy powody:

- **Prywatność.** Kod i dokumenty nigdy nie opuszczają maszyny. Żadne prompty, fragmenty kodu ani dane klientów nie przekraczają granicy sieci.
- **Koszty.** Lokalna inferencja nie wiąże się z opłatami za tokeny. Możesz pracować cały dzień, płacąc jedynie za prąd.
- **Praca offline.** W samolocie, w bezpiecznym obiekcie lub podczas awarii agent nadal działa.

Kompromis polega na tym, że zamiast przełomowego modelu chmurowego używasz **małego modelu językowego (SLM)** działającego na procesorze CPU, GPU lub NPU. Ta lekcja dotyczy tworzenia agentów, które są *dobre* mimo tych ograniczeń, a nie udawania, że ich nie ma.

## Wprowadzenie

W tej lekcji omówimy:

- **Małe modele językowe (SLM)** — czym są, w czym się sprawdzają, a w czym nie.
- **Microsoft Foundry Local** — środowisko uruchomieniowe, które pobiera modele i udostępnia je na urządzeniu za pośrednictwem **interfejsu API zgodnego z OpenAI**.
- **Modele Qwen obsługujące wywoływanie funkcji** — SLM-y, które niezawodnie generują wywołania narzędzi, dzięki czemu możliwe są lokalne *agenty* (a nie tylko lokalny czat).
- **Lokalne narzędzia, lokalne RAG i lokalne MCP** — zapewnianie agentowi możliwości bez korzystania z chmury.
- **Wzorce hybrydowe** — kiedy korzystać z rozwiązań lokalnych, a kiedy sięgnąć po chmurę.

## Cele nauki

Po ukończeniu tej lekcji będziesz wiedzieć, jak:

- Wyjaśniać kompromisy związane z SLM-ami i wybierać odpowiednie zastosowania lokalnych agentów.
- Udostępniać lokalnie model Qwen za pomocą Foundry Local i łączyć się z nim przez punkt końcowy zgodny z OpenAI.
- Tworzyć agenta wywołującego narzędzia, który działa w całości na twojej stacji roboczej.
- Dodawać lokalne RAG do własnych dokumentów przy użyciu lokalnej bazy wektorowej (Chroma).
- Łączyć agenta z lokalnym serwerem MCP i rozważać hybrydowe projekty lokalne/chmurowe.

## Wymagania wstępne

Zakładamy, że ukończono wcześniejsze lekcje i swobodnie posługujesz się:

- [Używaniem narzędzi](../04-tool-use/README.md) (lekcja 4) i [Agentic RAG](../05-agentic-rag/README.md) (lekcja 5).
- [Protokołami agentów / MCP](../11-agentic-protocols/README.md) (lekcja 11).
- [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (lekcja 14).

Potrzebne będą również:

- Stacja robocza dla dewelopera. **8 GB pamięci RAM to realistyczne minimum**; 16 GB lub więcej zapewnia komfortową pracę. GPU lub NPU pomaga, ale nie jest wymagane.
- Zainstalowany **Microsoft Foundry Local** (zobacz sekcję konfiguracji poniżej).
- Python 3.12+ i pakiety z repozytorium [`requirements.txt`](../../../requirements.txt), a także `foundry-local-sdk` (2.x), `openai` i `chromadb` na potrzeby tej lekcji.

## Małe modele językowe: właściwe narzędzie do pracy lokalnej

Przełomowy model chmurowy ma setki miliardów parametrów i zaplecze centrum danych. SLM ma kilka miliardów parametrów i musi zmieścić się w pamięci RAM twojego laptopa. Ta różnica wyznacza jasne oczekiwania.

**SLM-y dobrze radzą sobie z:**

- Zadaniami o ustrukturyzowanym, ograniczonym zakresie — klasyfikacją, ekstrakcją i streszczaniem znanego dokumentu.
- **Wywoływaniem narzędzi** — wyborem funkcji do wywołania i jej argumentów.
- Szybką, tanią i prywatną pracą na własnych danych.

**SLM-y gorzej radzą sobie z:**

- Otwartym, wieloetapowym rozumowaniem na podstawie obszernego kontekstu.
- Szeroką wiedzą o świecie (widziały mniej i więcej zapominają).

Najlepsza strategia dla lokalnych agentów jest więc następująca: **pozwól SLM-owi koordynować działania, a ciężką pracę zostaw narzędziom.** Model nie musi *znać* twojej bazy kodu — musi wiedzieć, kiedy wywołać `read_file` i `search_docs`. To bezpośrednio wykorzystuje mocne strony SLM-a.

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

**Microsoft Foundry Local** to lekkie środowisko uruchomieniowe, które pobiera modele, zarządza nimi i udostępnia je w całości na twojej maszynie. Najważniejszą dla nas funkcją jest udostępnianie **punktu końcowego HTTP zgodnego z OpenAI** — dzięki temu pakiet SDK OpenAI i klient OpenAI z Microsoft Agent Framework mogą z nim współpracować po zmianie jedynie `base_url`. Wszystko, czego nauczyłeś się o tworzeniu agentów, ma bezpośrednie zastosowanie; zmienia się tylko punkt końcowy — z chmury na `localhost`.

Foundry Local automatycznie dobiera też najlepszą wersję modelu dla twojego sprzętu — wersję CPU, CUDA/GPU lub NPU — dzięki czemu nie musisz ręcznie optymalizować jej pod każdą maszynę.

### Konfiguracja

Zainstaluj Foundry Local (instrukcje dla danego systemu operacyjnego znajdziesz w [dokumentacji](https://learn.microsoft.com/azure/foundry-local/get-started)), a następnie sprawdź, czy działa:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Po uruchomieniu usługi dostępny będzie lokalny punkt końcowy zgodny z OpenAI (zazwyczaj `http://localhost:PORT/v1`). Notatnik używa `foundry-local-sdk` do pobrania i załadowania modelu oraz uruchomienia samego punktu końcowego, a następnie odczytuje adres URL z SDK, więc nie musisz na stałe wpisywać portu w kodzie.

## Wywoływanie funkcji w Qwen: dlaczego ma znaczenie

Agent jest agentem tylko wtedy, gdy potrafi wywoływać narzędzia. Wiele SLM-ów potrafi prowadzić rozmowę, ale generuje zawodne i niepoprawne wywołania narzędzi. Modele **Qwen** są trenowane pod kątem wywoływania funkcji i konsekwentnie generują poprawnie sformatowane struktury wywołań narzędzi — właśnie dzięki temu lokalny model czatu staje się lokalnym *agentem*.

Przepływ działania to znana ci już standardowa pętla wywoływania narzędzi, uruchamiana po prostu na urządzeniu:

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

Wyszukiwanie dokumentacji to obszar, w którym lokalni agenci naprawdę się przydają. Zamiast liczyć na to, że SLM zapamiętał dokumentację twojego frameworka, umieszczasz ją w **lokalnej bazie wektorowej** i pozwalasz agentowi pobierać potrzebne fragmenty na żądanie.

Używamy **Chroma** — osadzonej bazy wektorowej działającej w tym samym procesie, bez konieczności zarządzania serwerem. Cały potok działa lokalnie: lokalny model embeddingowy → lokalne wektory → lokalne pobieranie → lokalny SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

To ten sam wzorzec Agentic RAG co w lekcji 5 — zmieniło się tylko to, że każdy komponent działa na twojej maszynie.

## Lokalne serwery MCP

[MCP](../11-agentic-protocols/README.md) to protokół transportowy, a nie usługa chmurowa. Serwer MCP może działać jako lokalny proces na `stdio`, udostępniając agentowi narzędzia za pośrednictwem standardowego protokołu. Dzięki temu możesz korzystać z coraz większego ekosystemu serwerów MCP — dostępu do systemu plików, operacji git i zapytań do baz danych — całkowicie offline.

Podejście do bezpieczeństwa różni się od tego w chmurze, ale nadal jest istotne: lokalny serwer MCP działa z uprawnieniami użytkownika, dlatego ogranicz zakres jego dostępu (do katalogu projektu, a nie całego katalogu domowego) i traktuj jego wyniki jako dane wejściowe wymagające weryfikacji.

## Hybrydowe wzorce chmurowo-lokalne

Podejście lokalne jako priorytet nie oznacza korzystania wyłącznie z rozwiązań lokalnych. Dojrzałe systemy kierują zadania zależnie od ich wrażliwości i trudności:

| Sytuacja | Gdzie działa |
| --- | --- |
| Wrażliwy kod / dane lub praca offline | **Lokalny SLM** |
| Proste zadanie o ograniczonym zakresie | **Lokalny SLM** (tani, szybki) |
| Trudne, wieloetapowe rozumowanie na niewrażliwych danych | **Model chmurowy** |
| Wszystko podczas awarii | **Lokalny SLM** (łagodne ograniczenie funkcjonalności) |

To nawiązuje do koncepcji **kierowania do modeli** z lekcji 16 — z tą różnicą, że jednym z „modeli” jest teraz twoja własna maszyna. Solidny projekt przechodzi na rozwiązanie lokalne, gdy chmura jest niedostępna, dzięki czemu jakość działania agenta spada, zamiast całkowicie przestać działać.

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

## Ćwiczenie praktyczne: lokalny asystent inżynierski

Otwórz [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) i wykonaj zawarte w nim instrukcje. Zbudujesz **lokalnego asystenta inżynierskiego**, który działa w całości na twojej stacji roboczej i potrafi:

1. **Wywoływać narzędzia** — za pomocą wywoływania funkcji w Qwen przez Foundry Local.
2. **Wykonywać lokalne operacje na plikach** — wyświetlać listę plików i odczytywać pliki w katalogu projektu.
3. **Analizować kod** — podawać podstawowe metryki pliku źródłowego.
4. **Przeszukiwać dokumentację** — korzystać z lokalnego RAG na folderze dokumentacji z użyciem Chroma.
5. **Korzystać z MCP** — łączyć się z lokalnym serwerem MCP (z możliwością pominięcia tego kroku, jeśli żaden serwer nie jest skonfigurowany).

Na żadnym etapie nie jest używana inferencja w chmurze.

### Omówienie

Asystent łączy się z Foundry Local przez punkt końcowy zgodny z OpenAI, więc kod agenta wygląda niemal identycznie jak w lekcjach poświęconych chmurze — zmienia się tylko klient:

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

Narzędzia to zwykłe funkcje Pythona z ograniczonym dostępem do katalogu projektu:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Zwróć uwagę na kontrolę piaskownicy — nawet lokalne narzędzie odczytujące dowolne ścieżki stanowi zagrożenie. W notatniku dostęp każdego narzędzia jest ograniczony do jednego katalogu głównego projektu.

## Sprawdzenie wiedzy

Sprawdź swoją wiedzę przed przejściem do zadania.

**1. Podaj dwa konkretne powody, dla których warto uruchamiać agenta lokalnie zamiast w chmurze.**

<details>
<summary>Odpowiedź</summary>

Dowolne dwa z następujących: **prywatność** (kod i dane nigdy nie opuszczają maszyny), **koszty** (brak opłat za inferencję naliczanych za token) oraz **możliwość pracy offline** (działa bez sieci — w samolocie, w bezpiecznym obiekcie lub podczas awarii). Częstym powodem związanym z prywatnością są wymogi regulacyjne lub zgodności, które zabraniają wysyłania danych poza urządzenie.
</details>

**2. Jaki jest zalecany podział zadań między SLM a jego narzędzia w lokalnym agencie i dlaczego?**

<details>
<summary>Odpowiedź</summary>

Pozwól SLM-owi **koordynować działania** (decydować, które narzędzie wywołać i z jakimi argumentami), a **ciężką pracę zostaw narzędziom** (odczytywanie plików, pobieranie dokumentacji, obliczanie wyników). SLM-y dobrze radzą sobie z ograniczonymi decyzjami, takimi jak wybór narzędzia, ale słabiej z szeroką wiedzą i długim, wieloetapowym rozumowaniem, dlatego wykorzystanie narzędzi odpowiada ich mocnym stronom.
</details>

**3. Co umożliwia ponowne wykorzystanie kodu agenta chmurowego z Foundry Local?**

<details>
<summary>Odpowiedź</summary>

Foundry Local udostępnia **punkt końcowy HTTP zgodny z OpenAI**. Pakiet SDK OpenAI i klient OpenAI z Agent Framework współpracują z nim po zmianie jedynie `base_url` (oraz użyciu lokalnego zastępczego klucza API). Cała pozostała część kodu agenta pozostaje bez zmian.
</details>

**4. Dlaczego używamy konkretnie modelu Qwen obsługującego wywoływanie funkcji, a nie dowolnego SLM-a?**

<details>
<summary>Odpowiedź</summary>

Ponieważ agent musi niezawodnie generować poprawnie sformatowane **wywołania narzędzi**. Wiele SLM-ów potrafi prowadzić rozmowę, ale generuje niepoprawne lub niespójne struktury wywołań narzędzi. Modele Qwen są trenowane pod kątem wywoływania funkcji i generują spójne wywołania narzędzi, dzięki czemu lokalny model czatu staje się działającym lokalnym agentem.
</details>

**5. Które komponenty lokalnego potoku RAG działają na maszynie?**

<details>
<summary>Odpowiedź</summary>

Wszystkie: model embeddingowy, baza wektorowa (Chroma, na dysku), etap pobierania i SLM. Dokumenty są lokalnie przekształcane w embeddingi, przechowywane i pobierane, a następnie przetwarzane przez lokalny model — żaden komponent nie korzysta z chmury.
</details>

**6. Lokalny serwer MCP działa na twojej maszynie. Czy to oznacza, że jest automatycznie bezpieczny? Jakie środki ostrożności nadal należy podjąć?**

<details>
<summary>Odpowiedź</summary>

Nie. Lokalny serwer MCP działa z uprawnieniami użytkownika, więc może uzyskać dostęp do wszystkiego, do czego masz dostęp ty. Ogranicz jego zakres do niezbędnych zasobów (na przykład do pojedynczego katalogu projektu zamiast całego katalogu domowego) i traktuj jego wyniki jako dane wejściowe, które należy zweryfikować przed podjęciem działania.
</details>

**7. Opisz rozsądną regułę hybrydowego kierowania zadań, która uwzględnia model lokalny.**

<details>
<summary>Odpowiedź</summary>

Kieruj wrażliwe żądania i żądania obsługiwane offline do lokalnego SLM-a; proste zadania o ograniczonym zakresie kieruj do lokalnego SLM-a ze względu na szybkość i koszty; trudne, wieloetapowe rozumowanie na niewrażliwych danych kieruj do modelu chmurowego; a jeśli chmura jest niedostępna, przełączaj się na lokalny SLM, aby agent działał z ograniczoną jakością zamiast całkowicie przestać działać. To kierowanie do modeli (lekcja 16), w którym jednym z modeli jest lokalna maszyna.
</details>

**8. Jaka jest realistyczna minimalna ilość pamięci RAM do uruchomienia lokalnego agenta z tej lekcji i jakie korzyści daje większa ilość RAM-u?**

<details>
<summary>Odpowiedź</summary>

Realistyczne minimum to około **8 GB**; 16 GB lub więcej zapewnia komfortową pracę. Większa ilość RAM-u pozwala uruchamiać większe i bardziej zaawansowane modele oraz przechowywać więcej kontekstu w pamięci. GPU lub NPU przyspiesza inferencję, ale nie jest wymagane — gdy akcelerator jest niedostępny, Foundry Local wybiera wersję CPU.
</details>

## Zadanie

Rozbuduj lokalnego asystenta inżynierskiego, tworząc **lokalnego recenzenta dokumentacji** dla wybranego niewielkiego projektu (jeśli chcesz, skorzystaj z jednego z folderów lekcji w tym repozytorium).

Twoje rozwiązanie powinno:

1. **Zindeksować rzeczywisty folder z dokumentacją/kodem** w Chroma (co najmniej pięć plików).
2. **Dodaj narzędzie `find_todos`**, które przeszukuje projekt w poszukiwaniu komentarzy `TODO`/`FIXME` i zwraca je wraz z nazwą pliku i numerem wiersza — z zachowaniem tego samego sprawdzania piaskownicy co `read_file`.
3. **Zadaj agentowi trzy pytania**, które zmuszą go do łączenia narzędzi: jedno czysto RAG-owe, jedno wymagające odczytania konkretnego pliku i jedno wymagające znalezienia TODO.
4. **Zmierz to**: zmierz czas każdej z trzech odpowiedzi i odnotuj wyniki w komórce markdown. Skomentuj, czy opóźnienie jest akceptowalne w przypadku planowanego przepływu pracy.

Następnie napisz krótki akapit o tym, **co przenieść do chmury, a co pozostawić lokalnie** w przypadku tego narzędzia do przeglądu kodu, i dlaczego. Ocenie podlega poprawność połączenia komponentów lokalnych oraz spójność rozumowania dotyczącego rozwiązania hybrydowego — nie jakość modelu.

## Podsumowanie

W tej lekcji zbudowano agenta działającego całkowicie na własnym komputerze:

- **SLM-y** wymieniają szeroki zakres możliwości na prywatność, niższe koszty i działanie offline — sprawdzają się najlepiej, gdy **orkiestrują narzędzia**, zamiast samodzielnie przechowywać całą wiedzę.
- **Foundry Local** udostępnia modele na urządzeniu za pośrednictwem **punktu końcowego zgodnego z OpenAI**, dzięki czemu kod agenta chmurowego można przenieść, wprowadzając jedną zmianę w wierszu.
- **Modele Qwen obsługujące wywoływanie funkcji** umożliwiają niezawodne lokalne wywoływanie narzędzi, a tym samym tworzenie lokalnych *agentów*.
- **Lokalne RAG** (Chroma) i **lokalne MCP** zapewniają agentowi możliwości bez opuszczania komputera.
- **Wzorce hybrydowe** umożliwiają kierowanie zadań na podstawie ich wrażliwości i trudności, z lokalnym rozwiązaniem jako bezproblemowym wariantem zapasowym.

Na tym kończy się cykl wdrażania: w lekcji 16 skalowano agentów do środowiska Microsoft Foundry, a w tej lekcji — do pojedynczej stacji roboczej. Następna lekcja dotyczy zabezpieczania wdrożonych agentów.

## Dodatkowe materiały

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