---
name: azure-openai-to-responses
license: MIT
---
# Migracja aplikacji Python z Azure OpenAI Chat Completions do Responses API

> **AUTORYTATYWNE WYTYCZNE — POSTĘPUJ DOKŁADNIE ZGODNIE Z NIMI**
>
> Ta umiejętność służy do migracji baz kodu Python korzystających z Azure OpenAI Chat Completions
> do ujednoliconego Responses API. Postępuj dokładnie zgodnie z tymi instrukcjami.
> Nie improwizuj przy mapowaniu parametrów ani nie wymyślaj kształtów API.

---

## Kiedy używać

Użyj tej umiejętności, gdy użytkownik chce:
- Przenieść aplikację Python z Chat Completions do Responses API
- Zaktualizować użycie SDK OpenAI w Pythonie do najnowszego kształtu API dla Azure OpenAI
- Przygotować kod w Pythonie do modeli GPT-5 lub nowszych, które w Azure wymagają Responses
- Przełączyć się z `AzureOpenAI`/`AsyncAzureOpenAI` na standardowego klienta `OpenAI`/`AsyncOpenAI` z punktem końcowym v1
- Naprawić ostrzeżenia o wycofaniu związane z konstruktorami `AzureOpenAI` lub `api_version`

---

## ⚠️ Zgodność modelu — NAJPIERW SPRAWDŹ

> **Przed migracją sprawdź, czy wdrożenie Azure OpenAI obsługuje Responses API.**

### 1. Przetestuj wdrożenie (najszybsza metoda)

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

try:
    resp = client.responses.create(
        model=os.environ["AZURE_OPENAI_DEPLOYMENT"],
        input="ping",
        max_output_tokens=50,
        store=False,
    )
    print(f"✅ Deployment supports Responses API: {resp.output_text}")
except Exception as e:
    print(f"❌ Deployment does NOT support Responses API: {e}")
