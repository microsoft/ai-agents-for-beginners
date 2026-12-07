# Tworzenie lokalnych agentów AI za pomocą Microsoft Foundry Local i Qwen

![Tworzenie lokalnych agentów AI](../../../translated_images/pl/lesson-17-thumbnail.f86434c595a408fc.webp)

Poprzednia lekcja skalowała agentów *do góry* w chmurę. Ta sprowadza ich *w dół* na pojedynczą maszynę. Pod koniec będziesz mieć działającego asystenta inżynieryjnego, który rozumuje, wywołuje narzędzia, czyta twoje pliki i przeszukuje dokumentację — **bez żadnego wywołania w chmurze.**

Dlaczego miałbyś tego chcieć? Trzy powody, które stale pojawiają się w prawdziwej pracy inżynierskiej:

- **Prywatność.** Kod i dokumenty nigdy nie opuszczają maszyny. Żaden prompt, fragment, żadna dana klienta nie przekracza granicy sieci.
- **Koszt.** Lokalna inferencja nie wiąże się z opłatami za tokeny. Możesz iterować przez cały dzień za cenę prądu.
- **Offline.** W samolocie, w zabezpieczonym obiekcie lub podczas awarii agent nadal działa.

Minusem jest to, że zamieniasz nowoczesny model chmurowy na **Mały Model Językowy (SLM)** działający na CPU, GPU lub NPU. Ta lekcja dotyczy budowania agentów, którzy są *dobrzy* w ramach tego ograniczenia, zamiast udawać, że ono nie istnieje.

## Wprowadzenie

Ta lekcja obejmie:

- **Małe Modele Językowe (SLM)** — czym są, gdzie błyszczą i gdzie mają ograniczenia.
- **Microsoft Foundry Local** — runtime, który pobiera i udostępnia modele na urządzeniu przez **API kompatybilne z OpenAI**.
- **Modele wywoływania funkcji Qwen** — SLM, które niezawodnie generują wywołania narzędzi, co pozwala na istnienie lokalnych *agentów* (nie tylko czatu).
- **Lokalne narzędzia, lokalny RAG i lokalny MCP** — nadają agentowi możliwości bez chmury.
- **Wzorce hybrydowe** — kiedy trzymać się lokalności, a kiedy sięgnąć do chmury.

## Cele nauki

Po ukończeniu tej lekcji będziesz potrafił:

- Wyjaśnić kompromisy SLM i wybrać odpowiednie przypadki użycia lokalnych agentów.
- Uruchomić lokalnie model Qwen z Foundry Local i połączyć się z nim przez punkt końcowy kompatybilny z OpenAI.
- Zbudować agenta wywołującego narzędzia, działającego całkowicie na twoim komputerze stacjonarnym.
- Dodać lokalny RAG do swoich dokumentów za pomocą lokalnej bazy wektorowej (Chroma).
- Połączyć agenta z lokalnym serwerem MCP i przemyśleć hybrydowe projekty lokalne/chmurowe.

## Wymagania wstępne

Ta lekcja zakłada ukończenie wcześniejszych i komfort z:

- [Użycie narzędzi](../04-tool-use/README.md) (Lekcja 4) i [Agentic RAG](../05-agentic-rag/README.md) (Lekcja 5).
- [Protokoły agentowe / MCP](../11-agentic-protocols/README.md) (Lekcja 11).
- [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lekcja 14).

Będziesz także potrzebować:

- Stanowisko developerskie. **8 GB RAM to realistyczne minimum**; 16 GB+ jest wygodne. GPU lub NPU jest pomocne, ale nieobowiązkowe.
- Zainstalowany **Microsoft Foundry Local** (patrz sekcja instalacji poniżej).
- Python 3.12+ i pakiety z repozytorium [`requirements.txt`](../../../requirements.txt), plus `foundry-local-sdk` (2.x), `openai` i `chromadb` do tej lekcji.

## Małe Modele Językowe: Właściwe narzędzie do pracy lokalnej

Nowoczesny model chmurowy ma setki miliardów parametrów i jest wsparty centrum danych. SLM ma kilka miliardów parametrów i musi zmieścić się w RAM twojego laptopa. Ta różnica wyznacza jasne oczekiwania.

**SLM są dobre w:**

- Zorganizowanych, ograniczonych zadaniach — klasyfikacji, ekstrakcji, podsumowywaniu znanego dokumentu.
- **Wywoływaniu narzędzi** — decydowaniu, którą funkcję wywołać i z jakimi argumentami.
- Szybkiej, taniej, prywatnej iteracji na własnych danych.

