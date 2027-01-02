---
name: local-ai-agents
license: MIT
---
# Tworzenie lokalnych agentów AI za pomocą Foundry Local i Qwen

> Materiał uzupełniający do [Lekcji 17 – Tworzenie lokalnych agentów AI](../../../17-creating-local-ai-agents/README.md).
> Wykorzystaj go, aby pomóc uczniowi zbudować agenta, który rozumuje, wywołuje narzędzia i przeszukuje
> dokumentację całkowicie na własnym komputerze — bez wnioskowania w chmurze. Każde
> zalecenie uzasadnij treścią lekcji i działającym notatnikiem.

## Kiedy używać

Uaktywnij tę umiejętność, gdy uczeń chce:
- Uruchamiać agenta **w całości na urządzeniu** ze względu na prywatność, koszty lub możliwość pracy offline.
- Udostępniać model lokalnie za pomocą **Foundry Local** i łączyć się przez punkt końcowy zgodny z OpenAI.
- Używać modelu **Qwen z obsługą wywoływania funkcji** do niezawodnego wywoływania lokalnych narzędzi.
- Dodawać **lokalne RAG** (Chroma) lub **lokalny serwer MCP**.
- Projektować **hybrydową** lokalną/strategię kierowania żądań do chmury.

## Podstawowy model myślowy

SLM poświęca wszechstronność na rzecz prywatności, niższych kosztów i działania offline. Najlepsza
strategia: **niech SLM koordynuje pracę, a ciężką pracę wykonują narzędzia.** Model
nie musi *znać* bazy kodu — musi wiedzieć, kiedy wywoływać
`read_file` oraz `search_docs`. To wykorzystuje mocną stronę SLM (ograniczone decyzje
takie jak wybór narzędzia) i pozwala uniknąć jego słabości (czyli szerokiej wiedzy i długiego, wieloetapowego
rozumowania).

## Dlaczego właśnie te elementy

- **Foundry Local** udostępnia **punkt końcowy HTTP zgodny z OpenAI**, dzięki czemu kod agenta chmurowego można przenieść, zmieniając jedynie `base_url` (i używając lokalnego zastępczego klucza API). Automatycznie wybiera też najlepszą wersję (CPU/GPU/NPU) dla danego komputera.
- **Qwen** modele są trenowane pod kątem wywoływania funkcji i konsekwentnie generują poprawnie sformatowane wywołania narzędzi — właśnie to zmienia lokalny model *konwersacyjny* w lokalnego *agenta*.
- **Chroma** działa w tym samym procesie i przechowuje wektory na dysku, więc cały potok RAG (osadzanie → przechowywanie → pobieranie → rozumowanie) pozostaje lokalny.
- **MCP** to protokół komunikacyjny, a nie usługa chmurowa: serwer MCP może działać lokalnie przez `stdio`.

## Niezbędne elementy konfiguracji

```bash
foundry model run qwen2.5-7b
foundry service status
```

```python
from foundry_local_sdk import Configuration, FoundryLocalManager  # foundry-local-sdk 2.x
from openai import OpenAI

FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen2.5-7b")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=manager.urls[0].rstrip("/") + "/v1", api_key="not-required")  # local placeholder
```

~8 GB pamięci RAM to realistyczne minimum; karta/GPU lub NPU pomaga, ale nie jest wymagana.

## Kluczowe wzorce do odtworzenia

Wskaż uczniowi notatnik
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Narzędzia w piaskownicy**: każde narzędzie do obsługi plików rozwiązuje ścieżki i odrzuca wszystkie, które prowadzą poza jeden katalog główny projektu — nawet lokalnie narzędzie działa z uprawnieniami użytkownika.
- **Pętla wywoływania narzędzi**: zarejestruj narzędzia za pomocą schematu tools OpenAI, wykonuj żądane narzędzia lokalnie, przekazuj wyniki z powrotem i powtarzaj, aż do uzyskania końcowej odpowiedzi.
- **Lokalne RAG**: dodawaj dokumenty do kolekcji Chroma; `search_docs` zwraca fragmenty o najwyższym wyniku.
- **Lokalne MCP**: łącz się z lokalnym serwerem przez `stdio`; ogranicz jego zakres do katalogu projektu i sprawdzaj jego wyniki.

## Kierowanie hybrydowe (lokalny jako jeden z modeli)

| Sytuacja | Gdzie działa |
|-----------|---------------|
| Dane wrażliwe / offline | Lokalny SLM |
| Proste, ściśle określone zadanie | Lokalny SLM (tani i szybki) |
| Trudne, wieloetapowe rozumowanie na niewrażliwych danych | Model chmurowy |
| Awaria chmury | Lokalny SLM (łagodne pogorszenie jakości działania) |

To odzwierciedla koncepcję kierowania żądań do modeli z Lekcji 16, przy czym jednym
z możliwych kierunków jest komputer użytkownika. Preferuj rozwiązania, które przełączają się na tryb lokalny, aby agent działał gorzej pod względem
jakości, zamiast całkowicie przestawać działać.

## Zabezpieczenia dla asystenta

- Każdą operację/narzędzia do obsługi plików ogranicz do katalogu projektu objętego piaskownicą.
- Nie wysyłaj kodu ani danych do chmury, jeśli deklarowanym celem ucznia jest prywatność/lub praca offline — cały potok ma działać lokalnie.
- Realistycznie przedstawiaj jakość SLM; zamiast polegać na zapamiętanej wiedzy modelu, wykorzystuj narzędzia i RAG.
- Zauważ, że Lekcja 17 nie ma **punktu końcowego** Foundry Responses, więc działanie testujące połączenie z chmurą nie ma zastosowania — weryfikuj działanie, uruchamiając notatnik lokalnie.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->