```

> **Uwaga**: `max_output_tokens` ma minimalną wartość **16** w Azure OpenAI. Wartości poniżej 16 powodują błąd 400. Do testów użyj wartości 50 lub większej.

Jeśli zwróci to błąd 404, model wdrożenia nie obsługuje jeszcze Responses — sprawdź poniższe informacje lub ponownie wdróż obsługiwany model.

### 2. Sprawdź dostępne modele w swoim regionie (zalecane)

Uruchom wbudowane narzędzie sprawdzania zgodności modeli, aby dowiedzieć się, które modele obsługujące Responses API są dostępne w Twoim regionie:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

To narzędzie odpytuje Azure ARM na żywo i wyświetla macierz zgodności — które modele obsługują Responses, dane wyjściowe o określonej strukturze, narzędzia itp. Użyj `--filter gpt-5.1,gpt-5.2` aby zawęzić wyniki, lub `--json` do skryptów.

### 3. Pełne informacje o obsłudze modeli

- **Zapytanie na żywo**: `python migrate.py models` (patrz wyżej — zależne od regionu, zawsze aktualne)
- **Przegląd dostępności**: [Tabela podsumowująca modele i ich dostępność w regionach](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **Szybki start i wskazówki**: **https://aka.ms/openai/start**

### ⚠️ Ograniczenia starszych modeli

> **OSTRZEŻENIE**: Starsze modele (czyli te sprzed `gpt-4.1`) mogą nie obsługiwać w pełni wszystkich funkcji Responses API.
>
> Znane ograniczenia starszych modeli:
> - **`reasoning` parametr**: Nieobsługiwany w wielu modelach bez zdolności rozumowania. Migruj `reasoning` tylko wtedy, gdy występował już w oryginalnym kodzie.
> - **`seed` parametr**: W ogóle nieobsługiwany w Responses API — usuń go ze wszystkich żądań.
> - **Ustrukturyzowane dane wyjściowe przez `text.format`**: Starsze modele mogą nie wymuszać niezawodnie `strict: true` schematów JSON.
> - **Orkiestracja narzędzi**: GPT-5+ orkiestruje wywołania narzędzi w ramach wewnętrznego rozumowania. Starsze modele w Responses nadal działają, ale nie zapewniają tak ścisłej integracji.
> - **Ograniczenia temperatury**: Podczas migracji do `gpt-5`, parametr temperature musi być pominięty lub ustawiony na `1`. Starsze modele nie mają takiego ograniczenia.

### Modele rozumujące z serii O (o1, o3-mini, o3, o4-mini)

Modele z serii O mają unikalne ograniczenia parametrów. Podczas migracji aplikacji korzystających z modeli z serii O:

- **`temperature`**: Musi mieć wartość `1` (lub zostać pominięty). Modele z serii O nie akceptują innych wartości.
- **`max_completion_tokens` → `max_output_tokens`**: Aplikacje korzystające z właściwego dla Azure `max_completion_tokens` muszą przejść na `max_output_tokens`. Ustaw wysokie wartości (4096+) ponieważ tokeny rozumowania wliczają się do limitu.
- **`reasoning_effort`**: Jeśli aplikacja używa `reasoning_effort` (low/medium/high), zachowaj ten parametr — Responses API obsługuje go w modelach z serii O.
- **Zachowanie przesyłania strumieniowego**: Modele z serii O mogą buforować dane wyjściowe do czasu zakończenia rozumowania, a dopiero potem emitować zdarzenia delta tekstu. Przesyłanie strumieniowe nadal działa, ale pierwsze `response.output_text.delta` może nadejść z większym opóźnieniem niż w przypadku modeli GPT.
- **`top_p`**: Nieobsługiwane w modelach z serii O — usuń, jeśli występuje.
- **Korzystanie z narzędzi**: Modele z serii O obsługują narzędzia przez Responses API tak samo jak modele GPT, ale jakość orkiestracji wywołań narzędzi różni się w zależności od modelu.

**Działanie — proaktywna informacja o modelu**: Podczas skanowania sprawdź, którego modelu używa aplikacja (nazwy wdrożeń, zmienne środowiskowe, konfiguracja). Jeśli model pochodzi sprzed `gpt-4.1` (nie gpt-4.1+), poinformuj z wyprzedzeniem użytkownika:
- Migracja będzie działać z obecnym modelem w przypadku podstawowego tekstu, czatu, przesyłania strumieniowego i narzędzi.
- Nowsze modele (`gpt-5.1`, `gpt-5.2`) zapewniają lepszą orkiestrację narzędzi, wymuszanie ustrukturyzowanych danych wyjściowych, rozumowanie i dostępność w różnych regionach.
- Warto rozważyć aktualizację wdrożenia, gdy będzie to możliwe — nie jest ona warunkiem migracji.

Nie blokuj migracji ani jej nie odmawiaj ze względu na wersję modelu. Ta informacja ma jedynie charakter informacyjny.

### GitHub Models NIE obsługuje Responses API

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) nie obsługuje Responses API.**

Jeśli baza kodu zawiera ścieżkę obsługi GitHub Models (wyszukaj `base_url` wskazujące na `models.github.ai` lub `models.inference.ai.azure.com`), **usuń je całkowicie** podczas migracji. Responses API wymaga Azure OpenAI, OpenAI lub zgodnego lokalnego punktu końcowego (np. Ollama z obsługą Responses).

Działanie podczas skanowania:
- Wskaż wszystkie ścieżki obsługi GitHub Models do usunięcia.

---

## Migracja frameworków

Wiele aplikacji korzysta z frameworków wyższego poziomu opartych na OpenAI. Podczas ich migracji zmienia się własne API frameworka — nie tylko wywołania OpenAI.

### Microsoft Agent Framework (MAF)

**Najpierw sprawdź wersję MAF** — migracja zależy od tego, czy używasz MAF 1.0.0+ czy wersji beta sprzed 1.0.0/rc.

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **korzysta już z Responses API** — migracja nie jest potrzebna. Jeśli baza kodu używa starszego `OpenAIChatCompletionClient` (który korzysta z `chat.completions.create`), zastąp go przez `OpenAIChatClient`.

| Przed | Po |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

Aby sprawdzić wersję: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF sprzed wersji 1.0.0 (beta/rc)

W MAF sprzed wersji 1.0.0 `OpenAIChatClient` korzystał z Chat Completions. Uaktualnij do `agent-framework-openai>=1.0.0` gdzie `OpenAIChatClient` domyślnie korzysta z Responses API.

Nie są potrzebne żadne inne zmiany — `Agent` oraz API narzędzi pozostają takie same.

### LangChain (`langchain-openai`)

Dodaj `use_responses_api=True` do `ChatOpenAI()`. Zaktualizuj też dostęp do odpowiedzi z `.content` na `.text`.

| Przed | Po |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

Pełne przykłady kodu przed/i po migracji znajdziesz w pliku [cheat-sheet.md](./references/cheat-sheet.md).

---

## Wskazówki dotyczące migracji frontendu

> **Responses API dotyczy warstwy serwerowej.** Migruj backend Python; kontrakt HTTP frontendu powinien pozostać bez zmian, chyba że backend jest tylko cienką warstwą pośredniczącą — w takim przypadku rozważ przyjęcie formatu żądań Responses, aby wyeliminować warstwę translacji. Jeśli frontend wywołuje OpenAI bezpośrednio przy użyciu klucza po stronie klienta, najpierw przenieś te wywołania do backendu.

### `@microsoft/ai-chat-protocol` wycofania

Pakiet `@microsoft/ai-chat-protocol` npm jest przestarzały i należy go zastąpić przez [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream). Jeśli napotkasz go we frontendzie:

1. Zastąp znacznik skryptu CDN:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. Usuń tworzenie obiektu `AIChatProtocolClient` instancji (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. Zastąp `client.getStreamedCompletion(messages)` bezpośrednim wywołaniem `fetch()` punktu końcowego przesyłania strumieniowego backendu.
4. Zastąp `for await (const response of result)` przez `for await (const chunk of readNDJSONStream(response.body))`.
5. Zaktualizuj dostęp do właściwości z `response.delta.content` / `response.error` na `chunk.delta.content` / `chunk.error`.

---

## Cele

- Wskaż wszystkie miejsca wywołań w Pythonie korzystające z Chat Completions lub starszego Completions w połączeniu z Azure OpenAI.
- Zaproponuj plan migracji i kolejność działań dla bazy kodu Python.
- Wprowadź bezpieczne, minimalne zmiany, aby przejść na Responses API.
- Zaktualizuj kod wywołujący tak, aby korzystał ze schematu wyjściowego Responses; nie dodawaj opakowań zapewniających zgodność wsteczną.
- Uruchom testy/i lintery; napraw proste problemy wprowadzone przez migrację.
- Przygotuj niewielkie, łatwe do przejrzenia zestawy zmian i przedstaw końcowe podsumowanie wraz z różnicami (nie zatwierdzaj zmian).

---

## Ograniczenia

- Modyfikuj wyłącznie pliki w obszarze roboczym Git. Nigdy nie zapisuj poza nim.
- Nie zachowuj obejść zapewniających zgodność wsteczną; migruj kod do nowego kształtu API.
- Nie pozostawiaj komentarzy/o przejściowym charakterze ani plików kopii zapasowych.
- Zachowaj semantykę przesyłania strumieniowego, jeśli była wcześniej używana; w przeciwnym razie użyj trybu bez przesyłania strumieniowego.
- Jeśli obowiązuje tryb zatwierdzania, przed uruchomieniem poleceń lub wywołań sieciowych poproś o zgodę.
- Nie uruchamiaj `git add`/`git commit`/`git push`; wprowadzaj wyłącznie zmiany w drzewie roboczym.

---

## Krok 0: migracja klienta Azure OpenAI (Warunek wstępny)

Jeśli baza kodu używa `AzureOpenAI` lub `AsyncAzureOpenAI` konstruktorów, najpierw przejdź na standardowe `OpenAI` / `AsyncOpenAI` konstruktory. Konstruktory specyficzne dla Azure są przestarzałe w `openai>=1.108.1`.

### Dlaczego ścieżka API v1?

Nowy punkt końcowy `/openai/v1` korzysta ze standardowego klienta `OpenAI()` zamiast `AzureOpenAI()`, nie wymaga parametru `api_version` i działa identycznie w OpenAI oraz Azure OpenAI. Ten sam kod klienta jest przyszłościowy — nie wymaga zarządzania wersjami.

### Kluczowe zmiany

| Przed | Po |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | Usuń całkowicie |

### Lista kontrolna czyszczenia

- Usuń `api_version` argument z tworzenia klienta.
- Usuń `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` zmienne środowiskowe z `.env`, ustawień aplikacji i plików Bicep/.
- Zmień nazwę `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` w `.env`, ustawieniach aplikacji, plikach Bicep/i plikach infrastruktury oraz testowych (zgodnie ze standardową konwencją Azure Identity SDK).
- Upewnij się, że `openai>=1.108.1` w `requirements.txt` lub `pyproject.toml`.

### Migracja zmiennych środowiskowych

| Stara zmienna środowiskowa | Działanie | Uwagi |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **Usuń** | Nie jest `api_version` potrzebne w przypadku punktu końcowego v1 |
| `AZURE_OPENAI_API_VERSION` | **Usuń** | Tak samo jak wyżej |
| `AZURE_OPENAI_CLIENT_ID` | **Zmień nazwę** → `AZURE_CLIENT_ID` | Standardowa konwencja Azure Identity SDK dla `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **Zachowaj** | Nadal potrzebne do `base_url` tworzenia |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **Zachowaj** | Używane jako parametr `model` w `responses.create` |
| `AZURE_OPENAI_API_KEY` | **Zachowaj** | Używane jako `api_key` do uwierzytelniania za pomocą klucza |