**SLM są słabsze w:**

- Otwartych, wieloetapowych rozumowaniach na dużych kontekstach.
- Szerokiej wiedzy o świecie (wiedzą mniej, szybciej zapominają).

Wygrywająca strategia dla lokalnych agentów to więc: **niech SLM orkiestruje, a narzędzia niech wykonują ciężką pracę.** Model nie musi *znać* twojej bazy kodu — musi wiedzieć, kiedy wywołać `read_file` i `search_docs`. To trafia w mocne strony SLM.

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

**Microsoft Foundry Local** to lekki runtime, który pobiera, zarządza i udostępnia modele całkowicie na twojej maszynie. Jego najważniejszą dla nas cechą jest to, że udostępnia **HTTP endpoint kompatybilny z OpenAI** — co oznacza, że SDK OpenAI i klient OpenAI z Microsoft Agent Framework działają z nim przy zmianie tylko `base_url`. Wszystko, czego nauczyłeś się o budowaniu agentów, przenosi się bezpośrednio; zmienia się tylko punkt końcowy z chmury na `localhost`.

Foundry Local wybiera też automatycznie najlepszą wersję modelu dla twojego sprzętu — CPU, CUDA/GPU lub NPU — więc nie musisz samodzielnie optymalizować pod konkretne maszyny.

### Instalacja

Zainstaluj Foundry Local (zobacz [dokumentację](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) dla swojego systemu operacyjnego), następnie potwierdź, że działa:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Po uruchomieniu usługi masz lokalny, kompatybilny z OpenAI endpoint (zwykle `http://localhost:PORT/v1`). Notatnik używa `foundry-local-sdk` do pobrania i załadowania modelu oraz do uruchomienia endpointu, a następnie odczytuje URL z SDK, więc nie musisz kodować portu na sztywno.

## Wywoływanie funkcji Qwen: dlaczego to ma znaczenie

Agent jest agentem tylko, jeśli potrafi wywoływać narzędzia. Wiele SLM potrafi prowadzić chat, ale generuje niewiarygodne, niepoprawne wywołania narzędzi. Modele **Qwen** są wytrenowane do wywoływania funkcji i konsekwentnie emitują poprawne struktury wywołań — właśnie to zmienia lokalny model chatowy w lokalnego *agenta*.

Flow to standardowa pętla wywoływania narzędzi, którą już znasz, tylko działa na urządzeniu:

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

## Lokalny RAG

Wyszukiwanie w dokumentacji to miejsce, gdzie lokalne agenty naprawdę się sprawdzają. Zamiast polegać na tym, że SLM zapamiętał twoją dokumentację frameworka, osadzasz te dokumenty w **lokalnej bazie wektorowej** i pozwalasz agentowi pobierać na żądanie odpowiednie fragmenty.

Używamy **Chroma**, wbudowanego magazynu wektorów działającego w procesie, bez potrzeby zarządzania serwerem. Pipeline jest całkowicie lokalny: lokalny model osadzający → lokalne wektory → lokalne wyszukiwanie → lokalny SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

To ten sam wzorzec Agentic RAG z Lekcji 5 — jedyna zmiana to to, że wszystkie komponenty działają na twojej maszynie.

## Lokalne serwery MCP

[MCP](../11-agentic-protocols/README.md) to transport, a nie usługa w chmurze. Serwer MCP może działać jako lokalny proces na `stdio`, udostępniając narzędzia twojemu agentowi przez standardowy protokół. Dzięki temu możesz ponownie wykorzystać rozwijającą się ekosystem serwerów MCP — dostęp do systemu plików, operacje git, zapytania do bazy danych — całkowicie offline.

Postawa bezpieczeństwa różni się od chmury, ale nie jest nieobecna: lokalny serwer MCP działa z uprawnieniami twojego użytkownika, więc ogranicz to, do czego może mieć dostęp (np. katalog projektu, nie cały folder domowy) i traktuj jego wyjścia jako wejścia do walidacji.

## Wzorce hybrydowe chmura-lokalnie

Lokalność na pierwszym miejscu nie znaczy lokalność wyłącznie. Dojrzałe systemy kierują ruch według wrażliwości i trudności:

| Sytuacja | Gdzie działa |
| --- | --- |
| Wrażliwy kod / dane lub offline | **Lokalny SLM** |
| Proste, ograniczone zadanie | **Lokalny SLM** (tanie, szybkie) |
| Trudne, wieloetapowe rozumowanie na danych niewrażliwych | **Model w chmurze** |
| Wszystko podczas awarii | **Lokalny SLM** (łagodne obniżenie jakości) |

