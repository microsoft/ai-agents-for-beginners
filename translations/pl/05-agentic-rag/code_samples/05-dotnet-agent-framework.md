# 🔍 Enterprise RAG z Microsoft Foundry (.NET)

## 📋 Cele nauki

Użyj Microsoft Agent Framework i wersjonowanego agenta Microsoft Foundry, aby odpowiedzieć na pytanie dotyczące ubezpieczenia podróżnego na podstawie dostarczonego `document.md`.

- Prześlij dokument i zaczekaj, aż zakończy się jego indeksowanie w magazynie wektorowym.
- Przypisz agentowi narzędzie File Search ograniczone do tego magazynu.
- Poproś o odpowiedź z cytatami. Zadaj niezwiązane pytanie, aby sprawdzić, czy agent zastosuje się do instrukcji odmowy.
- Po ćwiczeniu usuń przesłany plik, magazyn i wersję agenta.

## 🎯 Architektura Enterprise RAG

### Kluczowe komponenty dla przedsiębiorstw
- **Microsoft Foundry**: Zarządzana platforma AI dla przedsiębiorstw z zabezpieczeniami i mechanizmami zgodności
- **Wersjonowani agenci**: Deklaratywna definicja agenta Foundry wiąże narzędzie File Search z magazynem wektorowym używanym w tym uruchomieniu
- **Zarządzanie magazynem wektorowym**: Indeksowanie i pobieranie dokumentów na poziomie korporacyjnym
- **Integracja tożsamości**: Uwierzytelnianie Microsoft Entra ID i kontrola dostępu oparta na rolach

### Zalety .NET dla przedsiębiorstw
- **Bezpieczeństwo typów**: Walidacja operacji RAG i struktur danych podczas kompilacji
- **Wydajność asynchroniczna**: Nieblokujące przetwarzanie dokumentów i operacje wyszukiwania
- **Zarządzanie pamięcią**: Efektywne wykorzystanie zasobów w przypadku dużych zbiorów dokumentów
- **Wzorce integracji**: Natywna integracja z usługami Azure i wstrzykiwanie zależności

## 🏗️ Architektura techniczna

### Potok Enterprise RAG
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Kluczowe komponenty .NET
- **Azure.AI.Projects**: Utwórz wersjonowanego agenta i uzyskaj klientów dla plików, magazynu wektorowego i Responses w zakresie projektu.
- **Azure.Identity**: Użyj `AzureCliCredential` po `az login`.
- **Microsoft Agent Framework**: Dostosuj klienta Responses powiązanego z wersją do obiektu `AIAgent` i zadaj pytanie w obiekcie `AgentSession`.

## 🔧 Funkcje i zalety dla przedsiębiorstw

Sekcje dotyczące zabezpieczeń, skalowania i wdrażania opisują kwestie związane z rozszerzaniem tego przykładu, a nie mechanizmy zaimplementowane w demonstracji.

### Zabezpieczenia i zgodność
- **Integracja z Microsoft Entra ID**: Zarządzanie tożsamością i uwierzytelnianiem w przedsiębiorstwie
- **Dostęp oparty na rolach**: Szczegółowe uprawnienia do dostępu do dokumentów i wykonywania operacji
- **Ochrona danych**: Szyfrowanie w spoczynku i podczas przesyłania wrażliwych dokumentów
- **Rejestrowanie audytowe**: Kompleksowe śledzenie aktywności na potrzeby wymogów zgodności

### Wydajność i skalowalność
- **Pula połączeń**: Efektywne zarządzanie połączeniami z usługami Azure
- **Przetwarzanie asynchroniczne**: Nieblokujące operacje w scenariuszach o dużej przepustowości
- **Strategie buforowania**: Inteligentne buforowanie często używanych dokumentów
- **Równoważenie obciążenia**: Przetwarzanie rozproszone na potrzeby wdrożeń na dużą skalę

### Zarządzanie i monitorowanie
- **Kontrole kondycji**: Wbudowane monitorowanie komponentów systemu RAG
- **Wskaźniki wydajności**: Szczegółowe analizy jakości wyszukiwania i czasu odpowiedzi
- **Obsługa błędów**: Kompleksowe zarządzanie wyjątkami z zasadami ponawiania prób
- **Zarządzanie konfiguracją**: Ustawienia zależne od środowiska wraz z walidacją

## ⚙️ Wymagania wstępne i konfiguracja