Przykłady kodu konfiguracji klienta (synchronicznego, asynchronicznego, EntraID, klucza API i wielu dzierżawców), zobacz [cheat-sheet.md](./references/cheat-sheet.md).

---

## Krok 1: wykrywanie miejsc wywołań starszego API

Uruchom skrypt [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) aby znaleźć wszystkie miejsca wywołań wymagające migracji:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

Możesz też wykonać te wyszukiwania ręcznie — każde dopasowanie wskazuje miejsce wymagające migracji:

```bash
# Legacy API calls (must rewrite)
rg "chat\.completions\.create"
rg "ChatCompletion\.create"
rg "Completion\.create"

# Deprecated Azure client constructors (must replace)
rg "AzureOpenAI\("
rg "AsyncAzureOpenAI\("

# Response shape access patterns (must update)
rg "choices\[0\]\.message\.content"
rg "choices\[0\]\.delta\.content"
rg "choices\[0\]\.message\.function_call"
rg "choices\[0\]\.message\.tool_calls"

# Tool definitions in old nested format (must flatten)
rg '"function":\s*{\s*"name"'
rg "pydantic_function_tool"

# Tool results in old format (must convert to function_call_output)
rg '"role":\s*"tool"'
rg '"tool_call_id"'

# Deprecated parameters (must remove or rename)
rg "response_format"
rg "max_tokens\b"        # rename to max_output_tokens
rg "['\"]seed['\"]"      # remove entirely

# Deprecated env vars (clean up)
rg "AZURE_OPENAI_API_VERSION|AZURE_OPENAI_VERSION"
rg "AZURE_OPENAI_CLIENT_ID"  # should be AZURE_CLIENT_ID

# GitHub Models endpoints (must remove — Responses API not supported)
rg "models\.github\.ai|models\.inference\.ai\.azure"

# Framework-level legacy patterns (must update)
rg "OpenAIChatCompletionClient"  # MAF 1.0.0+: replace with OpenAIChatClient
rg "ChatOpenAI\(" | grep -v "use_responses_api"  # LangChain: needs use_responses_api=True

# Test infrastructure (must update)
rg "ChatCompletionChunk|AsyncCompletions\.create" tests/
rg "_azure_ad_token_provider" tests/
rg "prompt_filter_results|content_filter_results" tests/
rg "choices\[0\]" tests/

# Content filter error body access (must update — structure changed)
rg 'innererror.*content_filter_result|error\.body\["innererror"\]'
rg "content_filter_result\[" # old singular form — now content_filter_results (plural) inside content_filters array

# Raw HTTP calls to Chat Completions endpoint (must update URL)
rg "/openai/deployments/.*/chat/completions"
rg "api-version="
```

