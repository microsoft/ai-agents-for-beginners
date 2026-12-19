# Rozwiązywanie problemów, tabela ryzyka i pułapki

## Rozwiązywanie problemów z błędami 400

| Błąd | Rozwiązanie |
|-------|-----|
| `missing_required_parameter: tools[0].name` | Definicja narzędzia używa starego, zagnieżdżonego formatu Chat Completions | Spłaszcz z `{"type": "function", "function": {"name": ...}}` do `{"type": "function", "name": ..., "parameters": ...}` — nazwa, opis i parametry powinny znajdować się na najwyższym poziomie |
| `unknown_parameter: input[N].tool_calls` | Wyniki narzędzi w kolejnych turach używają starego formatu Chat Completions | Zastąp `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` przez `response.output` elementy + `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` brakuje tool `required` tablica | Gdy `strict: true`, wszystkie właściwości muszą być wymienione w `required` i `additionalProperties: false` muszą być ustawione |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` brakuje tool `additionalProperties: false` | Dodaj `"additionalProperties": false` do obiektu parameters |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | Przykład few-shot function_call ID ma nieprawidłowy prefiks | Identyfikatory wywołań funkcji muszą zaczynać się od `fc_` (np. `fc_example1`), a nie od `call_` |
| `missing_required_parameter: text.format.name` | Dodaj `"name"` klucz do słownika format (np. `"name": "Output"`) |
| `invalid_type: text.format` | Upewnij się, że `text.format` jest słownikiem z kluczami `type`, `name`, `strict`, `schema` — a nie ciągiem znaków |
| `invalid input content type` | Użyj `input_text`/`output_text` typów zawartości zamiast Chat `text` |
| `invalid input content type` (obraz) | Zawartość obrazu nadal używa `"type": "image_url"` | Zmień na `"type": "input_image"` |
| `Expected object, got string` w `image_url` | `image_url` nadal jest zagnieżdżonym obiektem `{"url": "..."}` | Spłaszcz do zwykłego ciągu znaków: `"image_url": "https://..."` lub `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` dla `max_output_tokens` | Minimum to **16** w Azure OpenAI. Do testów użyj co najmniej 50, a w środowisku produkcyjnym co najmniej 1000. |
| `429 Too Many Requests` podczas przesyłania strumieniowego | Ograniczenie szybkości żądań. Owiń przesyłanie strumieniowe w `try/except`, wysyłaj JSON z błędem do frontendu i zaimplementuj ponawianie z opóźnieniem/ponów próbę. |
| `KeyError: 'innererror'` przy błędzie filtra zawartości | Struktura treści błędu filtra zawartości uległa zmianie w Responses API | Chat Completions używało `error.body["innererror"]["content_filter_result"]`; Responses API używa `error.body["content_filters"][0]["content_filter_results"]` (liczby mnogiej, wewnątrz tablicy). Zaktualizuj cały kod `innererror` dostępu. |

---

## Tabela ryzyka migracji

| Objaw | Prawdopodobny błąd | Rozwiązanie |
|---------|---------------|-----|
| Pusty `output_text` / ucięta odpowiedź | `max_output_tokens` za mała wartość dla modeli rozumujących | Ustaw `max_output_tokens=1000` lub więcej — tokeny rozumowania wliczają się do limitu |
| `400 invalid_type: text.format` | Przekazano `response_format` ciąg znaków zamiast `text.format` słownika | Użyj `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` w `/openai/v1/responses` | Nieprawidłowy `base_url` — brakuje końcówki `/openai/v1/` sufiksu | Upewnij się, że `base_url=f"{endpoint}/openai/v1/"` (z końcowym ukośnikiem) |
| `401 Unauthorized` po przełączeniu na `OpenAI()` | `api_key` nie ustawiono lub dostawca tokenu nie został prawidłowo przekazany | W przypadku EntraID: `api_key=token_provider` (wywoływalny obiekt). W przypadku klucza API: `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| Model zwraca `deployment not found` | `model` parametr nie odpowiada nazwie wdrożenia w Azure | Użyj `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — to nazwa wdrożenia, a nie modelu |
| `json.loads(resp.output_text)` zgłasza wyjątek `JSONDecodeError` | Schemat nie jest egzekwowany lub model nie obsługuje ścisłego JSON | Upewnij się, że `"strict": True` w schemacie jest obecny, i sprawdź, czy model obsługuje ustrukturyzowane dane wyjściowe |
| Strumieniowanie nie zwraca żadnych `delta` zdarzeń | Sprawdzany jest nieprawidłowy typ zdarzenia | Filtruj według `event.type == "response.output_text.delta"`, a nie według `chat.completion.chunk` |
| `400` błąd dotyczący danych wejściowych obrazu po migracji | Typ zawartości obrazu nie został zaktualizowany | Zmień `"type": "image_url"` → `"type": "input_image"` i spłaszcz `"image_url": {"url": "..."}` → `"image_url": "..."` (zwykły ciąg znaków) |
| Nieskończona pętla wywołań narzędzi | Brak wyniku narzędzia w kolejnym żądaniu `input` | Po wykonaniu narzędzia dołącz element `{"type": "function_call_output", "call_id": ..., "output": ...}` do `input` w następnym żądaniu |
| `temperature` błąd w przypadku GPT-5 lub serii o | Jawna wartość `temperature` inna niż 1 | Usuń `temperature` lub ustaw na `1` dla modeli GPT-5 i serii o (o1, o3-mini, o3, o4-mini) |
| `top_p` błąd w przypadku serii o | `top_p` nieobsługiwane | Usuń `top_p` w przypadku modeli z serii o |
| `max_completion_tokens` nierozpoznany | Użyto parametru specyficznego dla Azure | Zastąp `max_completion_tokens` przez `max_output_tokens`. Dla serii o ustaw wartość 4096 lub większą (tokeny rozumowania wliczają się do limitu). |
| Pusty/ucięte dane wyjściowe z serii o | `max_output_tokens` zbyt mała | Modele z serii o używają wewnętrznie tokenów rozumowania. Ustaw `max_output_tokens=4096` lub więcej — nie 500–1000. |
| `400 integer_below_min_value` dla `max_output_tokens` | Wartość mniejsza niż 16 | Azure OpenAI wymaga wartości co najmniej `max_output_tokens >= 16`. Do testów kontrolnych użyj co najmniej 50, a w środowisku produkcyjnym co najmniej 1000. |
| `429 Too Many Requests` w trakcie strumieniowania | Ograniczenie szybkości żądań przez Azure OpenAI | Strumień zostaje przerwany bez ostrzeżenia, jeśli nie obsłużysz błędów. Zawsze owiń `async for event in await coroutine:` w `try/except` i wysyłaj `{"error": str(e)}` do frontendu. |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | Nieprawidłowy dzierżawca lub brak zalogowania | Przekaż `tenant_id=os.getenv("AZURE_TENANT_ID")` jawnie. Uruchom `azd auth login --tenant <tenant-id>` lokalnie. |
| `404 Not Found` korzystanie z GitHub Models (`models.github.ai`) | GitHub Models nie obsługuje Responses API | Całkowicie usuń ścieżkę kodu GitHub Models. Użyj Azure OpenAI, OpenAI lub zgodnego lokalnego punktu końcowego (np. Ollama z obsługą Responses). |
| MAF `OpenAIChatCompletionClient` nadal używa Chat Completions | Używany jest starszy klient MAF w wersji 1.0.0+ | W MAF 1.0.0+ `OpenAIChatClient` domyślnie używa Responses API. Zastąp `OpenAIChatCompletionClient` przez `OpenAIChatClient`. W przypadku wersji wcześniejszej niż 1.0.0 zaktualizuj do `agent-framework-openai>=1.0.0`. |
| Agent LangChain zwraca pusty wynik lub nie działa przy wywołaniach narzędzi | `ChatOpenAI` nie używa Responses API | Dodaj `use_responses_api=True` do `ChatOpenAI(...)`. Zmień także `.content` → `.text` w komunikatach odpowiedzi. |
| `KeyError: 'innererror'` w procedurze obsługi błędów filtra zawartości | Struktura treści błędu uległa zmianie w Responses API | Zaktualizuj `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`. Nie ma już opakowania `innererror` ; szczegóły filtra zawartości znajdują się teraz w tablicy najwyższego poziomu `content_filters` z `content_filter_results` (liczbą mnogą) w każdym elemencie. |
| Bezpośrednie wywołanie HTTP do `/openai/deployments/.../chat/completions` zwraca 404 | Stary punkt końcowy REST Chat Completions | Zmień adres URL na `/openai/v1/responses`. Zmień treść żądania: `messages` → `input`, dodaj `max_output_tokens` + `store: false`, usuń `api-version` parametr zapytania. Zmień sposób analizowania odpowiedzi: `choices[0].message.content` → `output[0].content[0].text` (uwaga: `output_text` to właściwość pomocnicza SDK, której nie ma w surowym JSON REST). |

---

## Pułapki

1. Jeśli wcześniej używano Chat Completions do przechowywania stanu konwersacji, zarządzaj tym stanem samodzielnie za pomocą Responses.
2. Wybieraj `max_output_tokens` zamiast starszego `max_tokens`.
3. Podczas migracji do `gpt-5`, upewnij się, że `temperature` nie jest określony lub ma wartość `1`.
4. Zastąp Chat `content[].type: "text"` przez Responses `content[].type: "input_text"` dla danych wejściowych użytkownika/i systemowych.
5. W przypadku `text.format`podaj prawidłowy słownik (np. `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`), a nie zwykły ciąg znaków.
6. Parametr `seed` nie jest obsługiwany w Responses; usuń go z żądań.
7. **Rozumowanie**: Uwzględniaj `reasoning` tylko wtedy, gdy oryginalny kod już go używał. Nie dodawaj `reasoning` do wywołań API, które go nie zawierały — wiele modeli nierozumujących nie obsługuje tego parametru.
8. **`max_output_tokens` ustawianie limitu**: W przypadku modeli rozumujących (GPT-5-mini, GPT-5, seria o)użyj wartości `max_output_tokens=4096` lub większej — nie 50–1000. Model wewnętrznie wykorzystuje tokeny rozumowania przed wygenerowaniem widocznego wyniku; zbyt niskie limity powodują ucięte lub puste odpowiedzi.
9. **Seria o `max_completion_tokens`**: Jeśli w oryginalnym kodzie użyto `max_completion_tokens` (parametru specyficznego dla Azure w przypadku serii o), zastąp go przez `max_output_tokens`. Responses API nie akceptuje `max_completion_tokens`.
10. **Seria o `reasoning_effort`**: Jeśli oryginalny kod używa `reasoning_effort` (wartości low/wartości medium/wartości high), przenieś ją do `reasoning={"effort": "<value>"}` w wywołaniu Responses API.
11. **Opóźnienie strumieniowania w serii o**: Modele z serii o wykonują wewnętrzne rozumowanie przed wygenerowaniem wyniku. Podczas strumieniowania należy oczekiwać dłuższego opóźnienia przed pierwszym `response.output_text.delta` zdarzeniem. To normalne — model prowadzi rozumowanie, a nie zawiesił się.
9. **`_azure_ad_token_provider` już nie istnieje**: `AsyncOpenAI` / `OpenAI` nie mają atrybutu `_azure_ad_token_provider` . Testy lub kod odwołujące się do tego atrybutu zakończą się błędem `AttributeError`. Dostawca tokenu jest przekazywany jako `api_key` i nie można go sprawdzić w obiekcie klienta.
10. **Migawki / pliki wzorcowe**: Jeśli zestaw testów korzysta z testowania migawek, **wszystkie** pliki migawek zawierające kształty strumieniowania Chat Completions (`choices[0]`, `content_filter_results`, `function_call`, itp.) należy zaktualizować do nowego formatu Responses. Łatwo to przeoczyć, co powoduje błędy asercji migawek.
11. **Ścieżka monkeypatcha atrap**: Cel monkeypatcha zmienia się z `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (lub `Responses.create` w przypadku wywołań synchronicznych). Użycie starej ścieżki nie wywołuje żadnego efektu — atrapa nie przechwytuje wywołania, a testy łączą się z prawdziwym API lub kończą się niepowodzeniem.
12. **`input` nie `messages`**: Funkcje atrapy muszą odczytywać `kwargs.get("input")` a nie `kwargs.get("messages")`. Responses API używa `input` do przechowywania historii konwersacji.
13. **Nazewnictwo zmiennych środowiskowych**: Azure Identity SDK używa `AZURE_CLIENT_ID` (a nie `AZURE_OPENAI_CLIENT_ID`) dla `ManagedIdentityCredential(client_id=...)`. Zmień nazwę w testach, `.env` plikach, ustawieniach aplikacji i konfiguracji Bicep/infrastruktury.
14. **`max_output_tokens` minimalna wartość to 16**: Azure OpenAI odrzuca wartości poniżej 16, zwracając `400 integer_below_min_value`. Do testów kontrolnych używaj wartości `50` , a w środowisku produkcyjnym `1000`lub większej. Stary `max_tokens` nie miał takiego minimum.
15. **`tenant_id` w przypadku `AzureDeveloperCliCredential`**: Gdy zasób Azure OpenAI znajduje się w innej dzierżawie, **musisz** przekazać `tenant_id` jawnie — `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`. Bez tego poświadczenie po cichu użyje nieprawidłowej dzierżawy i zwróci `401`.
16. **Limity szybkości żądań działają inaczej podczas strumieniowania**: W Chat Completions błąd 429 zwykle uniemożliwiał rozpoczęcie strumieniowania. W przypadku strumieniowania Responses API błąd 429 może wystąpić **w trakcie strumieniowania** — iterator asynchroniczny zgłasza wyjątek. Zawsze owijaj pętlę strumieniowania w `try/except` i wysyłaj wiersz JSON z błędem, aby frontend mógł go prawidłowo obsłużyć.
17. **Obsługa błędów strumieniowania jest niezbędna w aplikacjach internetowych**: Wzorzec `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` ma kluczowe znaczenie. Bez niego strumień SSE/lub JSONL zostaje przerwany bez ostrzeżenia przy każdym błędzie po stronie serwera, a frontend zawiesza się.
18. **Definicje narzędzi muszą mieć płaski format**: Responses API oczekuje `{"type": "function", "name": ..., "parameters": ...}` — a nie zagnieżdżonego formatu Chat Completions `{"type": "function", "function": {"name": ..., "parameters": ...}}`. To najczęstszy błąd migracji w kodzie wywołującym funkcje.
19. **`pydantic_function_tool()` jest niezgodny**: Pomocnicza funkcja `openai.pydantic_function_tool()` nadal generuje stary, zagnieżdżony format. Nie używaj jej z `responses.create()`. Zdefiniuj schematy narzędzi ręcznie lub spłaszcz wynik.
20. **Wyniki narzędzi używają `function_call_output`a nie `role: tool`**: Po wykonaniu narzędzia dołącz `{"type": "function_call_output", "call_id": ..., "output": ...}` a nie `{"role": "tool", "tool_call_id": ..., "content": ...}`W przypadku żądania narzędzia przez asystenta użyj `messages.extend(response.output)` a nie ręcznego `{"role": "assistant", "tool_calls": [...]}` słownika
21. **`strict: true` wymaga `required` + `additionalProperties: false`**: Używając `strict: true` każda właściwość musi być wymieniona w tablicy `required` a `additionalProperties` musi mieć wartość `false`. Brak któregokolwiek z tych elementów powoduje błąd 400.
22. **Identyfikatory wywołań funkcji mają określone prefiksy**: Podając przykładowe `function_call` elementy w `input`, pole `id` musi zaczynać się od `fc_` a pole `call_id` musi zaczynać się od `call_` ((np. `"id": "fc_example1", "call_id": "call_example1"`)). Użycie prefiksu `call_` dla `id` jest odrzucane.
23. **GitHub Models nie obsługuje API Responses**: Jeśli aplikacja zawiera ścieżkę kodu GitHub Models (`base_url` wskazującą na `models.github.ai` lub `models.inference.ai.azure.com`), usuń ją całkowicie. Nie ma ścieżki migracji — przejdź na Azure OpenAI, OpenAI lub zgodny lokalny endpoint.
24. **Struktura treści błędu filtra treści uległa zmianie**: Błędy Chat Completions używały formy `error.body["innererror"]["content_filter_result"]` (pojedynczej). Błędy API Responses używają formy `error.body["content_filters"][0]["content_filter_results"]` (mnogiej, wewnątrz tablicy). Klucz `innererror` już nie istnieje. Kod, który bezpośrednio uzyskuje dostęp do `innererror` spowoduje wyjątek `KeyError` w czasie wykonywania — łatwo to przeoczyć podczas migracji, ponieważ ujawnia się tylko wtedy, gdy filtr treści faktycznie zadziała. Podczas migracji zawsze wyszukuj `innererror` .
25. **Bezpośrednie wywołania HTTP wymagają zmiany adresu URL i treści żądania**: Aplikacje bezpośrednio wywołujące interfejs REST Azure OpenAI (za pośrednictwem `requests`, `httpx`, `aiohttp`) z użyciem `/openai/deployments/{name}/chat/completions?api-version=...` muszą przejść na `/openai/v1/responses`Treść żądania używa `input` zamiast `messages`wymaga `max_output_tokens` i `store`, a parametr `api-version` zapytania jest pomijany. Tekst treści odpowiedzi znajduje się w `output[0].content[0].text` — **a nie w** `output_text`, która jest właściwością udostępnianą dla wygody przez SDK i nie występuje w surowym JSON-ie REST.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->