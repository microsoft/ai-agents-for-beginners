# 🔍 Enterprise RAG z Microsoft Foundry (.NET)

## 📋 Cele nauki

Użyj Microsoft Agent Framework i wersjonowanego agenta Microsoft Foundry, aby odpowiedzieć na pytanie dotyczące ubezpieczenia podróżnego na podstawie dostarczonego `document.md`.

- Prześlij dokument i poczekaj, aż zakończy się jego indeksowanie w magazynie wektorowym.
- Udostępnij agentowi narzędzie File Search ograniczone do tego magazynu.
- Poproś o odpowiedź z cytatami. Zadaj niezwiązane pytanie, aby sprawdzić, czy agent zastosuje się do instrukcji odmowy.
- Po ćwiczeniu usuń przesłany plik, magazyn i wersję agenta.

## 🎯 Architektura korporacyjnego RAG

### Kluczowe komponenty korporacyjne
- **Microsoft Foundry**: Zarządzana korporacyjna platforma AI z zabezpieczeniami i mechanizmami zgodności
- **Wersjonowani agenci**: Deklaratywna definicja agenta Foundry wiąże File Search z magazynem wektorowym utworzonym na potrzeby tego uruchomienia
- **Zarządzanie magazynem wektorowym**: Indeksowanie i pobieranie dokumentów klasy korporacyjnej
- **Integracja tożsamości**: Uwierzytelnianie za pomocą Microsoft Entra ID i kontrola dostępu oparta na rolach

### Korzyści korporacyjne platformy .NET
- **Bezpieczeństwo typów**: Walidacja operacji RAG i struktur danych w czasie kompilacji
- **Wydajność asynchroniczna**: Nieblokujące przetwarzanie dokumentów i operacje wyszukiwania
- **Zarządzanie pamięcią**: Efektywne wykorzystanie zasobów w przypadku dużych zbiorów dokumentów
- **Wzorce integracji**: Natywna integracja z usługami Azure za pomocą wstrzykiwania zależności

## 🏗️ Architektura techniczna

### Korporacyjny potok RAG
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Kluczowe komponenty .NET
- **Azure.AI.Projects**: Utwórz wersjonowanego agenta i pobierz klienty plików, magazynu wektorowego oraz Responses ograniczone do projektu.
- **Azure.Identity**: Użyj `AzureCliCredential` po `az login`.
- **Microsoft Agent Framework**: Dostosuj klienta Responses powiązanego z wersją do `AIAgent` i zadaj pytanie w `AgentSession`.

## 🔧 Funkcje i korzyści dla przedsiębiorstw

Sekcje dotyczące bezpieczeństwa, skalowania i wdrażania opisują kwestie, które należy uwzględnić przy rozbudowie tego przykładu, a nie mechanizmy kontroli zaimplementowane w demonstracji.

### Bezpieczeństwo i zgodność
- **Integracja z Microsoft Entra ID**: Zarządzanie tożsamością i uwierzytelnianiem w przedsiębiorstwie
- **Dostęp oparty na rolach**: Szczegółowe uprawnienia dostępu do dokumentów i wykonywania operacji
- **Ochrona danych**: Szyfrowanie w spoczynku i podczas przesyłania w przypadku dokumentów poufnych
- **Rejestrowanie audytowe**: Kompleksowe śledzenie aktywności na potrzeby wymogów zgodności

### Wydajność i skalowalność
- **Pula połączeń**: Efektywne zarządzanie połączeniami z usługami Azure
- **Przetwarzanie asynchroniczne**: Nieblokujące operacje w scenariuszach o dużej przepustowości
- **Strategie buforowania**: Inteligentne buforowanie często używanych dokumentów
- **Równoważenie obciążenia**: Rozproszone przetwarzanie na potrzeby wdrożeń na dużą skalę

### Zarządzanie i monitorowanie
- **Kontrole kondycji**: Wbudowane monitorowanie komponentów systemu RAG
- **Metryki wydajności**: Szczegółowa analityka jakości wyszukiwania i czasu odpowiedzi
- **Obsługa błędów**: Kompleksowe zarządzanie wyjątkami z zasadami ponawiania prób
- **Zarządzanie konfiguracją**: Ustawienia specyficzne dla środowiska wraz z walidacją