### Heurystyki (wykrywanie i przepisywanie)

- **klient Chat Completions**: `client.chat.completions.create` → `client.responses.create(...)`.
- **konstruktory klienta Azure**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **Narzędzia**: przekształć definicje narzędzi wywoływanych funkcji z formatu zagnieżdżonego (`{"type": "function", "function": {"name": ...}}`) na płaski format Responses (`{"type": "function", "name": ...}`); użyj `tool_choice`; zwracaj wyniki narzędzi jako elementy `{"type": "function_call_output", "call_id": ..., "output": ...}` items (a nie `{"role": "tool", ...}`).
- **Pełne przejście narzędzi w obie strony**: gdy model zwraca wywołania funkcji, dołącz `response.output` elementy do konwersacji (nie ręczny `{"role": "assistant", "tool_calls": [...]}` słownik), a następnie dołącz `function_call_output` elementy dla każdego wyniku.
- **Przykłady narzędzi w few-shot**: jeśli konwersacja zawiera zakodowane na stałe przykłady wywołań narzędzi, przekonwertuj je na `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` elementy. Identyfikatory muszą zaczynać się od `fc_`.
- **`pydantic_function_tool()`**: ten pomocnik nadal generuje stary format zagnieżdżony i jest **niezgodny** z `responses.create()`. Zastąp go ręcznymi definicjami narzędzi lub opakowaniem spłaszczającym strukturę.
- **Wieloturowość**: zachowuj historię konwersacji w aplikacji; przekazuj poprzednie tury przez `input` elementy.
- **Formatowanie**: zastąp najwyższopoziomowe pole Chat Completions `response_format` polem `text.format` w Responses. Kanoniczna postać: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **Elementy zawartości**: zastąp Chat Completions `content[].type: "text"` przez Responses `content[].type: "input_text"` w turach użytkownika/i systemu.
- **Elementy zawartości obrazów**: zastąp Chat Completions `content[].type: "image_url"` przez Responses `content[].type: "input_image"`. Pole `image_url` zmienia się z zagnieżdżonego obiektu `{"url": "..."}` na płaski ciąg znaków. Zobacz ściągawkę z przykładami przed/i po.
- **Poziom rozumowania**: **przenieś tylko `reasoning` jeśli występuje już w oryginalnym kodzie**.
- **Obsługa błędów filtra treści**: zmieniła się struktura treści błędu. Chat Completions używało `error.body["innererror"]["content_filter_result"]` (liczby pojedynczej); interfejs Responses API używa `error.body["content_filters"][0]["content_filter_results"]` (liczby mnogiej, wewnątrz tablicy). Kod odwołujący się do `innererror` spowoduje błąd `KeyError`. Zmień go, aby korzystał z nowej ścieżki.
- **Bezpośrednie wywołania HTTP**: jeśli aplikacja bezpośrednio wywołuje interfejs REST API Azure OpenAI (za pomocą `requests`, `httpx`, itp.) używając `/openai/deployments/{name}/chat/completions?api-version=...`, przepisz na `/openai/v1/responses`. Treść żądania ulega zmianie: `messages` → `input`, dodaj `max_output_tokens` i `store: false`, usuń `api-version` parametr zapytania. Treść odpowiedzi ulega zmianie: `choices[0].message.content` → `output[0].content[0].text` (uwaga: `output_text` to wygodna właściwość SDK, która nie występuje w surowym JSON-ie REST).