Uruchom z `05-agentic-rag/code_samples` aby `document.md` zostało rozwiązane. Użyj jądra C# (.NET Interactive) na potrzeby notesu. Przypięte pakiety SDK oznaczają niektóre typy Responses i narzędzi jako eksperymentalne; w przykładach jawnie włączono te diagnostyki.

**Środowisko programistyczne:**
- .NET 10 SDK lub nowszy
- Visual Studio z obsługą .NET 10 lub VS Code z C# rozszerzenie
- Subskrypcja Azure z dostępem do Microsoft Foundry

**Wymagane pakiety NuGet:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Środowisko i uprawnienia:** Zaloguj się za pomocą `az login`. Twoja tożsamość musi mieć przypisaną rolę **Foundry User** w projekcie, aby tworzyć wersję agenta i korzystać z File Search. Postępuj zgodnie z instrukcjami [Konfiguracja kursu](../../00-course-setup/README.md) aby zweryfikować dostęp do projektu. Ustaw te zmienne powłoki lub umieść je w nieśledzonym pliku `.env`:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

Wdrożenie musi obsługiwać Responses i File Search. Aplikacja przesyła tylko dostarczony `document.md`, czeka na indeksowanie, a następnie wysyła zapytanie do utworzonej przez siebie wersji. Próbuje usunąć tę wersję, magazyn wektorowy i przesłany plik w `finally`. Jeśli uruchomienie zostanie przerwane, sprawdź, czy w projekcie nie pozostały żadne zasoby.

## 📊 Wzorce Enterprise RAG

### Wzorce zarządzania dokumentami
- **Przesyłanie zbiorcze**: Efektywne przetwarzanie dużych zbiorów dokumentów
- **Aktualizacje przyrostowe**: Dodawanie i modyfikowanie dokumentów w czasie rzeczywistym
- **Kontrola wersji**: Wersjonowanie dokumentów i śledzenie zmian
- **Zarządzanie metadanymi**: Rozbudowane atrybuty i taksonomia dokumentów

### Wzorce wyszukiwania i pobierania
- **Wyszukiwanie hybrydowe**: Łączenie wyszukiwania semantycznego i słów kluczowych w celu uzyskania optymalnych wyników
- **Wyszukiwanie fasetowe**: Filtrowanie i kategoryzowanie według wielu wymiarów
- **Dostrajanie trafności**: Niestandardowe algorytmy oceniania dostosowane do potrzeb danej dziedziny
- **Ranking wyników**: Zaawansowane porządkowanie wyników z uwzględnieniem logiki biznesowej

### Wzorce zabezpieczeń
- **Zabezpieczenia na poziomie dokumentu**: Szczegółowa kontrola dostępu do poszczególnych dokumentów
- **Klasyfikacja danych**: Automatyczne etykietowanie i ochrona danych wrażliwych
- **Ścieżki audytu**: Kompleksowe rejestrowanie wszystkich operacji RAG
- **Ochrona prywatności**: Możliwości wykrywania i redagowania danych osobowych

## 🔒 Funkcje zabezpieczeń dla przedsiębiorstw

### Uwierzytelnianie i autoryzacja
`AIProjectClient` korzysta z tożsamości Azure CLI. O tym, kto może tworzyć agentów i odczytywać przesłane pliki, decydują przypisania ról w projekcie, a nie instrukcje w monicie.

### Ochrona danych
- **Szyfrowanie**: Szyfrowanie dokumentów i indeksów wyszukiwania od początku do końca
- **Kontrola dostępu**: Integracja z Microsoft Entra ID w celu zarządzania uprawnieniami użytkowników i grup
- **Lokalizacja danych**: Kontrola geograficznej lokalizacji danych na potrzeby zgodności
- **Tworzenie kopii zapasowych i odzyskiwanie**: Automatyczne tworzenie kopii zapasowych i odzyskiwanie po awarii

## 📈 Optymalizacja wydajności

### Wzorce przetwarzania asynchronicznego
```csharp
// Efficient async document processing
await foreach (var document in documentStream.AsAsyncEnumerable())
{
    await ProcessDocumentAsync(document, cancellationToken);
}
```