## ⚙️ Wymagania wstępne i konfiguracja

Uruchom z poziomu `05-agentic-rag/code_samples`, aby `document.md` można było poprawnie rozpoznać. W notesie użyj jądra C# (.NET Interactive). Przypięte pakiety SDK oznaczają niektóre typy Responses i narzędzi jako eksperymentalne; przykłady jawnie wyrażają zgodę na te diagnostyczne komunikaty.

**Środowisko programistyczne:**
- .NET 10 SDK lub nowszy
- Visual Studio z obsługą .NET 10 lub VS Code z rozszerzeniem C#
- Subskrypcja Azure z dostępem do Microsoft Foundry

**Wymagane pakiety NuGet:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Środowisko i uprawnienia:** Zaloguj się za pomocą `az login`. Twoja tożsamość wymaga roli **Foundry User** w projekcie, aby tworzyć wersje agenta i używać File Search. Postępuj zgodnie z instrukcjami w [Konfiguracja kursu](../../00-course-setup/README.md), aby sprawdzić dostęp do projektu. Ustaw te zmienne powłoki lub umieść je w nieśledzonym pliku `.env`:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

Wdrożenie musi obsługiwać Responses i File Search. Aplikacja przesyła tylko dostarczony `document.md`, czeka na indeksowanie, a następnie wysyła zapytanie do utworzonej przez siebie wersji. Podejmuje próbę usunięcia tej wersji, magazynu wektorowego i przesłanego pliku w `finally`. Jeśli działanie zostanie przerwane, sprawdź, czy w projekcie nie pozostały nieusunięte zasoby.

## 📊 Wzorce korporacyjnego RAG

### Wzorce zarządzania dokumentami
- **Przesyłanie zbiorcze**: Efektywne przetwarzanie dużych zbiorów dokumentów
- **Aktualizacje przyrostowe**: Dodawanie i modyfikowanie dokumentów w czasie rzeczywistym
- **Kontrola wersji**: Wersjonowanie dokumentów i śledzenie zmian
- **Zarządzanie metadanymi**: Rozbudowane atrybuty dokumentów i taksonomia

### Wzorce wyszukiwania i pobierania
- **Wyszukiwanie hybrydowe**: Łączenie wyszukiwania semantycznego i słów kluczowych w celu uzyskania optymalnych wyników
- **Wyszukiwanie fasetowe**: Filtrowanie i kategoryzacja według wielu wymiarów
- **Dostrajanie trafności**: Niestandardowe algorytmy oceniania dostosowane do potrzeb konkretnej domeny
- **Ranking wyników**: Zaawansowane porządkowanie wyników z uwzględnieniem logiki biznesowej

### Wzorce bezpieczeństwa
- **Zabezpieczenia na poziomie dokumentu**: Szczegółowa kontrola dostępu dla poszczególnych dokumentów
- **Klasyfikacja danych**: Automatyczne oznaczanie i ochrona danych wrażliwych
- **Ścieżki audytu**: Kompleksowe rejestrowanie wszystkich operacji RAG
- **Ochrona prywatności**: Funkcje wykrywania i redagowania danych osobowych (PII)

## 🔒 Funkcje bezpieczeństwa dla przedsiębiorstw

### Uwierzytelnianie i autoryzacja
`AIProjectClient` używa tożsamości z Azure CLI. To przypisane role projektu, a nie instrukcje w poleceniu, określają, kto może tworzyć agentów lub odczytywać przesłane pliki.

### Ochrona danych
- **Szyfrowanie**: Kompleksowe szyfrowanie dokumentów i indeksów wyszukiwania
- **Kontrola dostępu**: Integracja z Microsoft Entra ID w celu zarządzania uprawnieniami użytkowników i grup
- **Lokalizacja danych**: Kontrola geograficznego miejsca przechowywania danych na potrzeby zgodności
- **Kopia zapasowa i odzyskiwanie**: Możliwości automatycznego tworzenia kopii zapasowych i odzyskiwania po awarii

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
- **Przetwarzanie strumieniowe**: Obsługa dużych dokumentów bez problemów z pamięcią
- **Pule zasobów**: Efektywne ponowne wykorzystywanie kosztownych zasobów
- **Zbieranie nieużytków**: Zoptymalizowane wzorce alokacji pamięci
- **Zarządzanie połączeniami**: Prawidłowe zarządzanie cyklem życia połączeń z usługami Azure