---

## Krok 2: Zastosuj migrację

### Uwagi dotyczące migracji (Chat Completions → Responses)

- **Dlaczego warto migrować**: Responses to ujednolicone API do obsługi tekstu, narzędzi i przesyłania strumieniowego; Chat Completions to starszy interfejs. W przypadku GPT-5 Responses jest wymagane, aby uzyskać najlepszą wydajność.
- **HTTP**: Punkt końcowy Azure zmienia się z `/openai/deployments/{name}/chat/completions` na `/openai/v1/responses`.
- **Pola**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` pozostaje bez zmian.
- **Formatowanie**: `response_format` → `text.format` z odpowiednim obiektem.
- **Elementy zawartości**: Zastąp Chat Completions `content[].type: "text"` przez Responses `content[].type: "input_text"` w turach systemu/i użytkownika.
- **Elementy zawartości obrazów**: Zastąp Chat Completions `content[].type: "image_url"` przez Responses `content[].type: "input_image"`. Spłaszcz pole `image_url` z `{"image_url": {"url": "..."}}` do `{"image_url": "..."}` (zwykłego ciągu znaków — adresu URL HTTPS albo `data:image/...;base64,...` identyfikatora URI danych).

### Tabela mapowania parametrów

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (tablica elementów) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (obiekt) |
| `temperature` | `temperature` (bez zmian) |
| `stop` | `stop` (bez zmian) |
| `frequency_penalty` | `frequency_penalty` (bez zmian) |
| `presence_penalty` | `presence_penalty` (bez zmian) |
| `tools` / wywoływanie funkcji | `tools` (bez zmian) |
| `seed` | **Usuń** (nieobsługiwane) |
| `store` | `store` (ustaw na `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (płaski ciąg znaków) |

