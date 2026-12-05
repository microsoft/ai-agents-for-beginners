---
name: local-ai-agents
license: MIT
---
# Tworzenie lokalnych agentów AI za pomocą Foundry Local i Qwen

> Umiejętność towarzysząca do [Lekcji 17 – Tworzenie lokalnych agentów AI](../../../17-creating-local-ai-agents/README.md).
> Używaj jej, aby pomóc uczącemu się zbudować agenta, który rozumuje, wywołuje narzędzia i wyszukuje
> dokumentację całkowicie na własnym komputerze — bez inferencji w chmurze. Opieraj każdą
> rekomendację na treści lekcji i wykonalnym notatniku.

## Wyzwalacze

Aktywuj tę umiejętność, gdy uczeń chce:
- Uruchomić agenta **całkowicie na urządzeniu** z powodów prywatności, kosztów lub pracy offline.
- Serwować model lokalnie za pomocą **Foundry Local** i łączyć się przez zgodny z OpenAI punkt końcowy.
- Użyć modelu **Qwen do wywoływania funkcji**, aby obsługiwać niezawodne lokalne wywołania narzędzi.
- Dodać **lokalny RAG** (Chroma) lub **lokalny serwer MCP**.
- Zaprojektować **hybrydową** strategię trasowania lokalnego/chmury.

## Podstawowy model mentalny

SLM wymienia szerokość na prywatność, koszty i działanie offline. Zwycięska
strategia: **pozwól SLM-owi orkiestrację, a narzędziom wykonanie ciężkiej pracy.** Model
nie musi *znać* bazy kodu — musi wiedzieć, kiedy wywołać
`read_file` i `search_docs`. To gra na mocnych stronach SLM (ograniczone decyzje
jak wybór narzędzia) i unika jego słabości (szeroka wiedza, długie rozumowanie wieloetapowe).


## Dlaczego właśnie te elementy

- **Foundry Local** udostępnia **zgodny z OpenAI punkt końcowy HTTP**, więc kod agenta chmurowego przenosi się przez zmianę tylko `base_url` (i użycie lokalnego placeholdera klucza API). Automatycznie wybiera też najlepszą wersję (CPU/GPU/NPU) dla maszyny.
- Modele **Qwen** są trenowane do wywoływania funkcji i konsekwentnie generują poprawne wywołania narzędzi — to właśnie zmienia lokalny model *czatu* w lokalnego *agenta*.
- **Chroma** działa w procesie i przechowuje wektory na dysku, więc cały pipeline RAG (osadzanie → przechowywanie → wyszukiwanie → rozumowanie) pozostaje lokalny.
- **MCP** jest transportem, a nie usługą chmurową: serwer MCP może działać lokalnie przez `stdio`.

## Podstawy konfiguracji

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

Realistyczne minimum to ~8 GB RAM; GPU/NPU pomaga, ale nie jest wymagane.

## Kluczowe wzorce do odtworzenia

Wskaż uczniowi notatnik
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Narzędzia w piaskownicy**: każde narzędzie plikowe rozwiązuje ścieżki i odrzuca wszystko poza jednym katalogiem projektu — nawet lokalnie narzędzie działa z uprawnieniami użytkownika.
- **Pętla wywołań narzędzi**: rejestruj narzędzia w schemacie OpenAI tools, wykonuj lokalnie żądane narzędzia, podawaj wyniki z powrotem, powtarzaj aż do uzyskania ostatecznej odpowiedzi.
- **Lokalny RAG**: zapisuj dokumenty do kolekcji Chroma; `search_docs` zwraca top-k fragmentów.
- **Lokalny MCP**: łącz się z lokalnym serwerem przez `stdio`; ogranicz do katalogu projektu i weryfikuj wyniki.

## Hybrydowe trasowanie (lokalne jako jeden z modeli)

| Sytuacja | Gdzie działa |
|-----------|---------------|
| Dane wrażliwe / offline | Lokalny SLM |
| Proste, ograniczone zadanie | Lokalny SLM (tani, szybki) |
| Trudne wieloetapowe rozumowanie na danych niewrażliwych | Model w chmurze |
| Awaria chmury | Lokalny SLM (łagodne pogorszenie) |

To odzwierciedla pomysł trasowania modelu z Lekcji 16, z stacją roboczą jako jedną
z tras. Preferuj projekty, które przełączają się na lokalne, aby agent
pogarszał się w jakości, zamiast całkowicie zawieść.

## Zabezpieczenia dla asystenta

- Utrzymuj każdą operację plikową/narzędziową ograniczoną do katalogu projektu w piaskownicy.
- Nie wysyłaj kodu ani danych do chmury, gdy celem ucznia jest prywatność/offline — zachowaj cały pipeline lokalny.
- Ustal realistyczne oczekiwania co do jakości SLM; opieraj się na narzędziach i RAG zamiast na zapamiętanej wiedzy modelu.
- Zauważ, że Lekcja 17 **nie ma** punktu końcowego Foundry Responses, więc test dymny chmury nie ma zastosowania — weryfikuj działanie przez lokalne uruchomienie notatnika.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->