### Strategie buforowania
- **Buforowanie zapytań**: Buforowanie często wykonywanych wyszukiwań
- **Buforowanie dokumentów**: Buforowanie w pamięci najczęściej używanych dokumentów
- **Buforowanie indeksów**: Zoptymalizowane buforowanie indeksów wektorowych
- **Buforowanie wyników**: Inteligentne buforowanie wygenerowanych odpowiedzi

## 📊 Przypadki użycia RAG w przedsiębiorstwach

### Zarządzanie wiedzą
- **Firmowa wiki**: Inteligentne wyszukiwanie w firmowych bazach wiedzy
- **Zasady i procedury**: Zautomatyzowane wskazówki dotyczące zgodności i procedur
- **Materiały szkoleniowe**: Inteligentne wsparcie nauki i rozwoju
- **Bazy badawcze**: Systemy analizy publikacji naukowych i badawczych

### Obsługa klienta
- **Baza wiedzy pomocy technicznej**: Zautomatyzowane odpowiedzi obsługi klienta
- **Dokumentacja produktu**: Inteligentne wyszukiwanie informacji o produktach
- **Przewodniki rozwiązywania problemów**: Kontekstowa pomoc w rozwiązywaniu problemów
- **Systemy FAQ**: Dynamiczne generowanie często zadawanych pytań na podstawie zbiorów dokumentów

### Zgodność z przepisami
- **Analiza dokumentów prawnych**: Inteligentna analiza umów i dokumentów prawnych
- **Monitorowanie zgodności**: Zautomatyzowane sprawdzanie zgodności z przepisami
- **Ocena ryzyka**: Oparta na dokumentach analiza ryzyka i raportowanie
- **Wsparcie audytu**: Inteligentne wyszukiwanie dokumentów na potrzeby audytów

## 🚀 Wdrożenie produkcyjne

### Monitorowanie i obserwowalność
- **Application Insights**: Szczegółowa telemetria i monitorowanie wydajności
- **Metryki niestandardowe**: Śledzenie i alertowanie dotyczące wskaźników KPI właściwych dla firmy
- **Śledzenie rozproszone**: Kompleksowe śledzenie żądań w różnych usługach
- **Pulpity kondycji**: Wizualizacja kondycji i wydajności systemu w czasie rzeczywistym

### Skalowalność i niezawodność
- **Automatyczne skalowanie**: Automatyczne skalowanie na podstawie obciążenia i metryk wydajności
- **Wysoka dostępność**: Wdrożenie w wielu regionach z możliwością przełączania awaryjnego
- **Testy obciążeniowe**: Weryfikacja wydajności w warunkach obciążenia charakterystycznych dla przedsiębiorstwa
- **Odzyskiwanie po awarii**: Zautomatyzowane procedury tworzenia kopii zapasowych i odzyskiwania

Gotowi tworzyć korporacyjne systemy RAG, które obsługują poufne dokumenty na dużą skalę? Zaprojektujmy inteligentne systemy wiedzy dla przedsiębiorstw! 🏢📖✨

## Implementacja kodu

[Wersja notesu](./05-dotnet-agent-framework.ipynb) · [Aplikacja oparta na plikach](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

Aby uruchomić przykład:

```bash
# Make the script executable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Run the .NET Single File App
./05-dotnet-agent-framework.cs
```

Możesz też użyć bezpośrednio `dotnet run`:

```bash
dotnet run 05-dotnet-agent-framework.cs
```

Kod demonstruje:

1. **Instalowanie pakietów**: Instalowanie wymaganych pakietów NuGet dla Azure AI Agents
2. **Konfiguracja środowiska**: Wczytywanie punktu końcowego Microsoft Foundry i ustawień modelu
3. **Przesyłanie dokumentu**: Przesyłanie dokumentu do przetwarzania RAG
4. **Tworzenie magazynu wektorowego**: Tworzenie magazynu wektorowego na potrzeby wyszukiwania semantycznego
5. **Konfiguracja agenta**: Konfigurowanie agenta AI z funkcją wyszukiwania plików
6. **Wykonywanie zapytań**: Wykonywanie zapytań dotyczących przesłanego dokumentu

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->