Pełne przykłady kodu przed/i po migracji znajdziesz w pliku [cheat-sheet.md](./references/cheat-sheet.md).

Informacje o migracji infrastruktury testowej (mocki, migawki, asercje), zobacz [test-migration.md](./references/test-migration.md).

Informacje o rozwiązywaniu problemów i pułapkach znajdziesz w pliku [troubleshooting.md](./references/troubleshooting.md).

---

## Przechowywanie danych i stan

- Ustaw `store: false` we wszystkich żądaniach Responses.
- Nie polegaj na identyfikatorach poprzednich wiadomości ani kontekście przechowywanym na serwerze; zarządzaj stanem po stronie klienta i ogranicz metadane do minimum.

---

## Kryteria akceptacji

### Kontrole na poziomie kodu (wszystkie muszą przejść)

- [ ] Brak dopasowań dla `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` w migrowanych plikach.
- [ ] Brak dopasowań dla `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — wszystkie konstruktory używają `OpenAI`/`AsyncOpenAI` z punktem końcowym v1.
- [ ] Brak dopasowań dla `rg "models\.github\.ai|models\.inference\.ai\.azure"` — usunięto ścieżki kodu GitHub Models.
- [ ] Brak dopasowań dla `rg "OpenAIChatCompletionClient"` — kod MAF 1.0.0+ używa `OpenAIChatClient` (które korzysta z Responses API). W wersjach starszych niż 1.0.0 zaktualizuj do `agent-framework-openai>=1.0.0`.
- [ ] Wszystkie `ChatOpenAI(...)` wywołania zawierają `use_responses_api=True`.
- [ ] Brak dopasowań dla `rg "choices\[0\]"` — wszystkie odwołania do odpowiedzi korzystają z `resp.output_text` lub schematu wyjściowego Responses.
- [ ] Brak `response_format` na najwyższym poziomie; wszystkie uporządkowane dane wyjściowe korzystają z `text={"format": {...}}`.
- [ ] `openai>=1.108.1` i `azure-identity` w `requirements.txt` lub `pyproject.toml`; zależności zainstalowano ponownie.
- [ ] `store=False` ustawione przy każdym `responses.create` wywołaniu.
- [ ] Brak `api_version` przy tworzeniu klienta; `AZURE_OPENAI_API_VERSION` usunięto z plików środowiskowych i infrastruktury.

### Kontrole infrastruktury testowej (wszystkie muszą przejść)

- [ ] Brak dopasowań dla `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] Brak dopasowań dla `rg "_azure_ad_token_provider" tests/` — zaktualizowano asercje, aby sprawdzały `isinstance(client, AsyncOpenAI)` lub `base_url`.
- [ ] Brak dopasowań dla `rg "prompt_filter_results|content_filter_results" tests/` — usunięto mocki filtrów specyficzne dla Azure.
- [ ] Mocki używają `kwargs.get("input")` zamiast `kwargs.get("messages")`.
- [ ] Migawki / złote pliki zaktualizowano do postaci przesyłania strumieniowego Responses (bez `choices[0]`, `function_call`, `logprobs`, itp.).
- [ ] `pytest` przechodzi bez błędów po wprowadzeniu wszystkich aktualizacji testów.

