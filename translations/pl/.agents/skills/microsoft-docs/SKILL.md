---
name: microsoft-docs
---
# Microsoft Docs

Umiejętność badawcza dotycząca ekosystemu technologii Microsoft. Obejmuje learn.microsoft.com oraz dokumentację spoza tej witryny (repozytoria VS Code, GitHub, Aspire, Agent Framework).

---

## Domyślnie: Microsoft Learn MCP

Używaj tych narzędzi do **wszystkiego na learn.microsoft.com** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows i nie tylko. To podstawowe narzędzie do zdecydowanej większości zapytań dotyczących dokumentacji Microsoft.

| Narzędzie | Zastosowanie |
|------|---------|
| `microsoft_docs_search` | Przeszukuje learn.microsoft.com — pojęcia, przewodniki, samouczki, konfiguracja |
| `microsoft_code_sample_search` | Znajduje działające fragmenty kodu z dokumentacji Learn. Przekaż `language` (`python`, `csharp`, itd.) aby uzyskać najlepsze wyniki |
| `microsoft_docs_fetch` | Pobiera pełną treść strony z określonego adresu URL (gdy fragmenty wyników wyszukiwania nie wystarczają) |

Użyj `microsoft_docs_fetch` po wyszukiwaniu, gdy potrzebujesz kompletnych samouczków, wszystkich opcji konfiguracji lub gdy fragmenty wyników wyszukiwania są ucięte.

---

## Wyjątki: kiedy używać innych narzędzi

Poniższe kategorie znajdują się **poza** learn.microsoft.com. Zamiast tego użyj wskazanego narzędzia.

### Aspire — używaj Aspire MCP Server (preferowanego) lub Context7

Dokumentacja Aspire znajduje się w witrynie **aspire.dev**, a nie w Learn. Najlepsze narzędzie zależy od wersji Aspire CLI:

**CLI 13.2+** (zalecane) — Serwer Aspire MCP zawiera wbudowane narzędzia do wyszukiwania dokumentacji:

| Narzędzie MCP | Opis |
|----------|-------------|
| `list_docs` | Wyświetla listę całej dostępnej dokumentacji z aspire.dev |
| `search_docs` | Ważone wyszukiwanie leksykalne w treści aspire.dev |
| `get_doc` | Pobiera określony dokument na podstawie jego identyfikatora slug |

Te funkcje są dostępne w Aspire CLI 13.2 ([PR #14028](https://github.com/microsoft/aspire/pull/14028)). Aby zaktualizować: `aspire update --self --channel daily`.

**CLI 13.1** — Serwer MCP udostępnia wyszukiwanie integracji (`list_integrations`, `get_integration_docs`) ale **nie** wyszukiwanie dokumentacji. Zamiast tego użyj Context7:

| Identyfikator biblioteki | Zastosowanie |
|---|---|
| `/microsoft/aspire.dev` | Główne źródło — przewodniki, integracje, dokumentacja CLI, wdrażanie |
| `/microsoft/aspire` | Kod źródłowy środowiska uruchomieniowego — szczegóły API i implementacji |
| `/communitytoolkit/aspire` | Integracje społeczności — Go, Java, Node.js, Ollama |

### VS Code — używaj Context7

Dokumentacja VS Code znajduje się w witrynie **code.visualstudio.com**, a nie w Learn.

| Identyfikator biblioteki | Zastosowanie |
|---|---|
| `/websites/code_visualstudio` | Dokumentacja dla użytkowników — ustawienia, funkcje, debugowanie, programowanie zdalne |
| `/websites/code_visualstudio_api` | API rozszerzeń — webview, TreeView, polecenia, punkty rozszerzeń |

### GitHub — używaj Context7

Dokumentacja GitHub znajduje się w witrynie **docs.github.com** oraz **cli.github.com**.

| Identyfikator biblioteki | Zastosowanie |
|---|---|
| `/websites/github_en` | Actions, API, repozytoria, zabezpieczenia, administracja, Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) polecenia i flagi |

### Agent Framework — używaj Learn MCP + Context7

Samouczki Agent Framework są dostępne na learn.microsoft.com (korzystaj z `microsoft_docs_search`), ale **repozytorium GitHub** zawiera szczegółowe informacje na poziomie API, które często wyprzedzają opublikowaną dokumentację — zwłaszcza dokumentację referencyjną REST API DevUI, opcje CLI i integrację z .NET.

| Identyfikator biblioteki | Zastosowanie |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | Samouczki — przewodniki DevUI, śledzenie, orkiestracja przepływów pracy |
| `/microsoft/agent-framework` | Szczegóły API — punkty końcowe REST DevUI, flagi CLI, uwierzytelnianie, .NET `AddDevUI`/`MapDevUI` |

**Wskazówka dotycząca DevUI:** Wyszukaj w źródle witryny Learn przewodniki instruktażowe, a następnie w źródle repozytorium szczegóły na poziomie API (schematy punktów końcowych, konfiguracja proxy, tokeny uwierzytelniania).

---

## Konfiguracja Context7

W przypadku każdego zapytania Context7 najpierw rozwiąż identyfikator biblioteki (raz na sesję):

1. Wywołaj `mcp_context7_resolve-library-id` z nazwą technologii
2. Wywołaj `mcp_context7_query-docs` z otrzymanym identyfikatorem biblioteki i konkretnym zapytaniem

---

## Tworzenie skutecznych zapytań

Podaj szczegóły — uwzględnij wersję, cel i język:

```
# ❌ Too broad
"Azure Functions"
"agent framework"

# ✅ Specific
"Azure Functions Python v2 programming model"
"Cosmos DB partition key design best practices"
"GitHub Actions workflow_dispatch inputs matrix strategy"
"Aspire AddUvicornApp Python FastAPI integration"
"DevUI serve agents tracing OpenTelemetry directory discovery"
"Agent Framework workflow conditional edges branching handoff"
```

Uwzględnij kontekst:
- **Wersja** gdy ma to znaczenie (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **Cel zadania** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **Język** w przypadku dokumentacji wielojęzycznej (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->