To odzwierciedla ideę **trasowania modeli** z Lekcji 16 — tylko że jeden z "modeli" jest teraz twoją własną maszyną. Solidny projekt przełącza się na lokalny, gdy chmura jest niedostępna, więc agent degraduje się jakościowo zamiast całkowicie zawieść.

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

## Laboratorium praktyczne: lokalny asystent inżyniera

Otwórz [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) i przepracuj materiał. Zbudujesz **lokalnego asystenta inżyniera**, który działa całkowicie na twoim komputerze stacjonarnym i potrafi:

1. **Wywoływać narzędzia** — przez wywoływanie funkcji Qwen za pomocą Foundry Local.
2. **Wykonywać lokalne operacje na plikach** — listować i czytać pliki w katalogu projektu.
3. **Analizować kod** — raportować podstawowe metryki na pliku źródłowym.
4. **Przeszukiwać dokumentację** — lokalny RAG w folderze dokumentacji z Chroma.
5. **Korzystać z MCP** — łączyć się z lokalnym serwerem MCP (z łagodnym pominięciem, jeśli żaden nie jest skonfigurowany).

Przez cały czas nie jest wykorzystywana inferencja w chmurze.

### Przewodnik krok po kroku

Asystent łączy się z Foundry Local przez endpoint kompatybilny z OpenAI, więc kod agenta wygląda niemal identycznie jak w lekcjach chmurowych — zmienia się tylko klient:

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

Narzędzia to zwykłe funkcje Pythona ograniczone do katalogu projektu:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Zwróć uwagę na sprawdzenie w piaskownicy — nawet lokalnie narzędzie, które czyta dowolne ścieżki, jest ryzykowne. Notatnik ogranicza każde narzędzie do jednego katalogu głównego projektu.

## Sprawdzenie wiedzy

Przetestuj swoją wiedzę przed przejściem do zadania.

**1. Podaj dwa konkretne powody, by uruchomić agenta lokalnie, a nie w chmurze.**

<details>
<summary>Odpowiedź</summary>

Każde dwa z: **prywatność** (kod i dane nigdy nie opuszczają maszyny), **koszt** (brak opłat za tokeny przy inferencji) oraz **możliwość działania offline** (działa bez sieci — w samolocie, w zabezpieczonym obiekcie lub podczas awarii). Powodem prywatności są często wymogi regulacyjne/zgodności zakazujące wysyłania danych poza urządzenie.
</details>

**2. Jaki jest zalecany podział pracy między SLM a narzędziami w lokalnym agencie i dlaczego?**

<details>
<summary>Odpowiedź</summary>

Niech SLM **orkiestruje** (decyduje, które narzędzie wywołać i z jakimi argumentami), a narzędzia niech **wykonują ciężką pracę** (czytanie plików, pobieranie dokumentów, obliczenia). SLM jest silny w ograniczonych decyzjach jak wybór narzędzia, ale słabszy w szerokiej wiedzy i długim, wieloetapowym rozumowaniu, więc poleganie na narzędziach to wykorzystanie ich mocnych stron.
</details>

**3. Co umożliwia ponowne użycie kodu agentów chmurowych z Foundry Local?**

<details>
<summary>Odpowiedź</summary>

Foundry Local udostępnia **HTTP endpoint kompatybilny z OpenAI**. SDK OpenAI i klient OpenAI z Agent Framework działają z nim przez zmianę tylko `base_url` (i używanie lokalnego klucza API zastępczego). Wszystko inne w kodzie agenta pozostaje takie samo.
</details>

**4. Dlaczego używamy konkretnie modelu wywoływania funkcji Qwen, a nie dowolnego SLM?**

<details>
<summary>Odpowiedź</summary>

Bo agent musi generować niezawodne, dobrze ukształtowane **wywołania narzędzi**. Wiele SLM potrafi czatować, ale produkuje niewłaściwe lub niespójne struktury wywołań. Modele Qwen są trenowane do wywoływania funkcji i tworzą spójne wywołania narzędzi, co przekształca lokalny model czatu w działającego lokalnego agenta.
</details>

**5. W pipeline lokalnego RAG, które komponenty działają na maszynie?**

<details>
<summary>Odpowiedź</summary>

Wszystkie: model osadzania, baza wektorowa (Chroma, na dysku), krok pobierania oraz SLM. Dokumenty są osadzane lokalnie, przechowywane lokalnie, pobierane lokalnie i przetwarzane przez lokalny model — żaden komponent nie dotyka chmury.
</details>