### Kontrole zachowania (zweryfikuj ręcznie lub za pomocą platformy testowej)

- [ ] **Podstawowe ukończenie**: niestreamowane `responses.create` zwraca niepustą `output_text`.
- [ ] **Zgodność strumieniowania**: jeśli oryginalny kod korzystał z przesyłania strumieniowego, zmigrowany kod przesyła strumieniowo i generuje `response.output_text.delta` zdarzenia z niepustymi fragmentami delta.
- [ ] **Ustrukturyzowane dane wyjściowe**: jeśli używasz `text.format` z `json_schema`, `json.loads(resp.output_text)` działa poprawnie i jest zgodne ze schematem.
- [ ] **Pętla wywołań narzędzi**: jeśli używane są narzędzia, model zgłasza wywołania narzędzi, aplikacja je wykonuje, a kolejne żądanie zwraca końcową `output_text` (brak nieskończonej pętli).
- [ ] **Zgodność asynchroniczna**: jeśli używano `AsyncAzureOpenAI` , `AsyncOpenAI` działa równoważnie z `await`.
- [ ] **Wskaźnik błędów**: brak nowych błędów 400/401/i 404 w porównaniu z poziomem bazowym sprzed migracji.

### Rezultaty

- Podsumowanie zawiera edytowane pliki, liczbę starszych miejsc wywołań przed/i po migracji oraz dalsze kroki.
- Zmiany są wyłącznie edycjami w katalogu roboczym (bez zatwierdzeń).

---

## Wymagania dotyczące wersji SDK

| Pakiet | Minimalna wersja |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | Najnowsza (dla uwierzytelniania EntraID) |

---

## Materiały referencyjne

- [Ściągawka — wszystkie fragmenty kodu](./references/cheat-sheet.md)
- [Migracja testów — mocki, migawki, asercje](./references/test-migration.md)
- [Rozwiązywanie problemów — błędy, tabela ryzyka, pułapki](./references/troubleshooting.md)
- [detect_legacy.py — automatyczny skaner](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Zestaw startowy Azure OpenAI](https://aka.ms/openai/start)
- [Dokumentacja Azure OpenAI Responses API](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Cykl życia wersji API Azure OpenAI](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [Dokumentacja referencyjna OpenAI Responses API](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->