### Zarządzanie pamięcią
- **Przetwarzanie strumieniowe**: Obsługuj duże dokumenty bez problemów z pamięcią
- **Pula zasobów**: Efektywne ponowne wykorzystywanie kosztownych zasobów
- **Odzyskiwanie pamięci**: Zoptymalizowane wzorce alokacji pamięci
- **Zarządzanie połączeniami**: Prawidłowe zarządzanie cyklem życia połączeń z usługami Azure

### Strategie buforowania
- **Buforowanie zapytań**: Buforuj często wykonywane wyszukiwania
- **Buforowanie dokumentów**: Buforowanie w pamięci często używanych dokumentów
- **Buforowanie indeksu**: Zoptymalizowane buforowanie indeksu wektorowego
- **Buforowanie wyników**: Inteligentne buforowanie wygenerowanych odpowiedzi

## 📊 Przykłady zastosowań w przedsiębiorstwach

### Zarządzanie wiedzą
- **Wewnętrzna wiki firmy**: Inteligentne wyszukiwanie w firmowych bazach wiedzy
- **Zasady i procedury**: Automatyczne wskazówki dotyczące zgodności i procedur
- **Materiały szkoleniowe**: Inteligentne wsparcie w zakresie nauki i rozwoju
- **Bazy danych badawczych**: Systemy analizy publikacji akademickich i naukowych

### Obsługa klienta
- **Baza wiedzy pomocy technicznej**: Automatyczne odpowiedzi dla klientów
- **Dokumentacja produktów**: Inteligentne wyszukiwanie informacji o produktach
- **Przewodniki rozwiązywania problemów**: Kontekstowa pomoc w rozwiązywaniu problemów
- **Systemy FAQ**: Dynamiczne generowanie FAQ na podstawie zbiorów dokumentów

### Zgodność z przepisami
- **Analiza dokumentów prawnych**: Inteligentna analiza umów i dokumentów prawnych
- **Monitorowanie zgodności**: Automatyczna weryfikacja zgodności z przepisami
- **Ocena ryzyka**: Analiza i raportowanie ryzyka na podstawie dokumentów
- **Wsparcie audytu**: Inteligentne wyszukiwanie dokumentów na potrzeby audytów

## 🚀 Wdrożenie produkcyjne

### Monitorowanie i obserwowalność
- **Application Insights**: Szczegółowa telemetria i monitorowanie wydajności
- **Niestandardowe wskaźniki**: Śledzenie i alerty dotyczące wskaźników KPI specyficznych dla firmy
- **Śledzenie rozproszone**: Śledzenie żądań od początku do końca w różnych usługach
- **Pulpity kondycji**: Wizualizacja kondycji i wydajności systemu w czasie rzeczywistym

### Skalowalność i niezawodność
- **Automatyczne skalowanie**: Automatyczne skalowanie na podstawie obciążenia i wskaźników wydajności
- **Wysoka dostępność**: Wdrożenie wieloregionowe z możliwością przełączania awaryjnego
- **Testowanie obciążeniowe**: Walidacja wydajności w warunkach obciążenia typowego dla przedsiębiorstwa
- **Odzyskiwanie po awarii**: Automatyczne procedury tworzenia kopii zapasowych i odzyskiwania

Gotowi na tworzenie systemów RAG klasy korporacyjnej, które obsługują wrażliwe dokumenty na dużą skalę? Zaprojektujmy inteligentne systemy wiedzy dla przedsiębiorstw! 🏢📖✨

## Implementacja kodu

[Wersja dla notesu](./05-dotnet-agent-framework.ipynb) · [Aplikacja oparta na plikach](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

Aby uruchomić przykład:

```bash
# Make the script executable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Run the .NET Single File App
./05-dotnet-agent-framework.cs
```

Możesz też użyć `dotnet run` bezpośrednio:

```bash
dotnet run 05-dotnet-agent-framework.cs
```

Kod demonstruje:

1. **Instalacja pakietów**: Instalowanie wymaganych pakietów NuGet dla Azure AI Agents
2. **Konfiguracja środowiska**: Wczytywanie ustawień punktu końcowego i modelu Microsoft Foundry
3. **Przesyłanie dokumentu**: Przesyłanie dokumentu do przetwarzania RAG
4. **Tworzenie magazynu wektorowego**: Tworzenie magazynu wektorowego na potrzeby wyszukiwania semantycznego
5. **Konfiguracja agenta**: Konfigurowanie agenta AI z funkcjami wyszukiwania plików
6. **Wykonywanie zapytań**: Wykonywanie zapytań dotyczących przesłanego dokumentu

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->