**6. Lokalny serwer MCP działa na twojej maszynie. Czy to oznacza, że jest automatycznie bezpieczny? Jaką ostrożność nadal powinieneś zachować?**

<details>
<summary>Odpowiedź</summary>

Nie. Lokalny serwer MCP działa z uprawnieniami twojego użytkownika, więc może dotknąć wszystkiego, co ty możesz. Ogranicz go do niezbędnego zakresu (np. tylko katalog projektu, a nie cały folder domowy) i traktuj jego wyjścia jak wejścia, które należy zwalidować zanim na nich polegasz.
</details>

**7. Opisz rozsądną regułę hybrydowego trasowania, obejmującą lokalny model.**

<details>
<summary>Odpowiedź</summary>

Kieruj wrażliwe lub offline zapytania do lokalnego SLM; proste, ograniczone zadania do lokalnego SLM dla szybkości i kosztu; trudne, wieloetapowe rozumowania na danych niewrażliwych do modelu w chmurze; wracaj do lokalnego SLM, gdy chmura jest niedostępna, aby agent degradował się łagodnie, zamiast zawieszać działanie. To jest trasowanie modeli (Lekcja 16) z lokalną maszyną jako jednym z modeli.
</details>

**8. Jaka jest realistyczna minimalna wartość RAM do uruchomienia lokalnego agenta w tej lekcji i co daje więcej RAM?**

<details>
<summary>Odpowiedź</summary>

Około **8 GB** to realistyczne minimum; 16 GB+ jest wygodne. Więcej RAM pozwala uruchamiać większe, bardziej zdolne modele i trzymać więcej kontekstu w pamięci. GPU lub NPU przyspiesza inferencję, ale nie jest wymagany — Foundry Local wybiera wersję CPU, gdy nie ma akceleratora.
</details>

## Zadanie

Rozszerz lokalnego asystenta inżynieryjnego o **lokalnego recenzenta dokumentacji** dla małego projektu według wyboru (możesz użyć jednego z folderów lekcji tego repozytorium).

Twoja praca powinna:

1. **Zindeksować realny folder z dokumentacją/kodem** do Chroma (co najmniej pięć plików).
2. **Dodaj narzędzie `find_todos`**, które skanuje projekt w poszukiwaniu komentarzy `TODO`/`FIXME` i zwraca je z nazwą pliku i numerem linii — zachowując tę samą kontrolę sandbox co `read_file`.
3. **Zadaj agentowi trzy pytania**, które zmuszają go do łączenia narzędzi: jedno czysto RAG, jedno wymagające przeczytania konkretnego pliku oraz jedno wymagające znalezienia TODO.
4. **Zmierz to**: zmierz czas każdego z trzech odpowiedzi i zanotuj je w komórce markdown. Skomentuj, czy opóźnienie jest akceptowalne dla twojego zamierzonego przebiegu pracy.

Następnie napisz krótki akapit o tym, **co przeniósłbyś do chmury, a co zachował lokalnie** dla tego recenzenta i dlaczego. Ocena zależy od tego, czy lokalne komponenty są poprawnie połączone oraz czy twoje hybrydowe rozumowanie jest poprawne — a nie od jakości modelu.

## Podsumowanie

W tej lekcji zbudowałeś agenta działającego całkowicie na twoim własnym komputerze:

- **SLM-y** wymieniają wszechstronność na prywatność, koszt i działanie offline — i błyszczą, gdy **orkiestrują narzędzia**, zamiast przechowywać całą wiedzę w sobie.
- **Foundry Local** obsługuje modele na urządzeniu za **zgodnym z OpenAI punktem końcowym**, dzięki czemu twój kod agenta chmurowego przenosi się jednym zmianą w linii.
- **Modele wywołujące funkcje Qwen** umożliwiają niezawodne lokalne wywoływanie narzędzi — a tym samym lokalnych *agentów*.
- **Lokalne RAG** (Chroma) i **lokalny MCP** dają agentowi możliwość działania bez opuszczania maszyny.
- **Wzorce hybrydowe** pozwalają trasować według wrażliwości i trudności, z lokalnym jako eleganckim zapasem.

To kończy etap wdrażania: Lekcja 16 skalowała agentów w Microsoft Foundry, a ta lekcja zmniejszyła ich do pojedynczej stacji roboczej. Następna lekcja dotyczy utrzymania bezpieczeństwa wdrożonych agentów.

## Dodatkowe zasoby

- <a href="https://learn.microsoft.com/azure/ai-foundry/foundry-local/" target="_blank">Dokumentacja Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Dokumentacja Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Dokumentacja wywoływania funkcji Qwen</a>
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